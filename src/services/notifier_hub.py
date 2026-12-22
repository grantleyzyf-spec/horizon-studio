"""Multi-channel notification hub for WeCom, Feishu, DingTalk, Telegram, Bark, PushPlus, ServerChan, and custom endpoints."""

from __future__ import annotations

import asyncio
import base64
from dataclasses import asdict, dataclass
import hashlib
import hmac
import logging
import os
import time
from typing import Any, List, Optional
from urllib.parse import quote_plus, urlencode, urlsplit, urlunsplit

import httpx
from rich.console import Console

from ..console_icons import get_icons
from ..models import NotificationChannelConfig, NotificationsConfig
from ..url_security import UnsafeURLError, safe_request

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class ChannelDeliveryResult:
    """Outcome of delivering a notification to one channel."""

    name: str
    channel_type: str
    status: str  # "success" | "skipped" | "failed"
    status_code: Optional[int] = None
    detail: Optional[str] = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _truncate_markdown(text: str, max_chars: int) -> str:
    cleaned = text.strip()
    if len(cleaned) <= max_chars:
        return cleaned
    suffix = "\n\n> ...(内容已截断，完整版请前往 Web 后台查看)"
    budget = max(100, max_chars - len(suffix))
    cut = cleaned[:budget]
    last_break = cut.rfind("\n")
    if last_break > budget * 0.6:
        cut = cut[:last_break]
    return cut.rstrip() + suffix


def _append_query_params(url: str, extra_params: dict[str, str]) -> str:
    parsed = urlsplit(url)
    query = parsed.query
    encoded = urlencode(extra_params)
    new_query = f"{query}&{encoded}" if query else encoded
    return urlunsplit((parsed.scheme, parsed.netloc, parsed.path, new_query, parsed.fragment))


def _sign_dingtalk_url(url: str, secret: str) -> str:
    timestamp = str(int(time.time() * 1000))
    string_to_sign = f"{timestamp}\n{secret}".encode("utf-8")
    digest = hmac.new(secret.encode("utf-8"), string_to_sign, digestmod=hashlib.sha256).digest()
    sign = quote_plus(base64.b64encode(digest).decode("utf-8"))
    return _append_query_params(url, {"timestamp": timestamp, "sign": sign})


def _resolve_env(env_name: Optional[str]) -> Optional[str]:
    if not env_name:
        return None
    value = os.environ.get(env_name, "").strip()
    return value or None


class MultiChannelNotifier:
    """Dispatches daily summaries and failure alerts to multiple configured channels."""

    def __init__(
        self,
        config: NotificationsConfig,
        *,
        console: Optional[Console] = None,
        icons: Optional[dict[str, str]] = None,
        http_client: Optional[httpx.AsyncClient] = None,
    ):
        self.config = config
        self.console = console or Console(stderr=True)
        self.icons = icons or get_icons()
        self._injected_client = http_client

    async def send_daily_summary(
        self,
        *,
        summary: str,
        date: str,
        lang: str,
        item_count: int,
        all_items_count: int,
    ) -> List[ChannelDeliveryResult]:
        if not self.config.enabled or not self.config.channels:
            return []

        title = f"Horizon 情报简报 ({date} · {lang.upper()})"
        tasks = []
        for channel in self.config.channels:
            if not channel.enabled:
                continue
            if channel.languages and lang not in channel.languages:
                continue
            tasks.append(
                self._deliver_one(
                    channel=channel,
                    title=title,
                    content=summary,
                    metadata={
                        "date": date,
                        "lang": lang,
                        "item_count": item_count,
                        "all_items_count": all_items_count,
                        "event": "daily_summary",
                    },
                )
            )
        if not tasks:
            return []
        return list(await asyncio.gather(*tasks))

    async def send_failure(
        self,
        *,
        date: str,
        error_message: str,
    ) -> List[ChannelDeliveryResult]:
        if not self.config.enabled or not self.config.channels:
            return []

        title = f"Horizon 运行告警 ({date})"
        body = f"### Horizon 每日情报任务执行失败\n\n- **日期**：{date}\n- **错误详情**：`{error_message[:800]}`"
        tasks = [
            self._deliver_one(
                channel=channel,
                title=title,
                content=body,
                metadata={"date": date, "event": "failure", "error": error_message[:800]},
            )
            for channel in self.config.channels
            if channel.enabled and channel.notify_on_failure
        ]
        if not tasks:
            return []
        return list(await asyncio.gather(*tasks))

    async def _deliver_one(
        self,
        *,
        channel: NotificationChannelConfig,
        title: str,
        content: str,
        metadata: dict[str, Any],
    ) -> ChannelDeliveryResult:
        try:
            url, payload, headers = self._build_request(
                channel=channel,
                title=title,
                content=_truncate_markdown(content, channel.max_chars),
                metadata=metadata,
            )
        except _SkipChannel as exc:
            logger.warning("Skipping notification channel %s: %s", channel.name, exc)
            return ChannelDeliveryResult(
                name=channel.name,
                channel_type=channel.type,
                status="skipped",
                detail=str(exc),
            )

        try:
            if self._injected_client is not None:
                response = await safe_request(
                    self._injected_client,
                    "POST",
                    url,
                    json=payload,
                    headers=headers,
                    timeout=20.0,
                )
            else:
                async with httpx.AsyncClient(timeout=20.0) as client:
                    response = await safe_request(
                        client,
                        "POST",
                        url,
                        json=payload,
                        headers=headers,
                    )
        except UnsafeURLError as exc:
            return ChannelDeliveryResult(
                name=channel.name,
                channel_type=channel.type,
                status="failed",
                detail=f"Unsafe URL rejected: {exc}",
            )
        except Exception as exc:
            return ChannelDeliveryResult(
                name=channel.name,
                channel_type=channel.type,
                status="failed",
                detail=f"{type(exc).__name__}: {exc}",
            )

        ok, detail = self._inspect_response(channel.type, response)
        status = "success" if ok else "failed"
        if not ok:
            logger.warning(
                "Notification channel %s (%s) failed: HTTP %s %s",
                channel.name,
                channel.type,
                response.status_code,
                detail,
            )
        return ChannelDeliveryResult(
            name=channel.name,
            channel_type=channel.type,
            status=status,
            status_code=response.status_code,
            detail=detail,
        )

    def _build_request(
        self,
        *,
        channel: NotificationChannelConfig,
        title: str,
        content: str,
        metadata: dict[str, Any],
    ) -> tuple[str, dict[str, Any], dict[str, str]]:
        headers = {"Content-Type": "application/json", **channel.headers}
        ctype = channel.type

        if ctype == "wecom":
            url = _resolve_env(channel.url_env) or channel.endpoint
            if not url:
                raise _SkipChannel(f"Missing webhook URL env: {channel.url_env}")
            return url, {"msgtype": "markdown", "markdown": {"content": content}}, headers

        if ctype == "feishu":
            url = _resolve_env(channel.url_env) or channel.endpoint
            if not url:
                raise _SkipChannel(f"Missing Feishu webhook URL env: {channel.url_env}")
            payload = {
                "msg_type": "interactive",
                "card": {
                    "header": {
                        "title": {"tag": "plain_text", "content": title},
                        "template": "red" if metadata.get("event") == "failure" else "blue",
                    },
                    "elements": [{"tag": "markdown", "content": content}],
                },
            }
            return url, payload, headers

        if ctype == "dingtalk":
            url = _resolve_env(channel.url_env) or channel.endpoint
            if not url:
                raise _SkipChannel(f"Missing DingTalk webhook URL env: {channel.url_env}")
            secret = _resolve_env(channel.secret_env)
            if secret:
                url = _sign_dingtalk_url(url, secret)
            payload = {
                "msgtype": "markdown",
                "markdown": {"title": title, "text": content},
            }
            return url, payload, headers

        if ctype == "telegram":
            token = _resolve_env(channel.token_env)
            chat_id = _resolve_env(channel.chat_id_env)
            if not token or not chat_id:
                raise _SkipChannel(
                    f"Missing Telegram env ({channel.token_env} / {channel.chat_id_env})"
                )
            base = (channel.endpoint or "https://api.telegram.org").rstrip("/")
            url = f"{base}/bot{token}/sendMessage"
            payload = {
                "chat_id": chat_id,
                "text": f"{title}\n\n{content}",
                "disable_web_page_preview": True,
            }
            return url, payload, headers

        if ctype == "bark":
            url = _resolve_env(channel.url_env) or channel.endpoint
            if not url:
                raise _SkipChannel(f"Missing Bark endpoint env: {channel.url_env}")
            payload = {
                "title": title,
                "body": content,
                "group": "Horizon",
            }
            return url, payload, headers

        if ctype == "pushplus":
            token = _resolve_env(channel.token_env)
            if not token:
                raise _SkipChannel(f"Missing PushPlus token env: {channel.token_env}")
            url = channel.endpoint or "https://www.pushplus.plus/send"
            payload = {
                "token": token,
                "title": title,
                "content": content,
                "template": "markdown",
            }
            return url, payload, headers

        if ctype == "serverchan":
            sendkey = _resolve_env(channel.token_env)
            if not sendkey:
                raise _SkipChannel(f"Missing ServerChan token env: {channel.token_env}")
            url = channel.endpoint or f"https://sctapi.ftqq.com/{sendkey}.send"
            payload = {"title": title, "desp": content}
            return url, payload, headers

        # custom JSON webhook
        url = _resolve_env(channel.url_env) or channel.endpoint
        if not url:
            raise _SkipChannel(f"Missing custom webhook URL env: {channel.url_env}")
        payload = {
            "title": title,
            "content": content,
            **metadata,
        }
        return url, payload, headers

    @staticmethod
    def _inspect_response(channel_type: str, response: httpx.Response) -> tuple[bool, Optional[str]]:
        if not (200 <= response.status_code < 300):
            return False, response.text[:300]
        try:
            body = response.json()
        except ValueError:
            return True, None
        if not isinstance(body, dict):
            return True, None

        if channel_type in {"wecom", "dingtalk"} and body.get("errcode", 0) != 0:
            return False, f"errcode={body.get('errcode')} errmsg={body.get('errmsg')}"
        if channel_type == "feishu":
            code = body.get("code", body.get("StatusCode", 0))
            if code != 0:
                return False, f"code={code} msg={body.get('msg') or body.get('StatusMessage')}"
        if channel_type == "telegram" and body.get("ok") is False:
            return False, str(body.get("description") or "Telegram API error")
        if channel_type == "pushplus" and body.get("code") not in (None, 200):
            return False, f"code={body.get('code')} msg={body.get('msg')}"
        if channel_type == "serverchan" and body.get("code") not in (None, 0):
            return False, f"code={body.get('code')} message={body.get('message')}"
        return True, None


class _SkipChannel(Exception):
    """Internal marker when optional channel secrets are unset."""

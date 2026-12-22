"""Unit tests for the multi-channel notification hub."""

import asyncio
from unittest.mock import AsyncMock, patch
from urllib.parse import parse_qs, urlsplit

import httpx

from src.models import NotificationChannelConfig, NotificationsConfig
from src.services.notifier_hub import MultiChannelNotifier, _sign_dingtalk_url


def test_dingtalk_hmac_signature_params():
    signed = _sign_dingtalk_url("https://oapi.dingtalk.com/robot/send?access_token=abc", "SECtest")
    parsed = urlsplit(signed)
    qs = parse_qs(parsed.query)
    assert qs["access_token"] == ["abc"]
    assert "timestamp" in qs and qs["timestamp"][0].isdigit()
    assert "sign" in qs and len(qs["sign"][0]) > 10


def test_multi_channel_notifier_dispatch_skip_and_platform_errors(monkeypatch):
    monkeypatch.setenv("WECOM_URL", "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=demo")
    monkeypatch.setenv("FEISHU_URL", "https://open.feishu.cn/open-apis/bot/v2/hook/demo")
    monkeypatch.setenv("TG_TOKEN", "12345:token")
    monkeypatch.setenv("TG_CHAT", "-100999")
    monkeypatch.delenv("MISSING_BARK_URL", raising=False)

    captured = []

    async def fake_safe_request(client, method, url, **kwargs):
        captured.append((method, url, kwargs.get("json")))
        req = httpx.Request(method, url)
        if "qyapi.weixin.qq.com" in url:
            return httpx.Response(200, json={"errcode": 0, "errmsg": "ok"}, request=req)
        if "open.feishu.cn" in url:
            return httpx.Response(200, json={"code": 19024, "msg": "bad sign"}, request=req)
        if "api.telegram.org" in url:
            return httpx.Response(200, json={"ok": True, "result": {"message_id": 1}}, request=req)
        raise AssertionError(f"Unexpected URL: {url}")

    cfg = NotificationsConfig(
        enabled=True,
        channels=[
            NotificationChannelConfig(name="wecom-main", type="wecom", url_env="WECOM_URL"),
            NotificationChannelConfig(name="feishu-main", type="feishu", url_env="FEISHU_URL"),
            NotificationChannelConfig(
                name="tg-main", type="telegram", token_env="TG_TOKEN", chat_id_env="TG_CHAT"
            ),
            NotificationChannelConfig(name="bark-missing", type="bark", url_env="MISSING_BARK_URL"),
        ],
    )

    notifier = MultiChannelNotifier(cfg)
    with patch("src.services.notifier_hub.safe_request", new=AsyncMock(side_effect=fake_safe_request)):
        results = asyncio.run(
            notifier.send_daily_summary(
                summary="# 今日简报\n\n测试内容",
                date="2026-12-22",
                lang="zh",
                item_count=5,
                all_items_count=30,
            )
        )

    by_name = {r.name: r for r in results}
    assert by_name["wecom-main"].status == "success"
    assert by_name["tg-main"].status == "success"
    assert by_name["feishu-main"].status == "failed"
    assert "19024" in (by_name["feishu-main"].detail or "")
    assert by_name["bark-missing"].status == "skipped"
    assert len(captured) == 3

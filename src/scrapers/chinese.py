"""Pluggable Chinese public-API source scraper (V2EX, Juejin, CLS, 36Kr)."""

from __future__ import annotations

from datetime import datetime, timezone
import logging
import re
from typing import Awaitable, Callable, List, Optional

from bs4 import BeautifulSoup
import feedparser
import httpx

from ..models import (
    ChineseProviderConfig,
    ChineseSourcesConfig,
    ContentItem,
    SourceType,
)
from ..url_security import DEFAULT_MAX_ARTICLE_BYTES, safe_request
from .base import BaseScraper, FetchResult

logger = logging.getLogger(__name__)

_DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; HorizonStudio/1.0; "
        "+https://github.com/Thysrael/Horizon)"
    ),
    "Accept": "application/json, application/xml, text/xml;q=0.9, */*;q=0.8",
}

_PROVIDER_ENDPOINTS = {
    "v2ex_hot": "https://www.v2ex.com/api/topics/hot.json",
    "v2ex_latest": "https://www.v2ex.com/api/topics/latest.json",
    "juejin": "https://api.juejin.cn/recommend_api/v1/article/recommend_all_feed",
    "cls": "https://www.cls.cn/nodeapi/updateTelegraphList",
    "kr36": "https://36kr.com/feed-newsflash",
}

ProviderHandler = Callable[
    [httpx.AsyncClient, ChineseProviderConfig, datetime, Optional[str], object],
    Awaitable[List[ContentItem]],
]


def _clean_html(raw: Optional[str], max_chars: int = 3000) -> Optional[str]:
    if not raw:
        return None
    text = BeautifulSoup(raw, "html.parser").get_text("\n", strip=True)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    if not text:
        return None
    return text[:max_chars]


def _ts_to_utc(value: object) -> Optional[datetime]:
    if value is None:
        return None
    try:
        numeric = float(value)
    except (TypeError, ValueError):
        return None
    # Handle millisecond timestamps gracefully.
    if numeric > 1e12:
        numeric /= 1000.0
    if numeric <= 0:
        return None
    return datetime.fromtimestamp(numeric, tz=timezone.utc)


def _normalize_since(since: datetime) -> datetime:
    if since.tzinfo is None:
        return since.replace(tzinfo=timezone.utc)
    return since.astimezone(timezone.utc)


async def _fetch_v2ex(
    client: httpx.AsyncClient,
    cfg: ChineseProviderConfig,
    since: datetime,
    default_category: Optional[str],
    default_profile: object,
) -> List[ContentItem]:
    feed = str(cfg.extra.get("feed", "hot")).lower()
    default_url = (
        _PROVIDER_ENDPOINTS["v2ex_latest"]
        if feed == "latest"
        else _PROVIDER_ENDPOINTS["v2ex_hot"]
    )
    url = cfg.endpoint or default_url
    resp = await safe_request(
        client,
        "GET",
        url,
        headers=_DEFAULT_HEADERS,
        max_bytes=DEFAULT_MAX_ARTICLE_BYTES,
    )
    resp.raise_for_status()
    payload = resp.json()
    if not isinstance(payload, list):
        raise ValueError("Unexpected V2EX payload format; expected JSON list")

    items: List[ContentItem] = []
    cutoff = _normalize_since(since)
    for row in payload[: cfg.limit]:
        if not isinstance(row, dict):
            continue
        topic_id = row.get("id")
        title = str(row.get("title") or "").strip()
        link = str(row.get("url") or "").strip()
        if not topic_id or not title or not link:
            continue
        published = _ts_to_utc(row.get("created")) or datetime.now(timezone.utc)
        if published < cutoff:
            continue
        member = row.get("member") if isinstance(row.get("member"), dict) else {}
        node = row.get("node") if isinstance(row.get("node"), dict) else {}
        content = _clean_html(row.get("content_rendered") or row.get("content"))
        items.append(
            ContentItem(
                id=f"chinese:v2ex:{topic_id}",
                source_type=SourceType.CHINESE,
                title=title,
                url=link,
                content=content,
                author=str(member.get("username") or "") or None,
                published_at=published,
                profile=cfg.profile if cfg.profile is not None else default_profile,
                metadata={
                    "category": cfg.category or default_category or "cn-tech",
                    "source_name": "V2EX",
                    "provider": "v2ex",
                    "node": node.get("name"),
                    "descendants": row.get("replies", 0),
                },
            )
        )
    return items


async def _fetch_juejin(
    client: httpx.AsyncClient,
    cfg: ChineseProviderConfig,
    since: datetime,
    default_category: Optional[str],
    default_profile: object,
) -> List[ContentItem]:
    url = cfg.endpoint or _PROVIDER_ENDPOINTS["juejin"]
    body = {
        "id_type": 2,
        "client_type": 2608,
        "sort_type": int(cfg.extra.get("sort_type", 200)),
        "cursor": "0",
        "limit": cfg.limit,
    }
    resp = await safe_request(
        client,
        "POST",
        url,
        headers={**_DEFAULT_HEADERS, "Content-Type": "application/json"},
        json=body,
        max_bytes=DEFAULT_MAX_ARTICLE_BYTES,
    )
    resp.raise_for_status()
    payload = resp.json()
    rows = payload.get("data") if isinstance(payload, dict) else None
    if not isinstance(rows, list):
        raise ValueError("Unexpected Juejin payload format; missing data list")

    items: List[ContentItem] = []
    cutoff = _normalize_since(since)
    for entry in rows[: cfg.limit]:
        if not isinstance(entry, dict):
            continue
        item_info = entry.get("item_info")
        if not isinstance(item_info, dict):
            continue
        article = item_info.get("article_info")
        if not isinstance(article, dict):
            continue
        article_id = str(article.get("article_id") or "").strip()
        title = str(article.get("title") or "").strip()
        if not article_id or not title:
            continue
        published = _ts_to_utc(article.get("ctime")) or datetime.now(timezone.utc)
        if published < cutoff:
            continue
        author_info = item_info.get("author_user_info")
        author_name = (
            str(author_info.get("user_name") or "") if isinstance(author_info, dict) else ""
        )
        brief = str(article.get("brief_content") or "").strip() or None
        items.append(
            ContentItem(
                id=f"chinese:juejin:{article_id}",
                source_type=SourceType.CHINESE,
                title=title,
                url=f"https://juejin.cn/post/{article_id}",
                content=brief,
                author=author_name or None,
                published_at=published,
                profile=cfg.profile if cfg.profile is not None else default_profile,
                metadata={
                    "category": cfg.category or default_category or "cn-tech",
                    "source_name": "掘金",
                    "provider": "juejin",
                    "score": article.get("digg_count", 0),
                    "descendants": article.get("comment_count", 0),
                    "view_count": article.get("view_count", 0),
                },
            )
        )
    return items


async def _fetch_cls(
    client: httpx.AsyncClient,
    cfg: ChineseProviderConfig,
    since: datetime,
    default_category: Optional[str],
    default_profile: object,
) -> List[ContentItem]:
    url = cfg.endpoint or _PROVIDER_ENDPOINTS["cls"]
    params = {"rn": cfg.limit, "app": "CailianpressWeb", "os": "web"}
    resp = await safe_request(
        client,
        "GET",
        url,
        headers=_DEFAULT_HEADERS,
        params=params,
        max_bytes=DEFAULT_MAX_ARTICLE_BYTES,
    )
    resp.raise_for_status()
    payload = resp.json()
    roll_data = (
        payload.get("data", {}).get("roll_data")
        if isinstance(payload, dict) and isinstance(payload.get("data"), dict)
        else None
    )
    if not isinstance(roll_data, list):
        raise ValueError("Unexpected CLS payload format; missing data.roll_data")

    items: List[ContentItem] = []
    cutoff = _normalize_since(since)
    for row in roll_data[: cfg.limit]:
        if not isinstance(row, dict):
            continue
        telegraph_id = row.get("id")
        body = _clean_html(row.get("content") or row.get("brief"))
        title = str(row.get("title") or "").strip()
        if not title and body:
            title = body[:80].rstrip()
        if not telegraph_id or not title:
            continue
        published = _ts_to_utc(row.get("ctime")) or datetime.now(timezone.utc)
        if published < cutoff:
            continue
        link = str(row.get("shareurl") or f"https://www.cls.cn/detail/{telegraph_id}")
        items.append(
            ContentItem(
                id=f"chinese:cls:{telegraph_id}",
                source_type=SourceType.CHINESE,
                title=title,
                url=link,
                content=body,
                author="财联社电报",
                published_at=published,
                profile=cfg.profile if cfg.profile is not None else default_profile,
                metadata={
                    "category": cfg.category or default_category or "cn-finance",
                    "source_name": "财联社电报",
                    "provider": "cls",
                    "level": row.get("level"),
                },
            )
        )
    return items


async def _fetch_kr36(
    client: httpx.AsyncClient,
    cfg: ChineseProviderConfig,
    since: datetime,
    default_category: Optional[str],
    default_profile: object,
) -> List[ContentItem]:
    url = cfg.endpoint or _PROVIDER_ENDPOINTS["kr36"]
    resp = await safe_request(
        client,
        "GET",
        url,
        headers=_DEFAULT_HEADERS,
        max_bytes=DEFAULT_MAX_ARTICLE_BYTES,
    )
    resp.raise_for_status()
    parsed = feedparser.parse(resp.text)
    entries = getattr(parsed, "entries", []) or []

    items: List[ContentItem] = []
    cutoff = _normalize_since(since)
    for idx, entry in enumerate(entries[: cfg.limit]):
        title = str(entry.get("title") or "").strip()
        link = str(entry.get("link") or "").strip()
        if not title or not link:
            continue
        struct_time = entry.get("published_parsed") or entry.get("updated_parsed")
        if struct_time:
            published = datetime(*struct_time[:6], tzinfo=timezone.utc)
        else:
            published = datetime.now(timezone.utc)
        if published < cutoff:
            continue
        native_id = str(entry.get("id") or link or idx)
        safe_id = re.sub(r"[^A-Za-z0-9_-]", "_", native_id)[-48:]
        content = _clean_html(entry.get("summary") or entry.get("description"))
        items.append(
            ContentItem(
                id=f"chinese:kr36:{safe_id}",
                source_type=SourceType.CHINESE,
                title=title,
                url=link,
                content=content,
                author=str(entry.get("author") or "36氪快讯"),
                published_at=published,
                profile=cfg.profile if cfg.profile is not None else default_profile,
                metadata={
                    "category": cfg.category or default_category or "cn-tech",
                    "source_name": "36氪快讯",
                    "provider": "kr36",
                },
            )
        )
    return items


_PROVIDER_HANDLERS: dict[str, ProviderHandler] = {
    "v2ex": _fetch_v2ex,
    "juejin": _fetch_juejin,
    "cls": _fetch_cls,
    "kr36": _fetch_kr36,
}


def register_chinese_provider(name: str, handler: ProviderHandler) -> None:
    """Register an additional Chinese source provider handler at runtime."""
    _PROVIDER_HANDLERS[name] = handler


class ChineseSourceScraper(BaseScraper):
    """Fetch items from configured Chinese public-API providers."""

    def __init__(self, config: ChineseSourcesConfig, http_client: httpx.AsyncClient):
        super().__init__(config, http_client)
        self.config = config

    async def fetch(self, since: datetime) -> FetchResult:
        result = FetchResult()
        if not self.config.enabled:
            return result

        for provider_cfg in self.config.providers:
            if not provider_cfg.enabled:
                continue
            handler = _PROVIDER_HANDLERS.get(provider_cfg.name)
            if handler is None:
                result.fail(
                    provider_cfg.name,
                    ValueError(f"Unsupported Chinese source provider: {provider_cfg.name}"),
                )
                continue
            await result.collect(
                provider_cfg.name,
                handler(
                    self.client,
                    provider_cfg,
                    since,
                    self.config.category,
                    self.config.profile,
                ),
            )

        # Deduplicate by item.id while preserving order.
        result.items = list({item.id: item for item in result.items}.values())
        return result

"""Pre-analysis link truth verification guard inspired by real200.

Filters out broken URLs, Ghost-200 soft-404 pages, and empty SPA shells before
items consume LLM tokens or enter published digests.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
import logging
import re
from typing import Any, List, Optional

from bs4 import BeautifulSoup
import httpx

from ..models import ContentItem, Real200GuardConfig
from ..url_security import UnsafeURLError, safe_request

logger = logging.getLogger(__name__)

_SOFT_404_PATTERNS = (
    re.compile(r"\b404\b.{0,40}\bnot found\b", re.IGNORECASE),
    re.compile(r"\bpage not found\b", re.IGNORECASE),
    re.compile(r"\bthis page (?:could not|cannot) be found\b", re.IGNORECASE),
    re.compile(r"页面不存在|找不到该页面|抱歉，您访问的页面|内容已删除"),
)

_MAX_GUARD_BYTES = 512 * 1024  # 512 KiB is plenty to verify page truth.


@dataclass
class Real200GuardReport:
    """Summary of link truth verification before AI/digest stages."""

    enabled: bool = False
    checked: int = 0
    passed: int = 0
    dropped: int = 0
    skipped: int = 0
    dropped_items: List[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "enabled": self.enabled,
            "checked": self.checked,
            "passed": self.passed,
            "dropped": self.dropped,
            "skipped": self.skipped,
            "dropped_items": self.dropped_items[:20],
        }


def _count_visible_words(html_text: str) -> tuple[str, int]:
    soup = BeautifulSoup(html_text, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    body_text = soup.get_text(" ", strip=True)
    latin_words = re.findall(r"[A-Za-z0-9_]+", body_text)
    cjk_chars = re.findall(r"[\u3400-\u9fff]", body_text)
    # Count CJK characters as half-word equivalents so Chinese pages pass fairly.
    word_equiv = len(latin_words) + int(len(cjk_chars) * 0.6)
    return f"{title}\n{body_text[:1500]}", word_equiv


def _is_soft_404(sample_text: str) -> bool:
    for pattern in _SOFT_404_PATTERNS:
        if pattern.search(sample_text):
            return True
    return False


async def _check_single_url(
    client: httpx.AsyncClient,
    url: str,
    config: Real200GuardConfig,
) -> tuple[bool, Optional[str]]:
    """Return (keep_item, drop_reason)."""
    try:
        resp = await safe_request(
            client,
            "GET",
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (compatible; HorizonStudio-real200/1.0)",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            },
            timeout=config.timeout_sec,
            max_bytes=_MAX_GUARD_BYTES,
        )
    except UnsafeURLError as exc:
        return False, f"unsafe_url:{exc}"
    except Exception as exc:
        # Network timeouts or TLS blips shouldn't aggressively discard valid news.
        logger.debug("real200_guard network skip for %s: %s", url, exc)
        return True, None

    status = resp.status_code
    # Hard dead links: 404, 410, 451, or 5xx. Keep 403/429 (often bot-walled valid pages).
    if config.drop_on_http_error and (status in {404, 410, 451} or status >= 500):
        return False, f"http_{status}"

    content_type = (resp.headers.get("content-type") or "").lower()
    if "html" not in content_type:
        return True, None

    if status == 200:
        sample_text, words = _count_visible_words(resp.text)
        if config.drop_soft_404 and words < 180 and _is_soft_404(sample_text):
            return False, "ghost_200_soft_404"
        if config.min_words > 0 and words < config.min_words:
            return False, f"empty_spa_shell_words_{words}"

    return True, None


async def filter_items_with_real200(
    items: List[ContentItem],
    config: Real200GuardConfig,
    *,
    http_client: Optional[httpx.AsyncClient] = None,
) -> tuple[List[ContentItem], Real200GuardReport]:
    """Filter items by verifying link truth beyond HTTP 200."""
    if not config.enabled or not items:
        return items, Real200GuardReport(enabled=config.enabled, skipped=len(items))

    report = Real200GuardReport(enabled=True)
    to_check = items[: config.max_urls]
    tail = items[config.max_urls :]
    report.skipped = len(tail)

    semaphore = asyncio.Semaphore(config.concurrency)

    async def _run_with_client(client: httpx.AsyncClient) -> List[ContentItem]:
        async def _eval(item: ContentItem) -> tuple[ContentItem, bool, Optional[str]]:
            # Items already coming from real200 itself are anomaly reports; never drop them.
            if item.source_type.value == "real200":
                return item, True, None
            async with semaphore:
                keep, reason = await _check_single_url(client, str(item.url), config)
                return item, keep, reason

        outcomes = await asyncio.gather(*(_eval(item) for item in to_check))
        kept: List[ContentItem] = []
        for item, keep, reason in outcomes:
            if item.source_type.value == "real200":
                report.skipped += 1
                kept.append(item)
                continue
            report.checked += 1
            if keep:
                report.passed += 1
                kept.append(item)
            else:
                report.dropped += 1
                report.dropped_items.append(
                    {
                        "id": item.id,
                        "title": item.title[:80],
                        "url": str(item.url),
                        "reason": reason or "rejected",
                    }
                )
        kept.extend(tail)
        return kept

    if http_client is not None:
        kept_items = await _run_with_client(http_client)
    else:
        async with httpx.AsyncClient(timeout=config.timeout_sec) as client:
            kept_items = await _run_with_client(client)

    return kept_items, report

"""Unit tests for real200 Truth Index scraper and real200 link truth guard."""

import asyncio
from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock, patch

import httpx

from src.models import (
    ContentItem,
    Real200GuardConfig,
    Real200SourceConfig,
    SourceType,
)
from src.processing.real200_filter import filter_items_with_real200
from src.scrapers.real200 import Real200BenchmarkScraper


def _resp(url: str, *, status_code: int = 200, json_data=None, text_data: str = "", content_type: str = "text/html"):
    req = httpx.Request("GET", url)
    if json_data is not None:
        return httpx.Response(status_code=status_code, json=json_data, request=req)
    return httpx.Response(
        status_code=status_code,
        text=text_data,
        headers={"content-type": content_type},
        request=req,
    )


def test_real200_benchmark_scraper_extracts_diffs_and_leaks():
    now = datetime.now(timezone.utc)
    payload = {
        "generated_at": now.isoformat(),
        "diffs": [
            {
                "name": "Cursor",
                "category": "AI Labs & Docs",
                "url": "https://www.cursor.com/",
                "old_score": 92,
                "new_score": 96,
                "delta": 4,
                "old_grade": "A",
                "new_grade": "A+",
                "old_leaks": 0,
                "new_leaks": 0,
            }
        ],
        "sites": [
            {
                "name": "BrokenSite",
                "category": "Open-Source Frameworks",
                "input_url": "https://broken.example.com/",
                "http_status": 200,
                "ttfb_ms": 210,
                "score": 55,
                "grade": "D",
                "p0": 1,
                "ghost_200_leaks": 1,
                "llms_status": 404,
                "bot_access": {"Googlebot": "allowed", "GPTBot": "blocked"},
                "findings": [
                    {
                        "severity": "P0",
                        "code": "GHOST_DOWNLOAD",
                        "message": "Download link returned HTML login wall",
                    }
                ],
            },
            {
                "name": "HealthySite",
                "category": "Cloud & Dev Infra",
                "input_url": "https://healthy.example.com/",
                "http_status": 200,
                "score": 100,
                "grade": "A+",
                "p0": 0,
                "ghost_200_leaks": 0,
                "findings": [],
            },
        ],
    }

    cfg = Real200SourceConfig(enabled=True, profile="cn-tech")

    async def _run():
        async with httpx.AsyncClient() as client:
            with patch(
                "src.scrapers.real200.safe_request",
                new=AsyncMock(return_value=_resp(cfg.benchmark_url, json_data=payload)),
            ):
                scraper = Real200BenchmarkScraper(cfg, client)
                return await scraper.fetch(now - timedelta(hours=24))

    result = asyncio.run(_run())
    assert result.status == "success"
    assert len(result.items) == 2
    titles = [i.title for i in result.items]
    assert any("Cursor" in t and "+4" in t for t in titles)
    assert any("BrokenSite" in t and "P0 漏油" in t for t in titles)
    assert all(i.source_type == SourceType.REAL200 for i in result.items)


def test_real200_link_guard_drops_soft_404_dead_and_empty_spa_keeps_real_pages():
    now = datetime.now(timezone.utc)

    def make_item(suffix: str, source_type: SourceType = SourceType.RSS) -> ContentItem:
        return ContentItem(
            id=f"test:{suffix}",
            source_type=source_type,
            title=f"Item {suffix}",
            url=f"https://example.com/{suffix}",
            published_at=now,
        )

    items = [
        make_item("good"),
        make_item("dead404"),
        make_item("soft404"),
        make_item("emptyspa"),
        make_item("botwalled403"),
        make_item("r200alert", source_type=SourceType.REAL200),
    ]

    async def fake_safe_request(client, method, url, **kwargs):
        if url.endswith("/good"):
            body = "<html><title>Real Article</title><body>" + ("deep technical insight " * 40) + "</body></html>"
            return _resp(url, status_code=200, text_data=body)
        if url.endswith("/dead404"):
            return _resp(url, status_code=404, text_data="Not Found")
        if url.endswith("/soft404"):
            return _resp(url, status_code=200, text_data="<html><title>404 Page Not Found</title><body>Sorry, page not found.</body></html>")
        if url.endswith("/emptyspa"):
            return _resp(url, status_code=200, text_data="<html><body><div id='app'></div><script>boot()</script></body></html>")
        if url.endswith("/botwalled403"):
            return _resp(url, status_code=403, text_data="Cloudflare challenge")
        raise AssertionError(f"Unexpected URL: {url}")

    cfg = Real200GuardConfig(enabled=True, min_words=20)
    with patch("src.processing.real200_filter.safe_request", new=AsyncMock(side_effect=fake_safe_request)):
        kept, report = asyncio.run(filter_items_with_real200(items, cfg))

    kept_ids = {i.id for i in kept}
    assert kept_ids == {"test:good", "test:botwalled403", "test:r200alert"}
    assert report.checked == 5
    assert report.passed == 2
    assert report.dropped == 3
    reasons = {d["id"]: d["reason"] for d in report.dropped_items}
    assert reasons["test:dead404"] == "http_404"
    assert reasons["test:soft404"] == "ghost_200_soft_404"
    assert reasons["test:emptyspa"].startswith("empty_spa_shell_words_")

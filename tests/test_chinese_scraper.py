"""Unit tests for the pluggable Chinese public-API source scraper."""

import asyncio
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import AsyncMock, patch

import httpx

from src.models import ChineseProviderConfig, ChineseSourcesConfig, Config, SourceType
from src.processing.profiles import ProfileRegistry
from src.scrapers.chinese import ChineseSourceScraper


def _mock_response(url: str, *, json_data=None, text_data: str | None = None, status_code: int = 200):
    req = httpx.Request("GET", url)
    if json_data is not None:
        return httpx.Response(status_code=status_code, json=json_data, request=req)
    return httpx.Response(status_code=status_code, text=text_data or "", request=req)


def test_chinese_scraper_v2ex_juejin_cls_kr36_and_fault_isolation():
    now = datetime.now(timezone.utc)
    recent_ts = int((now - timedelta(hours=2)).timestamp())
    old_ts = int((now - timedelta(hours=72)).timestamp())

    async def fake_safe_request(client, method, url, **kwargs):
        if "v2ex.com" in url:
            return _mock_response(
                url,
                json_data=[
                    {
                        "id": 1001,
                        "title": "V2EX 新帖子",
                        "url": "https://www.v2ex.com/t/1001",
                        "content_rendered": "<p>正文内容</p>",
                        "created": recent_ts,
                        "replies": 18,
                        "member": {"username": "alice"},
                        "node": {"name": "programmer"},
                    },
                    {
                        "id": 1000,
                        "title": "V2EX 旧帖子",
                        "url": "https://www.v2ex.com/t/1000",
                        "created": old_ts,
                    },
                ],
            )
        if "juejin.cn" in url:
            return _mock_response(
                url,
                json_data={
                    "data": [
                        {
                            "item_info": {
                                "article_info": {
                                    "article_id": "740001",
                                    "title": "掘金 AI 工程实践",
                                    "brief_content": "摘要内容",
                                    "ctime": str(recent_ts),
                                    "digg_count": 42,
                                    "comment_count": 9,
                                },
                                "author_user_info": {"user_name": "bob"},
                            }
                        }
                    ]
                },
            )
        if "cls.cn" in url:
            raise httpx.ConnectTimeout("simulated timeout")
        if "36kr.com" in url:
            rss_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
            <rss version="2.0"><channel><title>36Kr</title>
            <item>
              <title>36氪快讯测试</title>
              <link>https://36kr.com/newsflashes/999</link>
              <description>&lt;p&gt;快讯详情&lt;/p&gt;</description>
              <pubDate>{now.strftime('%a, %d %b %Y %H:%M:%S GMT')}</pubDate>
            </item></channel></rss>"""
            return _mock_response(url, text_data=rss_xml)
        raise AssertionError(f"Unexpected URL: {url}")

    cfg = ChineseSourcesConfig(
        enabled=True,
        providers=[
            ChineseProviderConfig(name="v2ex", profile="cn-tech"),
            ChineseProviderConfig(name="juejin", profile="cn-tech"),
            ChineseProviderConfig(name="cls", profile="finance-news"),
            ChineseProviderConfig(name="kr36", profile="cn-tech"),
        ],
    )

    async def _run():
        async with httpx.AsyncClient() as client:
            with patch("src.scrapers.chinese.safe_request", new=AsyncMock(side_effect=fake_safe_request)):
                scraper = ChineseSourceScraper(cfg, client)
                return await scraper.fetch(now - timedelta(hours=24))

    result = asyncio.run(_run())

    assert result.status == "partial_failure"
    assert "cls" in result.failures
    assert len(result.items) == 3
    ids = {item.id for item in result.items}
    assert "chinese:v2ex:1001" in ids
    assert "chinese:juejin:740001" in ids
    assert any(item.id.startswith("chinese:kr36:") for item in result.items)
    assert all(item.source_type == SourceType.CHINESE for item in result.items)


def test_github_config_and_cn_tech_profile_validate():
    root = Path(__file__).resolve().parents[1]
    raw = (root / "data" / "config.github.json").read_text(encoding="utf-8")
    cfg = Config.model_validate_json(raw)
    profiles = ProfileRegistry.load(root / cfg.processing.profiles_dir, cfg.processing.default_profile)
    profiles.validate_source_references(cfg.sources.model_dump(mode="json"))
    assert "cn-tech" in profiles.ids
    assert cfg.sources.chinese is not None and cfg.sources.chinese.enabled is True
    assert cfg.notifications is not None and len(cfg.notifications.channels) >= 4
    assert cfg.web_export.enabled is True

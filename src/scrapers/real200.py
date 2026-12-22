"""Scraper ingesting site health anomalies and score diffs from real200 Truth Index."""

from __future__ import annotations

from datetime import datetime, timezone
import logging
import re
from typing import Any, List, Optional

from dateutil.parser import isoparse
import httpx

from ..models import ContentItem, Real200SourceConfig, SourceType
from ..url_security import DEFAULT_MAX_ARTICLE_BYTES, safe_request
from .base import BaseScraper, FetchResult

logger = logging.getLogger(__name__)


def _parse_utc(value: Optional[str]) -> datetime:
    if not value:
        return datetime.now(timezone.utc)
    try:
        dt = isoparse(value)
        return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)
    except Exception:
        return datetime.now(timezone.utc)


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9_-]+", "-", value.lower()).strip("-") or "site"


def _blocked_bots(bot_access: Any) -> list[str]:
    if not isinstance(bot_access, dict):
        return []
    return [
        bot
        for bot, state in bot_access.items()
        if str(state).lower() not in {"allowed", "allow", "ok"}
    ]


class Real200BenchmarkScraper(BaseScraper):
    """Fetch notable score diffs, Ghost-200 leaks, and P0 site anomalies from real200."""

    def __init__(self, config: Real200SourceConfig, http_client: httpx.AsyncClient):
        super().__init__(config, http_client)
        self.config = config

    async def fetch(self, since: datetime) -> FetchResult:
        result = FetchResult()
        if not self.config.enabled:
            return result

        await result.collect("real200_truth_index", self._fetch_benchmark(since))
        return result

    async def _fetch_benchmark(self, since: datetime) -> List[ContentItem]:
        resp = await safe_request(
            self.client,
            "GET",
            self.config.benchmark_url,
            headers={"Accept": "application/json", "User-Agent": "HorizonStudio/1.0"},
            max_bytes=DEFAULT_MAX_ARTICLE_BYTES,
        )
        resp.raise_for_status()
        payload = resp.json()
        if not isinstance(payload, dict):
            raise ValueError("Unexpected real200 benchmark payload; expected JSON object")

        generated_at = _parse_utc(payload.get("generated_at"))
        date_tag = generated_at.strftime("%Y-%m-%d")
        sites_by_url = {
            str(s.get("input_url") or s.get("final_url") or "").rstrip("/"): s
            for s in (payload.get("sites") or [])
            if isinstance(s, dict)
        }

        items: List[ContentItem] = []
        seen_urls: set[str] = set()

        # 1. Score diffs / notable movers
        if self.config.include_diffs:
            raw_diffs = [
                *(payload.get("notable_movers") or []),
                *(payload.get("diffs") or []),
            ]
            for diff in raw_diffs:
                if not isinstance(diff, dict):
                    continue
                delta = int(diff.get("delta") or 0)
                if abs(delta) < self.config.min_score_delta and int(diff.get("new_leaks") or 0) <= int(diff.get("old_leaks") or 0):
                    continue
                url = str(diff.get("url") or "").strip()
                name = str(diff.get("name") or url).strip()
                norm_url = url.rstrip("/")
                if not url or norm_url in seen_urls:
                    continue
                seen_urls.add(norm_url)

                direction = f"+{delta}" if delta > 0 else str(delta)
                site_detail = sites_by_url.get(norm_url, {})
                findings = site_detail.get("findings") or []
                finding_lines = [
                    f"- [{f.get('severity', 'INFO')}] {f.get('code', '')}: {f.get('message', '')}"
                    for f in findings[:5]
                    if isinstance(f, dict)
                ]
                blocked = _blocked_bots(site_detail.get("bot_access"))
                content_parts = [
                    f"real200 每日真活审计监测到 **{name}**（{diff.get('category', 'Web')}）发生明显变化：",
                    f"- 评分变化：{diff.get('old_score')} ({diff.get('old_grade')}) → **{diff.get('new_score')} ({diff.get('new_grade')})**（{direction}）",
                    f"- Ghost-200 静默漏油：{diff.get('old_leaks', 0)} → {diff.get('new_leaks', 0)}",
                ]
                if blocked:
                    content_parts.append(f"- 拦截 AI/搜索爬虫：{', '.join(blocked)}")
                if finding_lines:
                    content_parts.append("核心诊断信号：\n" + "\n".join(finding_lines))

                items.append(
                    ContentItem(
                        id=f"real200:diff:{date_tag}:{_slug(name)}",
                        source_type=SourceType.REAL200,
                        title=f"[real200 异动] {name} 真活分 {diff.get('old_score')}→{diff.get('new_score')} ({direction}, {diff.get('new_grade')})",
                        url=url,
                        content="\n".join(content_parts),
                        author="real200 Truth Index",
                        published_at=generated_at,
                        profile=self.config.profile,
                        metadata={
                            "source_name": "real200 Truth Index",
                            "category": self.config.category or "site-truth",
                            "score": max(60, abs(delta) * 15),
                            "real200_score": diff.get("new_score"),
                            "real200_grade": diff.get("new_grade"),
                            "ghost_200_leaks": diff.get("new_leaks", 0),
                        },
                    )
                )

        # 2. Ghost-200 leaks, P0 failures, or low-scoring major sites
        if self.config.include_ghost_leaks:
            flagged_sites = []
            for site in payload.get("sites") or []:
                if not isinstance(site, dict):
                    continue
                leaks = int(site.get("ghost_200_leaks") or 0)
                p0 = int(site.get("p0") or 0)
                score = int(site.get("score") if site.get("score") is not None else 100)
                if leaks > 0 or p0 > 0 or score < self.config.max_score_alert:
                    flagged_sites.append((leaks > 0 or p0 > 0, -score, site))
            flagged_sites.sort(key=lambda t: (not t[0], -t[1]))

            for _, _, site in flagged_sites:
                if len(items) >= self.config.max_items:
                    break
                url = str(site.get("input_url") or site.get("final_url") or "").strip()
                norm_url = url.rstrip("/")
                if not url or norm_url in seen_urls:
                    continue
                seen_urls.add(norm_url)

                name = str(site.get("name") or site.get("host") or url).strip()
                leaks = int(site.get("ghost_200_leaks") or 0)
                p0 = int(site.get("p0") or 0)
                score = int(site.get("score") or 0)
                grade = str(site.get("grade") or "F")
                blocked = _blocked_bots(site.get("bot_access"))
                findings = [
                    f"- [{f.get('severity')}] {f.get('code')}: {f.get('message')}"
                    for f in (site.get("findings") or [])[:5]
                    if isinstance(f, dict)
                ]
                tag = "P0 漏油" if (leaks > 0 or p0 > 0) else "低分预警"
                content_parts = [
                    f"real200 每日真活审计发现 **{name}**（{site.get('category', 'Web')}）存在健康度问题：",
                    f"- 当前评级：**{grade} ({score}/100)** | HTTP {site.get('http_status')} | TTFB {site.get('ttfb_ms')}ms",
                    f"- P0 故障：{p0} | Ghost-200 静默漏油：{leaks} | llms.txt: HTTP {site.get('llms_status')}",
                ]
                if blocked:
                    content_parts.append(f"- 拦截爬虫：{', '.join(blocked)}")
                if findings:
                    content_parts.append("诊断明细：\n" + "\n".join(findings))

                items.append(
                    ContentItem(
                        id=f"real200:alert:{date_tag}:{_slug(name)}",
                        source_type=SourceType.REAL200,
                        title=f"[real200 {tag}] {name} 评级 {grade} ({score}/100, Ghost-200: {leaks})",
                        url=url,
                        content="\n".join(content_parts),
                        author="real200 Truth Index",
                        published_at=_parse_utc(site.get("checked_at")) or generated_at,
                        profile=self.config.profile,
                        metadata={
                            "source_name": "real200 Truth Index",
                            "category": self.config.category or "site-truth",
                            "score": 150 if (leaks > 0 or p0 > 0) else 80,
                            "real200_score": score,
                            "real200_grade": grade,
                            "ghost_200_leaks": leaks,
                        },
                    )
                )

        return items[: self.config.max_items]

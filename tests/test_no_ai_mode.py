"""Unit tests for --no-ai pure aggregation mode and zero-cost AI config templates."""

import asyncio
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import AsyncMock, patch

from src.models import (
    AIConfig,
    AIProvider,
    Config,
    ContentItem,
    DigestConfig,
    SourceType,
    SourcesConfig,
    WebExportConfig,
)
from src.orchestrator import HorizonOrchestrator
from src.processing.profiles import ProfileRegistry
from src.storage.manager import StorageManager


def _make_item(item_id: str, title: str, score: int, descendants: int) -> ContentItem:
    return ContentItem(
        id=item_id,
        source_type=SourceType.CHINESE,
        title=title,
        url=f"https://example.com/{item_id.replace(':', '/')}",
        content=f"这是 {title} 的原始正文摘录内容。",
        author="tester",
        published_at=datetime.now(timezone.utc),
        profile="cn-tech",
        metadata={
            "source_name": "V2EX",
            "category": "cn-tech",
            "score": score,
            "descendants": descendants,
        },
    )


def test_no_ai_mode_runs_full_pipeline_without_creating_ai_client(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    root = Path(__file__).resolve().parents[1]
    profiles = ProfileRegistry.load(root / "profiles", "cn-tech")
    storage = StorageManager(data_dir=str(tmp_path / "data"))

    cfg = Config(
        ai=AIConfig(
            enabled=False,
            provider=AIProvider.DEEPSEEK,
            model="deepseek-chat",
            api_key_env="NON_EXISTENT_API_KEY",
            languages=["zh"],
        ),
        sources=SourcesConfig(),
        digest=DigestConfig(max_items=5),
        web_export=WebExportConfig(enabled=True, output_dir=str(tmp_path / "docs" / "api")),
    )

    orchestrator = HorizonOrchestrator(cfg, storage, profiles=profiles)
    fake_items = [
        _make_item("chinese:v2ex:1", "低互动帖子", score=2, descendants=1),
        _make_item("chinese:v2ex:2", "高互动帖子", score=120, descendants=45),
    ]

    with (
        patch.object(orchestrator, "fetch_all_sources", new=AsyncMock(return_value=fake_items)),
        patch("src.orchestrator.create_ai_client", side_effect=AssertionError("AI client must not be created")),
    ):
        asyncio.run(orchestrator.run(force_hours=24))

    summaries = list((tmp_path / "data" / "summaries").glob("horizon-*-zh.md"))
    assert len(summaries) == 1
    md = summaries[0].read_text(encoding="utf-8")
    assert "高互动帖子" in md
    assert (tmp_path / "docs" / "api" / "index.json").exists()
    assert (tmp_path / "docs" / "api" / "runs.json").exists()


def test_zero_cost_config_templates_validate():
    root = Path(__file__).resolve().parents[1]
    for filename in ("config.github-models.json", "config.gemini-free.json"):
        raw = (root / "data" / filename).read_text(encoding="utf-8")
        cfg = Config.model_validate_json(raw)
        profiles = ProfileRegistry.load(root / cfg.processing.profiles_dir, cfg.processing.default_profile)
        profiles.validate_source_references(cfg.sources.model_dump(mode="json"))
        assert cfg.web_export.enabled is True

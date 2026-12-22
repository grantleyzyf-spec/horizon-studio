"""Unit tests for the static JSON web admin exporter."""

from datetime import datetime, timezone
import json

from src.models import (
    ClassificationResult,
    ContentAnalysis,
    ContentArtifact,
    ContentBlock,
    ContentItem,
    ProcessingResult,
    SourceType,
    WebExportConfig,
)
from src.services.web_export import WebApiExporter


def _sample_item(item_id: str, title: str, score: float) -> ContentItem:
    return ContentItem(
        id=item_id,
        source_type=SourceType.CHINESE,
        title=title,
        url=f"https://example.com/{item_id.replace(':', '/')}",
        published_at=datetime(2026, 12, 22, 1, 0, tzinfo=timezone.utc),
        profile="cn-tech",
        metadata={"category": "cn-tech", "source_name": "V2EX"},
        processing=ProcessingResult(
            classification=ClassificationResult(profile="cn-tech", method="source_override"),
            analysis=ContentAnalysis(score=score, reason="important", summary="short", tags=["AI", "开源"]),
            artifacts={
                "zh": ContentArtifact(
                    language="zh",
                    title=f"优化标题：{title}",
                    blocks=[
                        ContentBlock(
                            id="summary",
                            title="核心摘要",
                            content="这是测试摘要正文。",
                            primary=True,
                        )
                    ],
                )
            },
        ),
    )


def test_web_exporter_writes_digest_index_and_merges_runs(tmp_path):
    cfg = WebExportConfig(enabled=True, output_dir=str(tmp_path / "api"), max_runs=2)
    exporter = WebApiExporter(cfg)

    items = [_sample_item("chinese:v2ex:1", "低分条目", 7.2), _sample_item("chinese:v2ex:2", "高分条目", 9.1)]
    written = exporter.export_run(
        date="2026-12-21",
        languages=["zh"],
        items=items,
        markdown_by_lang={"zh": "# 2026-12-21"},
        total_fetched=20,
        fetch_report={"status": "success", "sources": []},
        token_usage={"total_tokens": 1200, "input_tokens": 900, "output_tokens": 300},
        notifications=[{"name": "wecom", "status": "success"}],
        source_label_fn=lambda item: item.metadata.get("source_name", "unknown"),
    )
    assert written["digest"].exists()
    digest = json.loads(written["digest"].read_text(encoding="utf-8"))
    # Sorted descending by score
    assert [i["score"] for i in digest["items"]] == [9.1, 7.2]
    assert digest["items"][0]["artifacts"]["zh"]["title"] == "优化标题：高分条目"

    # Run 2 and Run 3 to verify index merge and max_runs=2 capping
    exporter.export_run(
        date="2026-12-22",
        languages=["zh"],
        items=[items[1]],
        markdown_by_lang={"zh": "# 2026-12-22"},
        total_fetched=10,
        fetch_report=None,
        token_usage=None,
        notifications=[],
        source_label_fn=lambda item: "V2EX",
    )
    exporter.export_run(
        date="2026-12-22",
        languages=["zh"],
        items=[],
        markdown_by_lang={},
        total_fetched=0,
        fetch_report=None,
        token_usage=None,
        notifications=[],
        source_label_fn=lambda item: "V2EX",
        status="failure",
        error="rate limited",
    )

    index = json.loads((tmp_path / "api" / "index.json").read_text(encoding="utf-8"))
    assert [d["date"] for d in index["digests"]] == ["2026-12-22", "2026-12-21"]

    runs = json.loads((tmp_path / "api" / "runs.json").read_text(encoding="utf-8"))
    assert len(runs["runs"]) == 2
    assert runs["runs"][0]["status"] == "failure"
    assert runs["runs"][0]["error"] == "rate limited"

"""Export structured JSON API artifacts for the zero-server web admin."""

from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from .._file_utils import _atomic_write_text
from ..models import ContentItem, WebExportConfig
from ..storage.manager import safe_output_path


def _read_json_safe(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _serialize_item(
    item: ContentItem,
    *,
    source_label: str,
) -> dict[str, Any]:
    processing = item.processing
    analysis = processing.analysis if processing else None
    classification = processing.classification if processing else None
    artifacts_dict: dict[str, Any] = {}
    if processing:
        for lang, artifact in processing.artifacts.items():
            artifacts_dict[lang] = {
                "title": artifact.title,
                "blocks": [
                    {
                        "id": block.id,
                        "title": block.title,
                        "content": block.content,
                        "primary": block.primary,
                        "source_refs": list(block.source_refs),
                    }
                    for block in artifact.blocks
                ],
                "sources": [
                    {"id": src.id, "title": src.title, "url": src.url}
                    for src in artifact.sources
                ],
            }

    return {
        "id": item.id,
        "title": item.title,
        "url": str(item.url),
        "source_type": item.source_type.value,
        "source_label": source_label,
        "category": item.metadata.get("category") or "other",
        "profile": classification.profile if classification else (
            item.profile if isinstance(item.profile, str) else None
        ),
        "author": item.author,
        "published_at": item.published_at.astimezone(timezone.utc).isoformat(),
        "score": analysis.score if analysis else None,
        "reason": analysis.reason if analysis else None,
        "analysis_summary": analysis.summary if analysis else None,
        "tags": list(analysis.tags) if analysis else [],
        "comments_count": len(item.comments),
        "merged_sources": item.metadata.get("merged_sources", []),
        "artifacts": artifacts_dict,
    }


class WebApiExporter:
    """Writes static JSON files consumed by the zero-server web admin."""

    def __init__(self, config: WebExportConfig):
        self.config = config
        self.root = Path(config.output_dir)
        self.digests_dir = self.root / "digests"

    def export_run(
        self,
        *,
        date: str,
        languages: List[str],
        items: List[ContentItem],
        markdown_by_lang: Dict[str, str],
        total_fetched: int,
        fetch_report: Optional[dict[str, Any]],
        token_usage: Optional[dict[str, Any]],
        notifications: List[dict[str, Any]],
        source_label_fn: Callable[[ContentItem], str],
        real200_guard: Optional[dict[str, Any]] = None,
        status: str = "success",
        error: Optional[str] = None,
    ) -> dict[str, Path]:
        if not self.config.enabled:
            return {}

        self.root.mkdir(parents=True, exist_ok=True)
        self.digests_dir.mkdir(parents=True, exist_ok=True)
        generated_at = datetime.now(timezone.utc).isoformat()

        serialized_items = [
            _serialize_item(item, source_label=source_label_fn(item))
            for item in items
        ]
        serialized_items.sort(
            key=lambda entry: (entry["score"] is not None, entry["score"] or -1.0),
            reverse=True,
        )

        written: dict[str, Path] = {}

        # 1. Per-day digest JSON (only written when status is not pure failure or items exist).
        if status == "success" or serialized_items:
            digest_payload: dict[str, Any] = {
                "date": date,
                "generated_at": generated_at,
                "languages": languages,
                "total_fetched": total_fetched,
                "selected_count": len(serialized_items),
                "profiles": sorted({i["profile"] for i in serialized_items if i["profile"]}),
                "categories": sorted({i["category"] for i in serialized_items if i["category"]}),
                "items": serialized_items,
            }
            if self.config.include_markdown:
                digest_payload["markdown"] = markdown_by_lang

            digest_path = safe_output_path(self.digests_dir, f"{date}.json")
            _atomic_write_text(
                digest_path,
                json.dumps(digest_payload, ensure_ascii=False, indent=2) + "\n",
            )
            written["digest"] = digest_path

            # 2. Merge into index.json
            index_path = self.root / "index.json"
            existing_index = _read_json_safe(index_path, {"digests": []})
            existing_rows = (
                existing_index.get("digests", [])
                if isinstance(existing_index, dict) and isinstance(existing_index.get("digests"), list)
                else []
            )
            by_date: dict[str, dict[str, Any]] = {
                str(row["date"]): row
                for row in existing_rows
                if isinstance(row, dict) and row.get("date")
            }
            by_date[date] = {
                "date": date,
                "generated_at": generated_at,
                "languages": languages,
                "total_fetched": total_fetched,
                "selected_count": len(serialized_items),
                "profiles": digest_payload["profiles"],
                "top_titles": [
                    (
                        item["artifacts"].get(languages[0], {}).get("title")
                        if languages and languages[0] in item["artifacts"]
                        else item["title"]
                    )
                    for item in serialized_items[:3]
                ],
                "path": f"digests/{date}.json",
            }
            sorted_digests = sorted(
                by_date.values(), key=lambda row: str(row["date"]), reverse=True
            )
            index_payload = {
                "updated_at": generated_at,
                "count": len(sorted_digests),
                "digests": sorted_digests,
            }
            _atomic_write_text(
                index_path,
                json.dumps(index_payload, ensure_ascii=False, indent=2) + "\n",
            )
            written["index"] = index_path

        # 3. Append run record into runs.json
        runs_path = self.root / "runs.json"
        existing_runs = _read_json_safe(runs_path, {"runs": []})
        run_list = (
            existing_runs.get("runs", [])
            if isinstance(existing_runs, dict) and isinstance(existing_runs.get("runs"), list)
            else []
        )
        run_record: dict[str, Any] = {
            "date": date,
            "generated_at": generated_at,
            "status": status,
            "languages": languages,
            "total_fetched": total_fetched,
            "selected_count": len(serialized_items),
            "fetch_report": fetch_report,
            "token_usage": token_usage,
            "notifications": notifications,
            "real200_guard": real200_guard,
        }
        if error:
            run_record["error"] = error
        updated_runs = [run_record, *[r for r in run_list if isinstance(r, dict)]][
            : self.config.max_runs
        ]
        _atomic_write_text(
            runs_path,
            json.dumps(
                {"updated_at": generated_at, "runs": updated_runs},
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
        )
        written["runs"] = runs_path
        return written

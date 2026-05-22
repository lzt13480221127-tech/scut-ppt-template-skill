#!/usr/bin/env python3
"""Create a clean local workspace for a SCUT-style presentation/report task."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
BUNDLED_ASSETS = SKILL_DIR / "assets"

PROFILES = [
    "academic-report",
    "thesis-defense",
    "course-presentation",
    "group-meeting",
    "student-activity",
    "admin-briefing",
]


def copy_tree_contents(src: Path, dst: Path) -> list[str]:
    copied: list[str] = []
    if not src.exists():
        return copied
    dst.mkdir(parents=True, exist_ok=True)
    for item in src.rglob("*"):
        if item.is_dir() or item.name == ".gitkeep":
            continue
        rel = item.relative_to(src)
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            continue
        shutil.copy2(item, target)
        copied.append(str(target.relative_to(dst)))
    return copied


def write_if_missing(path: Path, text: str) -> None:
    if not path.exists():
        path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--profile", choices=PROFILES, default="course-presentation")
    parser.add_argument("--language", choices=["zh", "en", "bilingual"], default="zh")
    parser.add_argument("--slides", type=int, default=10)
    parser.add_argument("--no-bundled-assets", action="store_true")
    args = parser.parse_args()

    workspace = args.workspace.resolve()
    dirs = [
        "source",
        "data/raw",
        "data/processed",
        "assets/logos",
        "assets/templates",
        "assets/fonts",
        "assets/images",
        "figures",
        "figures/_shared",
        "planning",
        "output/private",
        "output/previews",
        "output/versions",
    ]
    for folder in dirs:
        (workspace / folder).mkdir(parents=True, exist_ok=True)

    manifest = {
        "profile": args.profile,
        "language": args.language,
        "planned_slides": args.slides,
        "source_dir": "source",
        "raw_data_dir": "data/raw",
        "processed_data_dir": "data/processed",
        "logo_dir": "assets/logos",
        "template_dir": "assets/templates",
        "font_dir": "assets/fonts",
        "figure_dir": "figures",
        "private_output_dir": "output/private",
        "preview_output_dir": "output/previews",
        "version_output_dir": "output/versions",
        "revision_log": "planning/revision-log.md",
        "style_rules": "planning/style-rules.md",
        "figure_plan": "planning/figure-plan.md",
        "speaker_notes": "planning/speaker-notes.md",
        "speaker_note_locks": "planning/speaker-note-locks.json",
        "bundled_assets_copied": not args.no_bundled_assets,
        "notes": [
            "Place user source files in source/.",
            "Place authorized SCUT logos and PPT templates in assets/.",
            "Place raw CSV, Excel, or statistical data in data/raw/.",
            "Never overwrite user-provided or previously delivered PPTX files.",
            "Write every revision to output/versions/.",
        ],
    }

    write_if_missing(
        workspace / "planning" / "revision-log.md",
        "# Revision Log\n\nRecord every update: base file, new file, user request, changed slides, preserved edits, and persistent style rules.\n",
    )
    write_if_missing(
        workspace / "planning" / "style-rules.md",
        "# Style Rules\n\nRecord user-confirmed style preferences and template choices here.\n",
    )
    write_if_missing(
        workspace / "planning" / "figure-plan.md",
        "# Figure Plan\n\nRecord chart claims, data sources, chart types, output paths, and whether each chart is native PPT or externally generated.\n",
    )
    write_if_missing(
        workspace / "planning" / "speaker-notes.md",
        "# Speaker Notes\n\nRecord generated or user-provided per-slide speaker notes here.\n",
    )
    write_if_missing(
        workspace / "planning" / "speaker-note-locks.json",
        json.dumps({"slides": {}}, ensure_ascii=False, indent=2),
    )
    write_if_missing(
        workspace / "figures" / "_shared" / "README.md",
        "# Figure Workflow\n\nCreate one folder per important chart with code/, data/, outputs/, sources/, and README.md.\n",
    )

    if not args.no_bundled_assets:
        manifest["copied_bundled_assets"] = {
            "logos": copy_tree_contents(BUNDLED_ASSETS / "logos", workspace / "assets" / "logos"),
            "templates": copy_tree_contents(BUNDLED_ASSETS / "templates", workspace / "assets" / "templates"),
            "fonts": copy_tree_contents(BUNDLED_ASSETS / "fonts", workspace / "assets" / "fonts"),
        }

    (workspace / "scut_ppt_task.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"workspace": str(workspace), **manifest}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Validate an article JSON payload, render its local 1600x840 cover, and append it to Google Sheets via gsheets batch JSON."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"


def main() -> None:
    parser = argparse.ArgumentParser(description="Lint, render cover, and append article row to Google Sheet.")
    parser.add_argument("--json", required=True, help="Path to article JSON payload")
    parser.add_argument("--sheet-id", default=os.getenv("HASHNODE_SHEET_ID", ""), help="Google Spreadsheet ID")
    parser.add_argument("--tab", default="Hashnode GEO Pipeline", help="Sheet tab name")
    parser.add_argument("--push-cover", action="store_true", help="Git commit & push cover PNG to GitHub")
    parser.add_argument("--skip-lint", action="store_true", help="Skip GEO linter (not recommended)")
    args = parser.parse_args()

    if not args.sheet_id:
        print("ERROR: Provide --sheet-id or set HASHNODE_SHEET_ID.", file=sys.stderr)
        sys.exit(1)

    article = json.loads(Path(args.json).read_text(encoding="utf-8"))

    if not args.skip_lint:
        subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "lint_geo_article.py"), "--json", args.json],
            check=True,
        )

    cover_spec = article.get("Cover_Spec", {})
    slug = article["Slug"]
    cmd = [
        sys.executable,
        str(SCRIPTS_DIR / "render_cover.py"),
        "--slug",
        slug,
        "--eyebrow",
        cover_spec.get("eyebrow", "ENGINEERING GUIDE"),
        "--headline",
        cover_spec.get("headline", article["Title"][:58]),
        "--highlight",
        cover_spec.get("highlight", ""),
        "--subtitle",
        cover_spec.get("subtitle", article.get("Subtitle", "")[:70]),
        "--badges",
        cover_spec.get("badges", "Node.js,n8n,Gemini"),
        "--theme",
        cover_spec.get("theme", "obsidian"),
    ]
    if args.push_cover:
        cmd.append("--push")

    render_res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    print(render_res.stdout.strip())

    raw_url = article.get("Cover_Image_URL", "")
    for line in render_res.stdout.splitlines():
        if line.startswith("GITHUB_RAW_URL:"):
            raw_url = line.split("GITHUB_RAW_URL:", 1)[1].strip()

    today = dt.datetime.now().strftime("%Y-%m-%d")
    row_values = [
        str(article.get("ID", f"HN-{today.replace('-', '')}-01")),
        str(article.get("Date", today)),
        str(article.get("Topic", article["Title"])),
        str(article.get("Primary_Keyword", "")),
        str(article.get("Secondary_Keywords", "")),
        str(article.get("PAA_Questions", "")),
        str(article.get("Search_Intent", "How-To Tutorial")),
        str(article.get("GEO_Target_Score", "95/100")),
        str(article["Title"]),
        str(article.get("Subtitle", "")),
        str(slug),
        json.dumps(article["Tags_JSON"]) if not isinstance(article["Tags_JSON"], str) else article["Tags_JSON"],
        str(article["SEO_Meta_Title"]),
        str(article["SEO_Meta_Desc"]),
        str(article.get("Cover_Image_Prompt", "")),
        raw_url,
        str(article["Content_Markdown"]),
        str(article.get("Source_Links", "")),
        str(article.get("Status", "Ready")),
        "",
        "",
        "",
        "",
    ]

    batch_ops = [
        {
            "op": "append",
            "range": f"{args.tab}!A1",
            "data": [row_values],
        }
    ]

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tmp:
        json.dump(batch_ops, tmp, ensure_ascii=False)
        tmp_path = tmp.name

    try:
        subprocess.run(
            ["gsheets", "mutate", "batch", args.sheet_id, "-f", tmp_path],
            check=True,
        )
    finally:
        Path(tmp_path).unlink(missing_ok=True)

    print(f"SYNCED ROW TO GOOGLE SHEET ({args.sheet_id} -> {args.tab}): {slug}")


if __name__ == "__main__":
    main()

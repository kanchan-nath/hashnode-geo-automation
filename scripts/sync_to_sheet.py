#!/usr/bin/env python3
"""Humanize, GEO-lint, render 1600x840 cover, save posts/<slug>.md, optionally push to GitHub, and append row to Google Sheets."""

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
POSTS_DIR = ROOT / "posts"
HUMANIZER_DIR = ROOT / "skills" / "humanizer-anti-slop"

DEFAULT_SHEET_ID = "1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g"
DEFAULT_GH_USER = os.getenv("GITHUB_USER", "kanchan-nath")
DEFAULT_GH_REPO = os.getenv("GITHUB_REPO", "hashnode-geo-automation")
DEFAULT_GH_BRANCH = os.getenv("GITHUB_BRANCH", "main")


def push_post_to_github(md_path: Path, branch: str) -> bool:
    rel = md_path.relative_to(ROOT)
    subprocess.run(["git", "-C", str(ROOT), "add", str(rel)], check=True)
    status = subprocess.run(
        ["git", "-C", str(ROOT), "status", "--porcelain", str(rel)],
        capture_output=True,
        text=True,
        check=True,
    )
    if status.stdout.strip():
        subprocess.run(
            ["git", "-C", str(ROOT), "commit", "-m", f"feat(post): add {md_path.name}"],
            check=True,
        )
    remotes = subprocess.run(
        ["git", "-C", str(ROOT), "remote"],
        capture_output=True,
        text=True,
        check=True,
    )
    if "origin" not in remotes.stdout.split():
        return False
    subprocess.run(["git", "-C", str(ROOT), "push", "origin", branch], check=True)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Humanize, lint, render cover, archive .md, and sync to Google Sheet.")
    parser.add_argument("--json", required=True, help="Path to article JSON payload")
    parser.add_argument("--sheet-id", default=os.getenv("HASHNODE_SHEET_ID", DEFAULT_SHEET_ID), help="Google Spreadsheet ID")
    parser.add_argument("--tab", default="Hashnode GEO Pipeline", help="Sheet tab name")
    parser.add_argument("--push", action="store_true", help="Commit and push cover PNG + post Markdown to GitHub")
    parser.add_argument("--skip-lint", action="store_true", help="Skip GEO/humanizer checks (not recommended)")
    args = parser.parse_args()

    article = json.loads(Path(args.json).read_text(encoding="utf-8"))
    slug = article["Slug"]

    # 1. Save Markdown to posts/<slug>.md
    POSTS_DIR.mkdir(parents=True, exist_ok=True)
    md_path = POSTS_DIR / f"{slug}.md"
    md_path.write_text(str(article["Content_Markdown"]).strip() + "\n", encoding="utf-8")

    if not args.skip_lint:
        # Run humanizer pass & detector
        subprocess.run(
            [sys.executable, str(HUMANIZER_DIR / "humanize.py"), str(md_path), "-o", str(md_path)],
            check=True,
        )
        article["Content_Markdown"] = md_path.read_text(encoding="utf-8").strip()
        Path(args.json).write_text(json.dumps(article, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        detect_res = subprocess.run(
            [sys.executable, str(HUMANIZER_DIR / "detect.py"), str(md_path)],
            capture_output=True,
            text=True,
        )
        print(detect_res.stdout.strip())
        if detect_res.returncode != 0:
            print("WARN: Humanizer detector returned non-PASS verdict; review flagged lines above.", file=sys.stderr)

        # Run GEO + SEO linter
        subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "lint_geo_article.py"), "--json", args.json],
            check=True,
        )

    # 2. Render cover PNG
    cover_spec = article.get("Cover_Spec", {})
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
        cover_spec.get("badges", "Node.js,TypeScript,Gemini"),
        "--theme",
        cover_spec.get("theme", "obsidian"),
    ]
    if args.push:
        cmd.append("--push")

    render_res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    print(render_res.stdout.strip())

    raw_cover_url = f"https://raw.githubusercontent.com/{DEFAULT_GH_USER}/{DEFAULT_GH_REPO}/{DEFAULT_GH_BRANCH}/covers/{slug}.png"
    raw_md_url = f"https://raw.githubusercontent.com/{DEFAULT_GH_USER}/{DEFAULT_GH_REPO}/{DEFAULT_GH_BRANCH}/posts/{slug}.md"

    if args.push:
        push_post_to_github(md_path, DEFAULT_GH_BRANCH)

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
        raw_cover_url,
        raw_md_url,
        str(article["Content_Markdown"]),
        str(article.get("Source_Links", "")),
        str(article.get("Status", "Ready_For_Publish")),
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

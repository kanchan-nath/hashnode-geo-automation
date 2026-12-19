#!/usr/bin/env python3
"""Render a 1600x840 Hashnode cover image locally via Playwright and optionally push to GitHub.

Usage:
  python3 scripts/render_cover.py \
    --slug "n8n-hashnode-geo-automation" \
    --eyebrow "N8N + GEMINI SEO" \
    --headline "Automate Hashnode Blogs For AI Search" \
    --highlight "AI Search" \
    --subtitle "Free GraphQL publishing, PAA keyword mining, and local covers." \
    --badges "n8n,Hashnode GraphQL,Gemini,Node.js" \
    --theme obsidian \
    --push
"""

from __future__ import annotations

import argparse
import functools
import http.server
import os
import re
import socketserver
import subprocess
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = ROOT / "templates"
COVERS_DIR = ROOT / "covers"

DEFAULT_GITHUB_USER = os.getenv("GITHUB_USER", "kanchan-nath")
DEFAULT_GITHUB_REPO = os.getenv("GITHUB_REPO", "hashnode-geo-automation")
DEFAULT_GITHUB_BRANCH = os.getenv("GITHUB_BRANCH", "main")


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:  # noqa: A002
        return


def sanitize_slug(raw: str) -> str:
    slug = re.sub(r"[^a-z0-9-]+", "-", raw.lower()).strip("-")
    if not slug:
        raise ValueError("Slug cannot be empty after sanitization")
    return slug


def start_server(directory: Path) -> tuple[socketserver.TCPServer, int]:
    handler = functools.partial(QuietHandler, directory=str(directory))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


def render_cover(spec: dict, out_png: Path) -> Path:
    out_png.parent.mkdir(parents=True, exist_ok=True)
    httpd, port = start_server(TEMPLATES_DIR)
    url = f"http://127.0.0.1:{port}/hashnode_cover.html"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1600, "height": 840}, device_scale_factor=1)
            page.goto(url, wait_until="load")
            page.evaluate("(spec) => window.renderCover(spec)", spec)
            page.wait_for_timeout(50)
            page.screenshot(path=str(out_png))
            browser.close()
    finally:
        httpd.shutdown()
    return out_png


def push_cover_to_github(png_path: Path, branch: str) -> bool:
    rel = png_path.relative_to(ROOT)
    subprocess.run(["git", "-C", str(ROOT), "add", str(rel)], check=True)
    status = subprocess.run(
        ["git", "-C", str(ROOT), "status", "--porcelain", str(rel)],
        capture_output=True,
        text=True,
        check=True,
    )
    if status.stdout.strip():
        subprocess.run(
            ["git", "-C", str(ROOT), "commit", "-m", f"chore(cover): add {png_path.name}"],
            check=True,
        )
    remotes = subprocess.run(
        ["git", "-C", str(ROOT), "remote"],
        capture_output=True,
        text=True,
        check=True,
    )
    if "origin" not in remotes.stdout.split():
        print("WARN: git remote 'origin' not configured yet; committed locally only.", file=sys.stderr)
        return False
    subprocess.run(["git", "-C", str(ROOT), "push", "origin", branch], check=True)
    return True


def build_github_raw_url(slug: str, user: str, repo: str, branch: str) -> str:
    return f"https://raw.githubusercontent.com/{user}/{repo}/{branch}/covers/{slug}.png"


def main() -> None:
    parser = argparse.ArgumentParser(description="Render 1600x840 Hashnode cover PNG & optional GitHub push.")
    parser.add_argument("--slug", required=True, help="Article slug (used as covers/<slug>.png)")
    parser.add_argument("--eyebrow", default="ENGINEERING GUIDE")
    parser.add_argument("--headline", default="Production Engineering Guide")
    parser.add_argument("--highlight", default="")
    parser.add_argument("--subtitle", default="")
    parser.add_argument("--badges", default="Node.js,n8n,Gemini")
    parser.add_argument("--theme", choices=["obsidian", "emerald", "amber"], default="obsidian")
    parser.add_argument("--push", action="store_true", help="Commit and push covers/<slug>.png to GitHub origin")
    parser.add_argument("--push-only", action="store_true", help="Skip rendering; only push existing covers/<slug>.png")
    parser.add_argument("--github-user", default=DEFAULT_GITHUB_USER)
    parser.add_argument("--github-repo", default=DEFAULT_GITHUB_REPO)
    parser.add_argument("--github-branch", default=DEFAULT_GITHUB_BRANCH)
    args = parser.parse_args()

    slug = sanitize_slug(args.slug)
    out_png = COVERS_DIR / f"{slug}.png"

    if not args.push_only:
        spec = {
            "slug": slug,
            "eyebrow": args.eyebrow,
            "headline": args.headline,
            "highlight": args.highlight,
            "subtitle": args.subtitle,
            "badges": [b.strip() for b in args.badges.split(",") if b.strip()],
            "theme": args.theme,
        }
        render_cover(spec, out_png)
        print(f"RENDERED: {out_png}")
    elif not out_png.exists():
        raise FileNotFoundError(f"Cover file not found for --push-only: {out_png}")

    pushed = False
    if args.push or args.push_only:
        pushed = push_cover_to_github(out_png, args.github_branch)

    raw_url = build_github_raw_url(slug, args.github_user, args.github_repo, args.github_branch)
    print(f"GITHUB_RAW_URL: {raw_url}")
    print(f"PUSHED: {str(pushed).lower()}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Free local Playwright bridge for Hashnode web editor publishing (no Hashnode Pro plan required).

Modes:
  1. Interactive login (run once to save session):
       python3 scripts/hashnode_playwright_bridge.py --login
  2. One-shot publish / dry-run from JSON file:
       python3 scripts/hashnode_playwright_bridge.py --publish-json research/starter_article.json --dry-run
  3. Local HTTP server for Docker n8n (http://host.docker.internal:5688/publish):
       python3 scripts/hashnode_playwright_bridge.py --serve --port 5688
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PROFILE_DIR = ROOT / ".playwright_profile"
COVERS_DIR = ROOT / "covers"
LOGS_DIR = ROOT / "logs"

BRIDGE_LOCK = threading.Lock()


class BridgeError(Exception):
    def __init__(self, code: str, message: str, screenshot: str = "") -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.screenshot = screenshot


def sanitize_slug(raw: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "-", raw.lower()).strip("-")[:75]


def resolve_cover_file(payload: dict[str, Any], slug: str) -> Path | None:
    local_candidate = COVERS_DIR / f"{slug}.png"
    if local_candidate.exists():
        return local_candidate

    cover_path = str(payload.get("Cover_Path", "")).strip()
    if cover_path and Path(cover_path).exists():
        return Path(cover_path)

    cover_url = str(payload.get("Cover_Image_URL", "")).strip()
    if cover_url.startswith("https://") or cover_url.startswith("http://"):
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        tmp_png = Path(tempfile.gettempdir()) / f"hn_cover_{slug}.png"
        try:
            req = urllib.request.Request(cover_url, headers={"User-Agent": "hashnode-geo-bridge/1.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                if resp.status == 200:
                    tmp_png.write_bytes(resp.read())
                    return tmp_png
        except Exception:
            return None
    return None


def check_security_or_login(page: Page) -> None:
    url = page.url.lower()
    if "/login" in url or "/signin" in url or "onboard" in url:
        raise BridgeError(
            "LOGIN_REQUIRED",
            "Hashnode session expired or not logged in. Run: python3 scripts/hashnode_playwright_bridge.py --login",
        )
    content = page.content().lower()
    captcha_markers = ["cf-turnstile", "verify you are human", "hcaptcha", "g-recaptcha"]
    if any(m in content for m in captcha_markers):
        raise BridgeError(
            "CAPTCHA_BLOCKED",
            "Anti-bot or CAPTCHA challenge detected; manual completion required in browser.",
        )


def first_visible(page: Page, selectors: list[str], timeout_ms: int = 5000):
    for sel in selectors:
        loc = page.locator(sel).first
        try:
            if loc.is_visible(timeout=timeout_ms):
                return loc
        except Exception:
            continue
    return None


def run_login() -> None:
    PROFILE_DIR.mkdir(parents=True, exist_ok=True)
    print("Opening Chromium for Hashnode login...")
    print("Sign in to your Hashnode account in the browser window. Once your feed/dashboard loads, press ENTER here.")
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            str(PROFILE_DIR),
            headless=False,
            viewport={"width": 1280, "height": 860},
        )
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://hashnode.com/login", wait_until="domcontentloaded")
        input("Press ENTER after completing login in the browser window... ")
        page.goto("https://hashnode.com/settings", wait_until="domcontentloaded")
        print("Current URL:", page.url)
        ctx.close()
    print(f"Saved Playwright profile at {PROFILE_DIR}")


def publish_article(payload: dict[str, Any], headless: bool = True, dry_run: bool = False) -> dict[str, Any]:
    if not PROFILE_DIR.exists():
        raise BridgeError(
            "LOGIN_REQUIRED",
            "No saved Hashnode session. Run: python3 scripts/hashnode_playwright_bridge.py --login",
        )

    title = str(payload.get("Title", "")).strip()
    subtitle = str(payload.get("Subtitle", "")).strip()
    markdown = str(payload.get("Content_Markdown", "")).strip()
    slug = sanitize_slug(str(payload.get("Slug") or title))
    seo_title = str(payload.get("SEO_Meta_Title", "")).strip()[:65]
    seo_desc = str(payload.get("SEO_Meta_Desc", "")).strip()[:160]
    blog_host = str(payload.get("Hashnode_Host") or os.getenv("HASHNODE_HOST", "kanchannath.hashnode.dev")).strip()

    raw_tags = payload.get("tags") or payload.get("Tags_JSON") or []
    if isinstance(raw_tags, str):
        try:
            raw_tags = json.loads(raw_tags)
        except json.JSONDecodeError:
            raw_tags = [t.strip() for t in raw_tags.split(",") if t.strip()]
    tag_names: list[str] = []
    for t in raw_tags[:5]:
        if isinstance(t, dict) and (t.get("name") or t.get("slug")):
            tag_names.append(str(t.get("name") or t.get("slug")))
        elif isinstance(t, str) and t.strip():
            tag_names.append(t.strip())

    if not title or not markdown:
        raise BridgeError("INVALID_PAYLOAD", "Title and Content_Markdown are required.")

    cover_file = resolve_cover_file(payload, slug)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    shot_path = LOGS_DIR / f"{'dry_run' if dry_run else 'publish'}_{slug}.png"

    with BRIDGE_LOCK:
        with sync_playwright() as p:
            ctx = p.chromium.launch_persistent_context(
                str(PROFILE_DIR),
                headless=headless,
                viewport={"width": 1440, "height": 900},
                permissions=["clipboard-read", "clipboard-write"],
            )
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            try:
                page.goto("https://hn.new", wait_until="domcontentloaded", timeout=30000)
                page.wait_for_timeout(3000)
                check_security_or_login(page)

                # Wait for editor title field
                title_loc = first_visible(
                    page,
                    [
                        'textarea[placeholder*="Title" i]',
                        'input[placeholder*="Title" i]',
                        '[data-testid="article-title-input"]',
                        'textarea[aria-label*="Title" i]',
                    ],
                    timeout_ms=10000,
                )
                if not title_loc:
                    page.screenshot(path=str(shot_path))
                    raise BridgeError("EDITOR_NOT_FOUND", "Could not locate Hashnode draft Title field.", str(shot_path))

                title_loc.click()
                title_loc.fill(title)
                page.wait_for_timeout(300)

                # Optional cover image upload
                if cover_file and cover_file.exists():
                    add_cover_btn = first_visible(
                        page,
                        [
                            'button:has-text("Add Cover")',
                            'button:has-text("Add cover")',
                            '[data-testid="add-cover-button"]',
                        ],
                        timeout_ms=3000,
                    )
                    if add_cover_btn:
                        add_cover_btn.click()
                        page.wait_for_timeout(600)
                        file_input = page.locator('input[type="file"]').first
                        if file_input.count() > 0:
                            file_input.set_input_files(str(cover_file))
                            page.wait_for_timeout(3500)

                # Optional subtitle
                if subtitle:
                    add_sub_btn = first_visible(
                        page,
                        [
                            'button:has-text("Add Subtitle")',
                            'button:has-text("Add subtitle")',
                        ],
                        timeout_ms=2500,
                    )
                    if add_sub_btn:
                        add_sub_btn.click()
                        page.wait_for_timeout(300)

                    sub_loc = first_visible(
                        page,
                        [
                            'textarea[placeholder*="Subtitle" i]',
                            'input[placeholder*="Subtitle" i]',
                            '[data-testid="article-subtitle-input"]',
                        ],
                        timeout_ms=3000,
                    )
                    if sub_loc:
                        sub_loc.click()
                        sub_loc.fill(subtitle)
                        page.wait_for_timeout(300)

                # Markdown body editor (ProseMirror / TipTap)
                body_loc = first_visible(
                    page,
                    [
                        '.ProseMirror[contenteditable="true"]',
                        'div[role="textbox"][contenteditable="true"]',
                        '[data-testid="editor-content"] [contenteditable="true"]',
                    ],
                    timeout_ms=8000,
                )
                if not body_loc:
                    page.screenshot(path=str(shot_path))
                    raise BridgeError("BODY_NOT_FOUND", "Could not locate Hashnode Markdown editor body.", str(shot_path))

                body_loc.click()
                page.evaluate("(md) => navigator.clipboard.writeText(md)", markdown)
                paste_mod = "Meta" if sys.platform == "darwin" else "Control"
                page.keyboard.press(f"{paste_mod}+v")
                page.wait_for_timeout(2000)

                # Open Publish Drawer
                pub_open_btn = first_visible(
                    page,
                    [
                        'button:has-text("Publish")',
                        '[data-testid="open-publish-drawer"]',
                    ],
                    timeout_ms=5000,
                )
                if not pub_open_btn:
                    page.screenshot(path=str(shot_path))
                    raise BridgeError("DRAWER_BTN_NOT_FOUND", "Could not find Publish drawer button.", str(shot_path))

                pub_open_btn.click()
                page.wait_for_timeout(1500)

                # Fill Slug inside drawer if visible
                slug_loc = first_visible(
                    page,
                    [
                        'input[name="slug"]',
                        'input[placeholder*="slug" i]',
                        'input[aria-label*="slug" i]',
                    ],
                    timeout_ms=3000,
                )
                if slug_loc and slug:
                    slug_loc.fill(slug)

                # Fill Tags
                tag_loc = first_visible(
                    page,
                    [
                        'input[placeholder*="tag" i]',
                        'input[aria-label*="tag" i]',
                    ],
                    timeout_ms=3000,
                )
                if tag_loc:
                    for tag in tag_names:
                        tag_loc.click()
                        tag_loc.fill(tag)
                        page.wait_for_timeout(700)
                        page.keyboard.press("Enter")
                        page.wait_for_timeout(300)

                # Expand SEO settings if collapsed
                seo_toggle = first_visible(
                    page,
                    [
                        'button:has-text("SEO")',
                        'summary:has-text("SEO")',
                        '[data-testid="seo-settings-toggle"]',
                    ],
                    timeout_ms=2000,
                )
                if seo_toggle:
                    seo_toggle.click()
                    page.wait_for_timeout(500)

                if seo_title:
                    st_loc = first_visible(
                        page,
                        [
                            'input[name="seoTitle"]',
                            'input[placeholder*="SEO Title" i]',
                            'input[placeholder*="Meta Title" i]',
                        ],
                        timeout_ms=2000,
                    )
                    if st_loc:
                        st_loc.fill(seo_title)

                if seo_desc:
                    sd_loc = first_visible(
                        page,
                        [
                            'textarea[name="seoDescription"]',
                            'textarea[placeholder*="SEO Description" i]',
                            'textarea[placeholder*="Meta Description" i]',
                        ],
                        timeout_ms=2000,
                    )
                    if sd_loc:
                        sd_loc.fill(seo_desc)

                page.screenshot(path=str(shot_path))

                if dry_run:
                    return {
                        "ok": True,
                        "mode": "dry_run",
                        "slug": slug,
                        "url": f"https://{blog_host}/{slug}",
                        "draftUrl": page.url,
                        "screenshot": str(shot_path),
                    }

                # Click final Publish button inside drawer (usually last visible Publish button)
                all_pub = page.locator('button:has-text("Publish")')
                count = all_pub.count()
                if count == 0:
                    raise BridgeError("FINAL_PUBLISH_NOT_FOUND", "Final Publish button not found in drawer.", str(shot_path))

                all_pub.nth(count - 1).click()
                page.wait_for_timeout(5000)
                page.screenshot(path=str(shot_path))

                live_url = page.url
                if "/draft" in live_url or "hashnode.com/draft" in live_url:
                    # Check if a "View post" link appeared
                    view_link = first_visible(
                        page,
                        [
                            f'a[href*="{blog_host}"]',
                            'a:has-text("View post")',
                            'a:has-text("Read post")',
                        ],
                        timeout_ms=4000,
                    )
                    if view_link:
                        href = view_link.get_attribute("href")
                        if href:
                            live_url = href
                    else:
                        live_url = f"https://{blog_host}/{slug}"

                return {
                    "ok": True,
                    "mode": "published",
                    "slug": slug,
                    "url": live_url,
                    "screenshot": str(shot_path),
                }
            except PlaywrightTimeoutError as exc:
                page.screenshot(path=str(shot_path))
                raise BridgeError("TIMEOUT", f"Playwright timeout: {exc}", str(shot_path)) from exc
            finally:
                ctx.close()


class BridgeHTTPHandler(BaseHTTPRequestHandler):
    bridge_secret = os.getenv("HASHNODE_BRIDGE_SECRET", "").strip()
    headless = True

    def _send_json(self, status: int, body: dict[str, Any]) -> None:
        raw = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/health":
            self._send_json(200, {"ok": True, "profileReady": PROFILE_DIR.exists()})
            return
        self._send_json(404, {"ok": False, "error": "Not found"})

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/publish":
            self._send_json(404, {"ok": False, "error": "Not found"})
            return

        if self.bridge_secret:
            sent = self.headers.get("x-bridge-secret", "")
            if sent != self.bridge_secret:
                self._send_json(401, {"ok": False, "errorCode": "UNAUTHORIZED", "error": "Invalid x-bridge-secret"})
                return

        length = int(self.headers.get("Content-Length", "0"))
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
        except json.JSONDecodeError as exc:
            self._send_json(400, {"ok": False, "errorCode": "BAD_JSON", "error": str(exc)})
            return

        dry_run = bool(payload.get("Dry_Run", False))
        try:
            result = publish_article(payload, headless=self.headless, dry_run=dry_run)
            self._send_json(200, result)
        except BridgeError as exc:
            self._send_json(422, {"ok": False, "errorCode": exc.code, "error": exc.message, "screenshot": exc.screenshot})
        except Exception as exc:
            self._send_json(500, {"ok": False, "errorCode": "INTERNAL_ERROR", "error": str(exc)})

    def log_message(self, format: str, *args) -> None:
        sys.stderr.write(f"[hashnode-bridge] {format % args}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Free local Playwright Hashnode publisher & n8n HTTP bridge.")
    parser.add_argument("--login", action="store_true", help="Open visible browser to sign in to Hashnode once")
    parser.add_argument("--publish-json", help="Publish or dry-run a single article JSON file")
    parser.add_argument("--dry-run", action="store_true", help="Fill draft + drawer without clicking final Publish")
    parser.add_argument("--headed", action="store_true", help="Show Chromium window while publishing")
    parser.add_argument("--serve", action="store_true", help="Run HTTP bridge server for n8n")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=5688)
    args = parser.parse_args()

    if args.login:
        run_login()
        return

    if args.publish_json:
        data = json.loads(Path(args.publish_json).read_text(encoding="utf-8"))
        try:
            res = publish_article(data, headless=not args.headed, dry_run=args.dry_run)
            print(json.dumps(res, indent=2))
        except BridgeError as exc:
            print(json.dumps({"ok": False, "errorCode": exc.code, "error": exc.message, "screenshot": exc.screenshot}, indent=2))
            sys.exit(1)
        return

    if args.serve:
        BridgeHTTPHandler.headless = not args.headed
        server = ThreadingHTTPServer((args.host, args.port), BridgeHTTPHandler)
        print(f"Hashnode Playwright Bridge listening on http://{args.host}:{args.port} (Docker: http://host.docker.internal:{args.port}/publish)")
        server.serve_forever()
        return

    parser.print_help()


if __name__ == "__main__":
    main()

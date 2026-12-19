#!/usr/bin/env python3
"""Deterministic GEO + SEO + Anti-Slop linter for Hashnode article JSON payloads."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BANNED_PHRASES = [
    "in today's fast-paced",
    "in today's digital landscape",
    "delve into",
    "dive deep into",
    "let's unpack",
    "game-changer",
    "game changer",
    "tapestry",
    "revolutionize",
    "in conclusion,",
    "to sum up,",
]

REQUIRED_KEYS = ["Title", "Slug", "SEO_Meta_Title", "SEO_Meta_Desc", "Tags_JSON", "Content_Markdown"]


def check_article(data: dict) -> list[str]:
    errors: list[str] = []

    for key in REQUIRED_KEYS:
        if not str(data.get(key, "")).strip():
            errors.append(f"Missing required field: {key}")

    title = str(data.get("Title", ""))
    subtitle = str(data.get("Subtitle", ""))
    slug = str(data.get("Slug", ""))
    meta_title = str(data.get("SEO_Meta_Title", ""))
    meta_desc = str(data.get("SEO_Meta_Desc", ""))
    md = str(data.get("Content_Markdown", ""))

    # Em-dash ban
    for field_name, val in [("Title", title), ("Subtitle", subtitle), ("Content_Markdown", md)]:
        if "\u2014" in val:
            errors.append(f"Em-dash (—) found in {field_name}; replace with comma, colon, or parentheses.")

    # AI slop phrase ban
    lower_md = md.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lower_md:
            errors.append(f"Banned AI cliche phrase found: '{phrase}'")

    # Slug format
    if slug and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        errors.append(f"Invalid Slug '{slug}': must be lowercase kebab-case.")

    # SEO metadata bounds
    if meta_title and len(meta_title) > 65:
        errors.append(f"SEO_Meta_Title too long ({len(meta_title)} chars; keep <= 60-65).")
    if meta_desc and (len(meta_desc) < 110 or len(meta_desc) > 165):
        errors.append(f"SEO_Meta_Desc length {len(meta_desc)} outside ideal 120-160 char window.")

    # Tags_JSON validation
    raw_tags = data.get("Tags_JSON", "[]")
    try:
        tags = json.loads(raw_tags) if isinstance(raw_tags, str) else raw_tags
        if not isinstance(tags, list) or len(tags) == 0:
            errors.append("Tags_JSON must be a non-empty JSON array of {name, slug} objects.")
        else:
            for t in tags:
                if not isinstance(t, dict) or not t.get("slug"):
                    errors.append(f"Invalid Hashnode tag object: {t}")
    except json.JSONDecodeError as exc:
        errors.append(f"Tags_JSON is not valid JSON: {exc}")

    # GEO structural checks
    words = md.split()
    if len(words) < 600:
        errors.append(f"Article too short ({len(words)} words); target >= 800 words for deep GEO authority.")

    first_30 = "\n".join(md.splitlines()[: max(15, len(md.splitlines()) // 3)]).lower()
    if "quick answer" not in first_30 and "tl;dr" not in first_30:
        errors.append("Missing 'Quick Answer' / 'TL;DR' section inside the first 30% of Content_Markdown.")

    question_h2s = re.findall(r"^## .+\?\s*$", md, flags=re.MULTILINE)
    if len(question_h2s) < 2:
        errors.append(f"Found only {len(question_h2s)} question-style H2 headings (need >= 2 PAA question H2s).")

    if "```" not in md:
        errors.append("Missing fenced code block (```); technical Hashnode tutorials need runnable code.")

    if not re.search(r"^\|.+\|\s*$", md, flags=re.MULTILINE):
        errors.append("Missing Markdown comparison table (| col | col |) for AI passage extraction.")

    if "frequently asked questions" not in lower_md and "## faq" not in lower_md:
        errors.append("Missing '## Frequently Asked Questions' section.")

    if "http://" not in md and "https://" not in md:
        errors.append("Missing inline source citations (verified https:// links).")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Lint Hashnode GEO/SEO article JSON payload.")
    parser.add_argument("--json", required=True, help="Path to article JSON file")
    args = parser.parse_args()

    payload = json.loads(Path(args.json).read_text(encoding="utf-8"))
    items = payload if isinstance(payload, list) else [payload]

    total_errors = 0
    for idx, item in enumerate(items, 1):
        errs = check_article(item)
        label = item.get("Slug") or item.get("Title") or f"item-{idx}"
        if errs:
            total_errors += len(errs)
            print(f"FAIL [{label}]:")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"PASS [{label}]: GEO + SEO + anti-slop checks clean.")

    sys.exit(1 if total_errors else 0)


if __name__ == "__main__":
    main()

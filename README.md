# Hashnode GEO + SEO Multi-Agent System

100% free, n8n-free blog automation built around **Gemini Tasks** (deep Google keyword research, Kanchan-voice writing, anti-slop humanization, and Google Sheets sync) + **Chrome Auto-Tasks ("Ask Gemini")** for publishing into your real logged-in Hashnode browser session.

## Why No n8n or GraphQL API?
Hashnode moved its GraphQL API (`gql.hashnode.com`) behind the paid Pro plan in May 2026 and blocks headless Playwright logins via Vercel Security Checkpoint. Using **Gemini Tasks -> Google Sheets + GitHub CDN -> Chrome Auto-Tasks** keeps the entire pipeline 100% free and reliable.

## Folder Map
- `AGENTS.md` — Orchestration rules, grounding, Kanchan voice, and GEO/SEO standards
- `agents/` — 4 specialist agent instructions (`01-market-query-researcher.md`, `02-kanchan-voice-geo-writer.md`, `03-humanizer-seo-critic.md`, `04-cover-and-sheet-publisher.md`)
- `skills/` — 4 modular skills (`geo-blog-researcher`, `geo-blog-writer`, `humanizer-anti-slop` with `humanize.py`/`detect.py`/`slop.json`, `cover-image-designer`)
- `research/` — `GEMINI_TASK_MASTER_PROMPT.md`, `CHROME_AUTO_TASKS_HASHNODE_PROMPT.md`, `existing_posts_index.md`, `starter_article.json`
- `scripts/` — `render_cover.py`, `lint_geo_article.py`, `sync_to_sheet.py`
- `templates/` — `hashnode_cover.html` (`1600x840` studio cover template)
- `covers/` & `posts/` — GitHub-hosted cover PNGs and full untruncated Markdown files
- `SETUP_GUIDE.md` — Step-by-step usage guide for Gemini Tasks and Chrome Auto-Tasks

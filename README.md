# Hashnode GEO + SEO Multi-Agent Automation

Automated market-research, Answer-First GEO/SEO writing, local cover-image rendering, GitHub CDN hosting, Google Sheets pipeline tracking, and free Hashnode GraphQL auto-publishing via n8n.

## Architecture
1. **Gemini Tasks (Market & Query Research + Writing)**:
   - Uses `agents/01-market-query-researcher.md`, `agents/02-geo-seo-architect.md`, and `research/GEMINI_DEEP_RESEARCH_TASK.md` to mine Google SERPs, "People Also Ask" queries, AI Overview patterns, and developer pain points.
2. **Local Cover Studio + GitHub CDN (Hybrid Cover Flow)**:
   - `scripts/render_cover.py` renders crisp `1600x840` editorial covers locally via Playwright + `templates/hashnode_cover.html` and pushes them to `covers/<slug>.png` on GitHub (`raw.githubusercontent.com`).
   - If a cover URL is missing or unreachable during n8n execution, n8n automatically falls back to a free Pollinations AI cover URL (`Option B`).
3. **Google Sheet Pipeline ("Hashnode GEO Pipeline")**:
   - Stores researched keywords, PAA queries, SEO meta tags, cover URLs, full Markdown, and publish status (`Draft` -> `Ready` -> `Published` / `Error`).
   - Connected to n8n via `research/apps_script_bridge.gs` (zero OAuth expiry).
4. **n8n Free Playwright Bridge Publisher (`workflows/hashnode_geo_autopublish.json`)**:
   - Because Hashnode moved its GraphQL API (`gql.hashnode.com`) to paid Pro in May 2026, n8n calls `scripts/hashnode_playwright_bridge.py` (`http://host.docker.internal:5688/publish`) to automate your logged-in Hashnode web editor (`https://hn.new`) for $0.

## Folder Map
- `AGENTS.md` — System rules, grounding, and GEO standards
- `agents/` — 3 specialist agent specs (`01-market-query-researcher.md`, `02-geo-seo-architect.md`, `03-cover-art-director.md`)
- `skills/` — 3 modular skills (`geo-blog-researcher`, `geo-blog-writer`, `cover-image-designer`)
- `research/` — Gemini Deep Research task prompt, existing posts index, and Apps Script bridge
- `scripts/` — `render_cover.py`, `lint_geo_article.py`, `sync_to_sheet.py`
- `templates/` — `hashnode_cover.html` (`1600x840` studio cover template)
- `covers/` — Rendered cover PNGs hosted via GitHub raw URLs
- `workflows/` — `hashnode_geo_autopublish.json` (ready to import into n8n)
- `HASHNODE_N8N_SETUP_GUIDE.md` — Exact click-by-click Hashnode PAT, Publication ID, GitHub, Apps Script, and n8n setup

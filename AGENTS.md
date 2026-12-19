# Hashnode GEO + SEO Automation — Multi-Agent Rules

Repository: `/Users/kanchannath/Coding/hashnode-geo-automation`  
Target Blog: `https://kanchannath.hashnode.dev/`  
GitHub Covers CDN: `https://raw.githubusercontent.com/kanchan-nath/hashnode-geo-automation/main/covers/<slug>.png`

## 1. Grounding & Zero-Hallucination Policy (Mandatory)
- **NEVER fabricate personal metrics, production numbers, client stories, or benchmarks.**
- **Profile Source of Truth:** Before referencing Kanchan's projects (`StudeQ`, `Nexus`, `ScanBeforeEat`, `Dorami`, `SpeakUp AI`, `Youtube-Like-Platform-Backend`, etc.), verify exact facts in `/Users/kanchannath/Coding/Now_Myself/context/full_profile.md`.
- **External Stats & Citations:** Every benchmark, study percentage, or API capability cited for GEO must come from a real, verified primary URL (official docs, GitHub repo, arXiv/PubMed, or reputable engineering blog). Never invent URLs or numbers.
- **Deduplication Against Existing 36+ Posts:** Always check `research/existing_posts_index.md` and the Google Sheet (`Topic` / `Slug` columns) before researching or writing.

## 2. GEO + Google SEO Dual-Optimization Standard
Humans skim; AI answer engines (Google AI Overviews, ChatGPT Search, Perplexity, Gemini) retrieve passages. Every article MUST follow:
1. **First-30% Direct Answer:** Answer the primary search query cleanly in 2-3 sentences immediately after the H1/intro.
2. **PAA Question H2/H3 Tree:** Use real "People Also Ask" and conversational AI prompts as H2/H3 headings.
3. **Query Fan-Out Coverage:** Cover core concept + architecture + edge cases + performance/cost trade-offs + troubleshooting.
4. **Citation Triggers:** Include at least 1 Markdown comparison table, runnable code blocks (ESM Node.js/TypeScript/Python/n8n JSON), concrete numbers/limits, and a 3-5 question FAQ block.
5. **Anti-Slop Voice:** Zero em-dashes (`—`), zero AI cliché openers ("In today's fast-paced world", "Dive deep into", "Let's unpack"), crisp active sentences, and `kanchan-backend-style` code conventions when writing Node.js/Express code.

## 3. Multi-Agent Pipeline Order
1. `agents/01-market-query-researcher.md` -> Deep Google + AI Search query discovery -> outputs structured topic brief + PAA queries + verified sources.
2. `agents/02-geo-seo-architect.md` -> Writes Answer-First GEO + Deep Tutorial Markdown + SEO meta fields -> runs `scripts/lint_geo_article.py`.
3. `agents/03-cover-art-director.md` -> Generates crisp `1600x840` cover PNG via `scripts/render_cover.py` -> commits/pushes to `covers/<slug>.png` -> syncs row to Google Sheet with `Status = Ready`.
4. **n8n (`workflows/hashnode_geo_autopublish.json`)** -> Polls Google Sheet for `Status = Ready` -> verifies GitHub raw cover URL (falls back to Option B Pollinations AI URL if missing/404) -> calls free local Playwright bridge (`http://host.docker.internal:5688/publish`) to publish into Hashnode web editor -> marks Sheet `Published` + saves `Hashnode_Post_URL`.

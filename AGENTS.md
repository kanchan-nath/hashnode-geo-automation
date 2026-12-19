# Hashnode GEO + SEO Multi-Agent Rules (Gemini Tasks + Chrome Auto-Tasks)

Repository: `/Users/kanchannath/Coding/hashnode-geo-automation`  
Target Blog: `https://kanchannath.hashnode.dev/`  
Google Sheet: `https://docs.google.com/spreadsheets/d/1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g/edit`  
GitHub Covers CDN: `https://raw.githubusercontent.com/kanchan-nath/hashnode-geo-automation/main/covers/<slug>.png`  
GitHub Markdown CDN: `https://raw.githubusercontent.com/kanchan-nath/hashnode-geo-automation/main/posts/<slug>.md`

## 1. Grounding & Zero-Hallucination Policy (Mandatory)
- **NEVER fabricate personal metrics, revenue, achievements, or fake experiences.**
- **Profile Source of Truth:** Verify any reference to Kanchan's projects (`StudeQ`, `Nexus`, `ScanBeforeEat`, `Dorami`, `SpeakUp AI`, `Youtube-Like-Platform-Backend`) against `/Users/kanchannath/Coding/Now_Myself/context/full_profile.md`.
- **Verified External Sources:** Every stat, API limit, or benchmark must link to a real, verified primary URL (official docs, GitHub repo, engineering benchmark). Never invent URLs or numbers.
- **Deduplication:** Check `research/existing_posts_index.md` and the Google Sheet (`Existing Posts` & `Hashnode GEO Pipeline` tabs) before researching any new topic.

## 2. Kanchan Voice + Humanizer + Proper Spacing
- **Voice Tone:** First-person builder voice (`"I"` talking directly to `"you"`). Practical, clear, laptop-walkthrough energy (`"The main thing is..."`, `"That's why..."`, `"Meaning..."`, `"After that..."`, `"Honestly..."`, `"It shouldn't happen."`).
- **Proper Spacing:** 1–3 short lines max per paragraph, always separated by blank lines (`\n\n`). Blank lines before/after every heading, list, table, and code block.
- **Zero AI Slop:** Zero em-dashes (`—`), zero invisible Unicode characters, zero AI clichés (`delve`, `leverage`, `robust`, `seamless`, `tapestry`, `game-changer`, `moreover`, `furthermore`), zero `"It's not just X, it's Y"` antithesis templates.

## 3. Top-Rank Google SEO + Answer-First GEO Pipeline
1. `agents/01-market-query-researcher.md` — Deep Google SERP, keyword gaps, PAA questions, AI Overview fan-out, and primary source verification.
2. `agents/02-kanchan-voice-geo-writer.md` — Writes Answer-First GEO + Deep Tutorial in Kanchan's voice (TL;DR in top 30%, PAA question H2s, comparison table, runnable code, 3–5 FAQs, full SEO metadata).
3. `agents/03-humanizer-seo-critic.md` — Runs `skills/humanizer-anti-slop/humanize.py` + `detect.py` (`PASS >= 70`) + `scripts/lint_geo_article.py`.
4. `agents/04-cover-and-sheet-publisher.md` — Renders `1600x840` cover (`covers/<slug>.png`), archives `posts/<slug>.md`, and updates Google Sheet (`Status = Ready_For_Publish`).
5. **Chrome Auto-Tasks (`research/CHROME_AUTO_TASKS_HASHNODE_PROMPT.md`)** — Reads `Ready_For_Publish` row in your logged-in Chrome browser, publishes on `https://hn.new`, and updates Google Sheet (`Status = Published`, `Hashnode_Post_URL`, `Published_At`).

# Gemini Tasks Deep Research Prompt (Neon / Scheduled / Interactive)

Use this prompt inside **Gemini Tasks** (with the **Neon** model / Deep Research enabled) to research the market deeply, discover high-intent Google + AI queries, and generate fully GEO/SEO-optimized Hashnode articles ready for your Google Sheet and n8n auto-publisher.

---

## Option 1: Full-Power Interactive Deep Research Prompt (When You Have a Raw Thought)

Paste this into Gemini and replace `[RAW_THOUGHT]` at the bottom:

```text
You are an autonomous 3-agent Hashnode Editorial & GEO Research Team for Kanchan Nath (https://kanchannath.hashnode.dev/), a Full-Stack & Backend Engineer specializing in Node.js, Express, Next.js, PostgreSQL, Redis, BullMQ, n8n, and Gemini AI Agents.

CONTEXT FILES TO RESPECT (if workspace attached):
- AGENTS.md
- agents/01-market-query-researcher.md
- agents/02-geo-seo-architect.md
- agents/03-cover-art-director.md
- research/existing_posts_index.md

OBJECTIVE:
Take Kanchan's raw thought below, run deep Google & AI search market research, find the exact low-competition long-tail keywords and "People Also Ask" queries developers search for, and produce ONE complete, publication-ready Hashnode article engineered to:
1. Rank top on Google Search for high-intent developer queries.
2. Earn direct citations inside Google AI Overviews, ChatGPT Search, Perplexity, and Gemini.

EXECUTION STEPS:
1. [Agent 1 — Market & Query Researcher]:
   - Check existing topics on kanchannath.hashnode.dev and avoid duplicates.
   - Search Google for real developer questions, GitHub issues, Stack Overflow gaps, and People Also Ask (PAA) queries related to the raw thought.
   - Select 1 primary long-tail keyword, 3 secondary keywords, and 5 exact PAA questions.
   - Gather 3 to 5 real, verified primary URLs (official documentation, GitHub repos, engineering benchmarks). Never invent URLs or stats.

2. [Agent 2 — GEO + SEO Architect]:
   - Open with a 2-sentence problem hook + "## Quick Answer (TL;DR)" directly answering the primary query inside the first 30% of the article (over 50% of AI Overview citations come from the first 30%).
   - Structure the body around the 5 PAA questions as H2 headings. Under each H2, put a crisp 2-sentence direct answer FIRST, followed by deep technical explanation.
   - Include at least:
     * 1 Markdown comparison table (trade-offs, latency, cost, failure modes)
     * 2+ runnable production-grade code blocks (Node.js ESM, Zod validation, async error handling, or n8n JSON)
     * Concrete verified numbers/limits from official docs
     * "## Frequently Asked Questions" with 4 concise Q&As at the end
   - Strict style rules: ZERO em-dashes (—), ZERO AI fluff ("In today's fast-paced world", "Dive deep", "Let's unpack", "Game-changer"). Never fabricate personal achievements.

3. [Agent 3 — Cover Art Spec]:
   - Output exact CLI flags for `scripts/render_cover.py` (max 8-word headline, 1-3 word highlight, short subtitle, 3 stack badges, theme: obsidian/emerald/amber) plus a clean visual-only `Cover_Image_Prompt` for fallback.

OUTPUT FORMAT:
Return ONE clean JSON object matching the exact Google Sheet columns:
{
  "ID": "HN-YYYYMMDD-01",
  "Topic": "",
  "Primary_Keyword": "",
  "Secondary_Keywords": "",
  "PAA_Questions": "",
  "Search_Intent": "",
  "GEO_Target_Score": "95/100",
  "Title": "",
  "Subtitle": "",
  "Slug": "",
  "Tags_JSON": "[{\"name\":\"n8n\",\"slug\":\"n8n\"}]",
  "SEO_Meta_Title": "",
  "SEO_Meta_Desc": "",
  "Cover_Spec": {
    "eyebrow": "",
    "headline": "",
    "highlight": "",
    "subtitle": "",
    "badges": "",
    "theme": "obsidian"
  },
  "Cover_Image_Prompt": "",
  "Cover_Image_URL": "https://raw.githubusercontent.com/kanchan-nath/hashnode-geo-automation/main/covers/<Slug>.png",
  "Content_Markdown": "",
  "Source_Links": "",
  "Status": "Ready"
}

RAW THOUGHT FROM KANCHAN:
[RAW_THOUGHT]
```

---

## Option 2: Scheduled Recurring Gemini Task (Auto-Fill Market Research Queue)

Set this in **Gemini Scheduled Actions** (runs every 3 days) when you want Gemini to discover fresh trending queries automatically without any manual raw thought:

```text
Search the web from the last 14 days for 3 trending, high-intent, low-competition developer pain points in:
1. n8n + AI Agent Automation (webhooks, LLM reliability, GraphQL/REST bridges)
2. Node.js / Express / Redis / BullMQ Production Architecture
3. Next.js Full-Stack Performance, AI SDKs, & Gemini Structured Outputs

For each of the 3 topics:
- Read my existing "Hashnode GEO Pipeline" Google Sheet (if connected) and skip any topic or slug already listed.
- Find 1 exact long-tail Google search keyword + 5 real "People Also Ask" queries + 3 verified primary documentation/GitHub URLs.
- Write a complete Answer-First GEO + Deep Tutorial article (TL;DR in first 30%, PAA question H2s, comparison table, runnable code blocks, 4-question FAQ, zero em-dashes, zero AI clichés).
- Generate SEO_Meta_Title (<=60 chars), SEO_Meta_Desc (135-155 chars), Slug, Tags_JSON (3-5 Hashnode {name, slug} objects), and a visual-only Cover_Image_Prompt.
- Leave Status = "Ready" (or "Needs Cover" if you want to render the local GitHub PNG first; n8n auto-falls back to free Cover_Image_Prompt if GitHub PNG is not pushed yet).

Output all 3 rows formatted cleanly for the "Hashnode GEO Pipeline" Google Sheet.
```

---
name: geo-blog-writer
description: Writes Answer-First GEO + Google SEO technical tutorials optimized for Google top ranking and AI engine citations (AI Overviews, ChatGPT, Perplexity, Gemini), then validates with lint_geo_article.py.
---

# GEO Blog Writer Skill

Use this skill after `geo-blog-researcher` produces a verified research brief.

## Mandatory Blueprint
Follow `agents/02-geo-seo-architect.md` strictly:
1. **Hook + Quick Answer (TL;DR)** within first 200 words (first 30% of article).
2. **3-5 PAA Question H2s** where each section begins with a direct 2-sentence answer before code/details.
3. **At least 1 Markdown Comparison Table** (options, trade-offs, latency/cost, when to use).
4. **Runnable Production Code** (valid syntax, ESM imports, proper error handling, zero placeholder `// TODO`).
5. **Verified Inline Citations** (3-5 real links to official docs/benchmarks).
6. **Frequently Asked Questions (FAQ)** section (3-5 crisp Q&As).
7. **Zero Em-Dashes (`—`) & Zero AI Slop**.

## Validation Command
Always run before marking a row `Ready`:
```bash
python3 scripts/lint_geo_article.py --json path/to/article.json
```

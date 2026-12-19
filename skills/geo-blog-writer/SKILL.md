---
name: geo-blog-writer
description: Writes Answer-First GEO + Google SEO technical blog posts in Kanchan Nath's authentic builder voice with crisp paragraph spacing, PAA question H2s, comparison tables, production code, and FAQ blocks.
---

# GEO Blog Writer Skill (Kanchan Voice + Google Top-Rank SEO)

Use this skill after `geo-blog-researcher` produces a verified research brief.

## 1. Kanchan Nath Voice Tone Rules
Follow `agents/02-kanchan-voice-geo-writer.md`:
- **First-person builder voice (`"I"` -> `"you"`)**: Sound like Kanchan explaining a real engineering problem from his laptop, never like a corporate press release.
- **Natural Connectors**: Use `"The main thing is..."`, `"That's why..."`, `"Meaning..."`, `"After that..."`, `"First of all..."`, `"For example..."`, `"Honestly..."`, `"It shouldn't happen."` where natural.
- **Proper Spacing**: Every paragraph is **1–3 short lines max**, followed by a blank line. Keep generous blank-line spacing before/after headings, lists, tables, and code blocks.
- **Zero Fabricated Facts**: Check `/Users/kanchannath/Coding/Now_Myself/context/full_profile.md` before referencing any personal project or metric.

## 2. Google SEO + Answer-First GEO Structure
1. **2-sentence Problem Hook + `## Quick Answer (TL;DR)`** inside the first 30% of the article.
2. **4–6 PAA Question H2s (`## Question?`)**, each starting with a direct 2-sentence answer before code/details.
3. **1+ Markdown Comparison Table** (options, latency, cost, trade-offs).
4. **2+ Runnable Code Blocks** (clean ESM Node.js/TypeScript/Python/SQL with real error handling).
5. **3–5 Verified Inline Source Citations** (`https://...` official docs/benchmarks).
6. **`## Frequently Asked Questions`** with 3–5 concise Q&As.
7. **Complete SEO Metadata**: `Title`, `Subtitle`, `Slug`, `SEO_Meta_Title` (`<=60` chars), `SEO_Meta_Desc` (`135–155` chars), `Tags_JSON` (3–5 `{name, slug}` objects).

## 3. Mandatory Validation
Always run `humanizer-anti-slop` + `scripts/lint_geo_article.py` before marking `Ready_For_Publish`.

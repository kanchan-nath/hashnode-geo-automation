---
name: geo-blog-researcher
description: Deep Google SERP, People Also Ask (PAA), and AI Overview / Perplexity query researcher for Kanchan Nath's Hashnode blog (kanchannath.hashnode.dev).
---

# GEO Blog Researcher Skill

Use this skill when researching high-view, low-competition blog topics for `https://kanchannath.hashnode.dev/`.

## Core Focus Pillars
1. **AI Agents & Workflow Automation**: n8n patterns, Gemini API structured outputs, Model Context Protocol (MCP), BullMQ + Redis agent queues, webhook resilience.
2. **Backend & System Design**: Node.js/Express ESM patterns, Zod validation, PostgreSQL/Prisma + MongoDB dual-DB patterns, rate limiting, reverse proxies, caching.
3. **Full-Stack Next.js & Production Engineering**: App Router server performance, streaming SSR, Core Web Vitals, CI/CD, Docker memory tuning.
4. **Build-in-Public Lessons**: Real verified engineering lessons from `Now_Myself/context/full_profile.md` (`StudeQ`, `Nexus`, `ScanBeforeEat`, etc.).

## Workflow
1. Check `research/existing_posts_index.md` and read existing Google Sheet rows to skip already-covered topics.
2. Run deep web research for real developer questions asked in the last 30-90 days across Google Search, Google PAA ("People Also Ask"), GitHub Issues, Stack Overflow, and Reddit (`r/node`, `r/nextjs`, `r/n8n`, `r/LocalLLaMA`).
3. Select topics where top SERP results are thin, outdated, or lack concrete benchmarks/code.
4. Output structured research briefs following `agents/01-market-query-researcher.md`.
5. Never invent stats, benchmark numbers, or URLs. Every citation must be verified.

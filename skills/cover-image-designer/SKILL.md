---
name: cover-image-designer
description: Renders 1600x840 Hashnode cover images locally via Playwright + templates/hashnode_cover.html, pushes to GitHub covers/<slug>.png for permanent raw CDN URLs, and prepares Option B fallback prompts.
---

# Cover Image Designer Skill

Use this skill for every Hashnode article so cover images never have garbled AI text and always resolve via fast GitHub CDN (with Option B Pollinations fallback in n8n).

## Primary Local Render + GitHub CDN Flow
1. Build concise cover copy (max 8-word headline, 1-3 word highlight, 1-line subtitle, 2-4 stack badges).
2. Run:
   ```bash
   python3 scripts/render_cover.py \
     --slug "<slug>" \
     --eyebrow "<eyebrow>" \
     --headline "<headline>" \
     --highlight "<highlight>" \
     --subtitle "<subtitle>" \
     --badges "<badge1,badge2,badge3>" \
     --theme "obsidian" \
     --push
   ```
3. Verify `covers/<slug>.png` exists locally (`1600x840`) and `--push` outputs:
   `https://raw.githubusercontent.com/kanchan-nath/hashnode-geo-automation/main/covers/<slug>.png`
4. Optional Remotion bridge: if you want a custom Remotion frame from `~/Coding/flow-broll-studio`, render via `npx remotion still` into `covers/<slug>.png` and push with `scripts/render_cover.py --push-only --slug "<slug>"`.
5. Always set `Cover_Image_Prompt` (clean visual-only description without text) in the Google Sheet so n8n's Option B fallback works automatically if the GitHub image isn't pushed yet.

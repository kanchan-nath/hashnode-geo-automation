# Setup & Daily Workflow Guide (Gemini Tasks + Chrome Auto-Tasks)

## Links
- **GitHub Repo**: https://github.com/kanchan-nath/hashnode-geo-automation
- **Google Sheet (`Hashnode GEO Pipeline`)**: https://docs.google.com/spreadsheets/d/1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g/edit
- **Hashnode Blog**: https://kanchannath.hashnode.dev/

---

## Step 1: Run Gemini Task (Research + Humanized Writing + Sheet Update)
1. Open [GEMINI_TASK_MASTER_PROMPT.md](file:///Users/kanchannath/Coding/hashnode-geo-automation/research/GEMINI_TASK_MASTER_PROMPT.md).
2. Use **Mode 1** when you have a raw thought, or schedule **Mode 2** in Gemini Tasks to auto-research trending Google & AI Search queries.
3. Gemini checks `Existing Posts`, finds high-intent long-tail keywords + People Also Ask queries + verified sources, writes the full article in Kanchan's voice with clean spacing and zero AI slop, and appends a row to **`Hashnode GEO Pipeline`** with `Status = Ready_For_Publish`.

## Step 2 (Optional Local Polish): Render Cover + Archive `.md` + Humanize Check
If you save Gemini's JSON output locally (e.g. `research/next_post.json`), one command validates human score (`detect.py`), checks GEO/SEO structure (`lint_geo_article.py`), renders the `1600x840` cover PNG, saves `posts/<slug>.md`, pushes both to GitHub, and updates the Google Sheet cleanly:
```bash
cd /Users/kanchannath/Coding/hashnode-geo-automation
python3 scripts/sync_to_sheet.py --json research/next_post.json \
  --sheet-id 1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g \
  --push
```

## Step 3: Publish via Chrome Auto-Tasks ("Ask Gemini")
1. Open your normal Google Chrome (where you are already logged in to Hashnode) and open:
   - Tab 1: `https://hn.new`
   - Tab 2: `https://docs.google.com/spreadsheets/d/1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g/edit`
2. Click **Ask Gemini** in Chrome and paste the prompt from [CHROME_AUTO_TASKS_HASHNODE_PROMPT.md](file:///Users/kanchannath/Coding/hashnode-geo-automation/research/CHROME_AUTO_TASKS_HASHNODE_PROMPT.md).
3. Chrome Auto-Tasks reads the `Ready_For_Publish` row (and `Markdown_Raw_URL`), fills Hashnode's editor and SEO settings, publishes (confirming with you if prompted), and marks `Status = Published` + `Hashnode_Post_URL` + `Published_At` in your Google Sheet.

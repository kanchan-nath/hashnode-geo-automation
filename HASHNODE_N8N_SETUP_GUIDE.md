# Hashnode + n8n + Free Playwright Bridge Setup Guide

> **Why Playwright Bridge?** On May 13, 2026, Hashnode moved its GraphQL API (`gql.hashnode.com`) and CLI/MCP tools behind the paid Hashnode Pro plan. This bridge uses your normal logged-in Hashnode web session locally via Playwright so n8n publishes to `https://hn.new` completely for **$0**.

## Step 1: Sign In Once to Save Hashnode Browser Session
Run this once in Terminal on your Mac:
```bash
cd /Users/kanchannath/Coding/hashnode-geo-automation
python3 scripts/hashnode_playwright_bridge.py --login
```
1. Sign in to your Hashnode account in the Chromium window that opens.
2. Once your Hashnode feed/dashboard loads, return to Terminal and press **Enter**.
3. Your session is saved locally in `.playwright_profile/` (gitignored).

## Step 2: Test the Bridge Safely (`--dry-run`)
Verify editor automation without publishing publicly:
```bash
python3 scripts/hashnode_playwright_bridge.py --publish-json research/starter_article.json --dry-run --headed
```
Inspect the generated screenshot in `logs/dry_run_automate-hashnode-blog-n8n-graphql-geo.png`.

## Step 3: Start the Local Bridge Server for Docker n8n
Keep this running when testing or running scheduled workflows:
```bash
bash /Users/kanchannath/Coding/hashnode-geo-automation/scripts/start_bridge.sh
```
Check health anytime: `curl -s http://localhost:5688/health`

## Step 4: Deploy Apps Script Bridge on Your Google Sheet
1. Open your Google Sheet:  
   `https://docs.google.com/spreadsheets/d/1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g/edit`
2. Click **Extensions -> Apps Script**.
3. Paste the full contents of `research/apps_script_bridge.gs` and save.
4. Click **Deploy -> New deployment -> Web app**:
   - **Execute as**: `Me`
   - **Who has access**: `Anyone`
5. Authorize and copy the `/exec` Web App URL.

## Step 5: Add Environment Variables to Your n8n Docker Container
Add these variables to `/Users/kanchannath/Coding/LinkedIn/studeq_company/.env`:
```env
HASHNODE_BRIDGE_URL=http://host.docker.internal:5688/publish
HASHNODE_BRIDGE_SECRET=
HASHNODE_HOST=kanchannath.hashnode.dev
HASHNODE_DRY_RUN=false
HASHNODE_APPS_SCRIPT_URL=https://script.google.com/macros/s/YOUR_DEPLOYMENT_ID/exec
GITHUB_USER=kanchan-nath
GITHUB_REPO=hashnode-geo-automation
GITHUB_BRANCH=main
```
Restart Docker n8n so `$env.*` picks up the new variables:
```bash
cd /Users/kanchannath/Coding/LinkedIn/studeq_company && docker compose up -d
```

## Step 6: Import Workflow Into n8n (`http://localhost:5678`)
1. Open `http://localhost:5678` -> **Workflows -> Import from File**.
2. Select `/Users/kanchannath/Coding/hashnode-geo-automation/workflows/hashnode_geo_autopublish.json`.
3. Click **Save (`Cmd + S`)**.
4. Set `HASHNODE_DRY_RUN=true` first if you want a dry-run test, flip one row's `Status` in Google Sheets to `Ready`, and click **Execute Workflow** (or `POST http://localhost:5678/webhook/hashnode-geo-run`).
5. When satisfied, set `HASHNODE_DRY_RUN=false` and toggle **Active** ON (`Mon/Wed/Fri 10:00 AM IST`).

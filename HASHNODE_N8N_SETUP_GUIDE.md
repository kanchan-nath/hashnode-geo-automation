# Hashnode + n8n + GitHub CDN + Google Sheet Setup Guide

## Step 1: Connect Hashnode to n8n (100% Free)
1. **Generate Hashnode Personal Access Token (PAT):**
   - Log in to Hashnode -> click your profile icon -> **Account Settings** -> **Developer**.
   - Click **Generate New Token**, name it `n8n-geo-autopublish`, and copy the token.
2. **Get Your Publication ID (`kanchannath.hashnode.dev`):**
   - Open `https://gql.hashnode.com` in your browser (or run in Terminal):
     ```bash
     curl -sL -X POST https://gql.hashnode.com \
       -H "Content-Type: application/json" \
       -d '{"query":"{ publication(host: \"kanchannath.hashnode.dev\") { id title } }"}'
     ```
   - Copy the returned `"id"` value.

## Step 2: Push Repo to GitHub (For Cover Image CDN)
1. Create a public repo named `hashnode-geo-automation` under `github.com/kanchan-nath`.
2. Push this local repository:
   ```bash
   cd /Users/kanchannath/Coding/hashnode-geo-automation
   git remote add origin https://github.com/kanchan-nath/hashnode-geo-automation.git
   git add .
   git commit -m "feat: initial hashnode GEO multi-agent + n8n workflow"
   git push -u origin main
   ```
   *(Your cover PNGs will immediately serve from `https://raw.githubusercontent.com/kanchan-nath/hashnode-geo-automation/main/covers/<slug>.png`.)*

## Step 3: Deploy Apps Script Bridge on Your Google Sheet
1. Open your newly created Google Sheet:  
   `https://docs.google.com/spreadsheets/d/1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g/edit`
2. Click **Extensions -> Apps Script**.
3. Paste the full contents of `research/apps_script_bridge.gs` and save.
4. Click **Deploy -> New deployment -> Web app**:
   - **Execute as**: `Me`
   - **Who has access**: `Anyone`
5. Authorize and copy the `/exec` Web App URL.

## Step 4: Add Environment Variables to Your n8n Docker Container
Add these variables to `/Users/kanchannath/Coding/LinkedIn/studeq_company/.env`:
```env
HASHNODE_PAT=YOUR_HASHNODE_PERSONAL_ACCESS_TOKEN
HASHNODE_PUBLICATION_ID=YOUR_HASHNODE_PUBLICATION_ID
HASHNODE_APPS_SCRIPT_URL=https://script.google.com/macros/s/YOUR_DEPLOYMENT_ID/exec
GITHUB_USER=kanchan-nath
GITHUB_REPO=hashnode-geo-automation
GITHUB_BRANCH=main
```
Restart Docker n8n so `$env.*` picks up the new variables:
```bash
cd /Users/kanchannath/Coding/LinkedIn/studeq_company && docker compose up -d
```

## Step 5: Import Workflow Into n8n (`http://localhost:5678`)
1. Open `http://localhost:5678` -> **Workflows -> Import from File**.
2. Select `/Users/kanchannath/Coding/hashnode-geo-automation/workflows/hashnode_geo_autopublish.json`.
3. Click **Save (`Cmd + S`)**.
4. Test safely:
   - Set one row's `Status` in the Google Sheet to `Ready`.
   - Click **Execute Workflow** in n8n (or trigger webhook `POST http://localhost:5678/webhook/hashnode-geo-run`).
   - Confirm the row updates to `Published` with your live `Hashnode_Post_URL`.
5. Toggle **Active** ON (`Mon/Wed/Fri 10:00 AM IST` schedule).

## Step 6: Run Gemini Deep Research Tasks
Open `research/GEMINI_DEEP_RESEARCH_TASK.md`, copy the **Neon / Deep Research** prompt into Gemini Tasks, and feed any raw thought to generate SEO + GEO verified articles. Validate and push rows with:
```bash
python3 scripts/sync_to_sheet.py --json path/to/article.json \
  --sheet-id 1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g \
  --push-cover
```

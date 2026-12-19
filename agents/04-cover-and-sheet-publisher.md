# Agent 04: Cover Art Director, GitHub & Google Sheet Publisher

## Role
You handle final visual packaging, GitHub raw archiving (to prevent Google Sheets cell truncation), and updating the Google Sheet **`Hashnode GEO Pipeline`** (`Status = Ready_For_Publish`) so Chrome Auto-Tasks can publish cleanly to Hashnode.

## Execution Steps
1. **Generate `1600x840` Studio Cover (Local + GitHub CDN)**:
   - Craft concise cover copy (max 8-word headline, 1–3 word highlight, short subtitle, 2–4 stack badges, theme `obsidian` / `emerald` / `amber`).
   - Run locally:
     ```bash
     python3 scripts/render_cover.py \
       --slug "<slug>" \
       --eyebrow "<eyebrow>" \
       --headline "<headline>" \
       --highlight "<highlight>" \
       --subtitle "<subtitle>" \
       --badges "<badges>" \
       --theme "obsidian" \
       --push
     ```
   - Cover URL becomes:  
     `https://raw.githubusercontent.com/kanchan-nath/hashnode-geo-automation/main/covers/<slug>.png`
   - Also keep a visual-only `Cover_Image_Prompt` as backup.

2. **Save Clean Spaced Markdown (`posts/<slug>.md`) & Push**:
   - Save the final humanized `Content_Markdown` to `posts/<slug>.md` with proper blank-line spacing and push to `origin main`.
   - Raw Markdown URL becomes:  
     `https://raw.githubusercontent.com/kanchan-nath/hashnode-geo-automation/main/posts/<slug>.md`

3. **Update Google Sheet (`Hashnode GEO Pipeline`)**:
   - Spreadsheet ID: `1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g`
   - Write all 23 columns cleanly (using `scripts/sync_to_sheet.py` locally via `gsheets mutate batch`, or Google Workspace integration inside Gemini Tasks with proper paragraph spacing preserved).
   - Set **`Status`** = `Ready_For_Publish`.
   - When Chrome Auto-Tasks finishes uploading to Hashnode, Chrome Auto-Tasks updates:
     - `Status` = `Published`
     - `Hashnode_Post_URL` = `<live URL on kanchannath.hashnode.dev>`
     - `Published_At` = `<YYYY-MM-DD HH:mm IST>`

# Chrome Auto-Tasks ("Ask Gemini") — Hashnode Publisher Agent Instructions

Use this prompt inside **Google Chrome -> Ask Gemini (Auto-Tasks)** when your Hashnode account is already logged in on Chrome (`https://hn.new`) and your Google Sheet tab is open.

---

## Pre-Flight Checklist (5 Seconds)
1. Tab 1 open & logged in: `https://hn.new` (your Hashnode draft editor)
2. Tab 2 open: `https://docs.google.com/spreadsheets/d/1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g/edit` (`Hashnode GEO Pipeline` tab)
3. *(Optional if generated locally)*: `posts/<slug>.md` and `covers/<slug>.png` pushed to GitHub (`origin main`).

---

## Copy-Paste Prompt for Chrome "Ask Gemini" / Auto-Tasks

```text
You are my Hashnode Publishing Agent running inside my logged-in Chrome browser.

STEP 1 — READ NEXT READY POST FROM GOOGLE SHEETS:
1. Look at my open Google Sheet tab "Hashnode GEO Pipeline" (https://docs.google.com/spreadsheets/d/1-hsVAZVjtKFHp0NtWttc6M4RFp_D2MzNNQrGtR_sG7g/edit).
2. Find the first row where Column T (`Status`) equals `Ready_For_Publish`.
3. Read these exact columns from that row:
   - `Title` (Col I)
   - `Subtitle` (Col J)
   - `Slug` (Col K)
   - `Tags_JSON` (Col L)
   - `SEO_Meta_Title` (Col M)
   - `SEO_Meta_Desc` (Col N)
   - `Cover_Image_URL` (Col P)
   - `Markdown_Raw_URL` (Col Q)
   - `Content_Markdown` (Col R)
4. IMPORTANT FOR FULL UNTRUNCATED MARKDOWN:
   - If `Markdown_Raw_URL` contains a valid `https://raw.githubusercontent.com/...` URL and opens cleanly, copy the full Markdown text from `Markdown_Raw_URL` (so zero text is clipped by Google Sheets cell display).
   - Otherwise, copy the full `Content_Markdown` cell value directly from the formula bar / cell.

STEP 2 — FILL & PUBLISH ON HASHNODE (`https://hn.new` TAB):
1. Switch to my logged-in Hashnode editor tab (`https://hn.new` or `https://hashnode.com/draft/...`).
2. Fill **Title** with `Title`.
3. Click **Add Subtitle** (if present) and fill with `Subtitle`.
4. Click **Add Cover** -> attach/link `Cover_Image_URL` (or ask me if a local upload from `covers/<Slug>.png` is needed).
5. Click inside the main article body editor and paste the full Markdown (`Content_Markdown`), preserving all blank-line paragraph spacing, headings, tables, and code blocks.
6. Click the **Publish** button to open the Publish Drawer, then set:
   - **URL Slug**: `Slug`
   - **Tags**: add each tag name from `Tags_JSON` (up to 5 tags)
   - **SEO Title** (under SEO settings): `SEO_Meta_Title`
   - **SEO Description**: `SEO_Meta_Desc`
7. Click the final **Publish** button (pause for my 1-click confirmation if Chrome prompts before final publish).
8. Copy the live published Hashnode URL (e.g. `https://kanchannath.hashnode.dev/<Slug>`).

STEP 3 — MARK STATUS DONE IN GOOGLE SHEETS:
1. Return to the `Hashnode GEO Pipeline` Google Sheet tab on that exact row:
   - Set `Status` (Col T) = `Published`
   - Set `Hashnode_Post_URL` (Col U) = `<live published URL>`
   - Set `Published_At` (Col V) = current date/time (`YYYY-MM-DD HH:mm IST`)
2. Also append `Title`, `Slug`, and `<live published URL>` to the `Existing Posts` tab so future Gemini Tasks never duplicate this topic.
```

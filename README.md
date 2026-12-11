# EDVert website - one folder, 4 files

- `_worker.js`      the whole website + admin dashboard (Cloudflare runs this)
- `wrangler.jsonc`  tells Cloudflare what to run and creates your free D1 database automatically
- `build.py`        text, translations, styling and settings (only needed to rebuild)
- `README.md`       this note

## Put it online
Upload all 4 files to GitHub (replace the old ones). Cloudflare deploys automatically.

## Admin dashboard
Open  yourwebsite/admin  and sign in. Change the password under Settings.
- News & events: add announcements, news and events (4 languages, cover image, YouTube link)
- Page text: edit any heading or paragraph in any language
- Images & videos: replace any website photo or video (MP4/WebM up to 12 MB); photos are resized automatically
- Enquiries: every contact/pop-up form message is stored here and emailed to julian.chua.business@gmail.com

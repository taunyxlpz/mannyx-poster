# mannyxgoat.com — Backup & Rollback

## Backup: production as of 2026-12-04 (before the v19/v20 redesign)
- Folder: `backup/prod-2026-12-04/` in repo `taunyxlpz/mannyx-poster`, branch `tmp-mannyxgoat-deploy`
- Git branch: `backup-prod-2026-12-04` (commit a5c180c9d17c388f90dbd490cf5a39e7473a0c11 = the files that were live)
- Verified on 2026-12-04: SHA-256 of index, sea-ray, privacy, terms and media-kit.pdf equal the files served live by mannyxgoat.com.
- Files (10): index.html, sea-ray.html, privacy.html, terms.html, media-kit.pdf, logo.png, icon.png, og.jpg, sitemap.xml, robots.txt
- Not part of the static site (unchanged by the redesign, nothing to restore): votes API (Pages project `mannyx-votes` + KV `mannyx_votes`), Kit form 10282988, DNS/email routing for mannyxgoat.com.

## Rollback option A — fastest (Cloudflare keeps old versions)
1. Cloudflare dashboard → Workers & Pages → **mannyxgoat-site** → **Deployments**.
2. Find the deployment from **Dec 4, 2026 ~09:57 ET** (the "Redodo AW8" upload, the last one before the redesign).
3. ⋯ menu → **Rollback** → confirm. Takes effect in seconds.

## Rollback option B — re-upload the backup files
1. Open `https://dash.cloudflare.com/867126b630211fb2fea98ddc89195d63/workers/services/update/mannyxgoat-site/production`.
2. Upload all 10 files from `backup/prod-2026-12-04/` (same names, at the root).
3. Confirm "Uploading 10 total file(s)" → **Deploy**.
   Note: this upload replaces the whole asset set, so any new files from the redesign (watch.html, img files, etc.) disappear, which is the intended state.

## After any rollback: verify
- https://mannyxgoat.com/ loads, the poll shows options, the X Crew form is present.
- /sea-ray, /privacy, /terms, /media-kit.pdf return 200.
- Optional: compare SHA-256 of the live index with the backup (48b487444fa26dab…).

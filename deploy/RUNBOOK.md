# Production deploy runbook — mannyxgoat.com (Cloudflare Worker "mannyxgoat-site")

**Why this exists.** On Dec 4, 2026 the dashboard uploader stored files without a type (they were served as `application/octet-stream`).
Cloudflare keeps each stored file by its content, so re-uploading identical bytes reused the bad copy.
The fix is permanent in the process: **every file is uploaded with its type from a manifest, and a validator must PASS after every deploy.**

1. Build: `python3 build_v20.py && python3 assemble.py` (in the site folder).
2. Copy `dist/prod` to `prod-release/` in this repo.
3. `python3 deploy/manifest.py prod-release` — stops if any file has an unknown type or is in a folder.
4. Commit + push; note the commit SHA.
5. In Cloudflare → mannyxgoat-site → Upload static files: run `deploy/upload.js` with the SHA. It must say `READY`. Check Advanced settings (HTML handling `auto-trailing-slash`, Not found `404-page`), then press **Deploy**.
6. Open https://mannyxgoat.com and run `deploy/validate.js` with the SHA.
   - **PASS** → done.
   - **FAIL** → Deployments → previous version → ⋯ → **Rollback** at once, then fix and repeat.
7. Staging is separate (Pages project `mannyx-staging`, zip upload) and must keep `noindex`.

Note: files that were stored with the wrong type on Dec 4 still exist in Cloudflare's store under their old content.
If a future release ever contains byte-identical copies of those exact files, step 6 will catch it (FAIL) — rebuild that file (any real change) and redeploy.

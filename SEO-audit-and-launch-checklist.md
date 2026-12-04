# MannyXGoat.com — SEO audit and launch checklist (December 4, 2026)

Test version: https://mannyx-staging.pages.dev (blocked from search engines)
Production build ready (not published): branch `tmp-mannyxgoat-deploy`, file `prod-candidate.zip`
Production backup: branch `backup-prod-2026-12-04` + `backup/ROLLBACK.md`

## 1. SEO audit — results with evidence

| Check | Result | Evidence |
|---|---|---|
| Sitemap XML | ✅ 11 public URLs, all return 200 on staging | `/sitemap.xml`; route test: every URL → 200 |
| Robots.txt (production) | ✅ `Allow: /` + `Sitemap: https://mannyxgoat.com/sitemap.xml` | `dist/prod/robots.txt` |
| Robots.txt (staging) | ✅ `Disallow: /` | live fetch of staging `/robots.txt` |
| Staging noindex | ✅ `<meta name="robots" content="noindex, nofollow">` + `X-Robots-Tag: noindex, nofollow` header | live fetch on staging; PageSpeed flags only this item |
| Production indexable | ✅ 0 noindex tags, no X-Robots-Tag in the production build | file scan of the 11 pages |
| Canonical URLs | ✅ 1 per page, each equals its own clean URL on mannyxgoat.com; og:url matches | file scan |
| Titles | ✅ 11 different titles | file scan (0 duplicates) |
| Descriptions | ✅ 11 different descriptions, 82–154 characters | file scan (0 duplicates) |
| One H1 per page | ✅ | file scan |
| Hreflang | ✅ Not used, on purpose: English and Spanish share one URL, switched on the page. Hreflang is only for separate URLs per language. `lang="en"` is set. | file scan |
| JSON-LD | ✅ Valid JSON on every page: Person (all), WebSite (home), BreadcrumbList (subpages, 3 levels on project pages) | parsed with Python `json` |
| VideoObject | ✅ Added on /episodes for episodes 001–003 (title, description, publish date, length, thumbnail, YouTube link) — data read from YouTube today | `"VideoObject"` ×3 on live staging |
| Independent routes | ✅ /watch, /projects, /shop, /crew, /sea-ray, /auction-car, /brands, /episodes, /privacy, /terms → 200; `/watch/` and `/watch.html` redirect to `/watch`; unknown page → 404 with branded page | live test on staging |
| Old links | ✅ Old `/#shop`, `/#vote`, `/#start` etc. jump to the new pages | home page redirect script |
| Internal links | ✅ 720 internal links and anchors checked, 0 broken | script over all pages |
| Lighthouse SEO (production build) | ✅ **100/100 on all 11 pages, mobile and desktop** (22 runs, Lighthouse 13.7) | local Lighthouse run on `dist/prod` |
| Lighthouse Accessibility (production build) | ✅ 100 on all 22 runs | same run |
| YouTube → website | ✅ Channel link "Manny X Website → mannyxgoat.com" | channel About page |
| Website → YouTube | ✅ Links to @MannyXGoat, episode links, playlist, Person `sameAs` | file scan |
| Google Search Console | ⚠️ Domain property **added but not verified**: needs one DNS TXT record (see 3) | Search Console, account taunyxlpz@gmail.com |
| Google Analytics 4 | ❌ Not installed. Needs a GA4 property and its Measurement ID from you, plus a line in the privacy policy | file scan: no gtag |

## 2. PageSpeed (staging, Google PageSpeed Insights)

Performance / Accessibility / Best practices. SEO is shown as 66–69 on staging **only** because staging is blocked from search engines on purpose.

| Page | Mobile | Desktop |
|---|---|---|
| Home | 100 / 100 / 100 | 97 / 100 / 100 |
| Watch | 100 / 100 / 100 | 100 / 100 / 100 |
| Projects | 94–95 / 100 / 100* | 100 / 100 / 100 |
| Shop | 99 / 100 / 100 | — |
| X Crew | 95 / 100 / 100* | 100 / 100 / 100 |
| Sea Ray | 97 / 100 / 100 | 97 / 100 / 100 |
| Auction car | 100 / 100 / 100 | 100 / 100 / 100 |

*Measured before the last speed fix (self-hosted fonts), which took the Auction car page from 94 to 100 and the Sea Ray page from 92 to 97.

## 3. Pending before or right after publishing

1. **Search Console TXT record** — add in Cloudflare DNS (mannyxgoat.com): type `TXT`, name `@`, content `google-site-verification=euWirDJlj2sY9RhE58xqyW2HV19knFuoZIwZijnEJ0E`. Then press **Verify** in Search Console.
2. **GA4** — create the property (or tell me to), give the Measurement ID (G-XXXXXXX); then the tag and a privacy-policy line get added.
3. **Production deploy method** — the new version has a `/fonts/` folder, so the upload must keep folders (not the old flat-file upload).
4. **Optional:** in the Worker settings, set "Not found" handling to the 404 page so missing pages show the branded 404 (today production returns an empty 404).
5. **Optional:** add `mannyxgoat.com/episodes` to the descriptions of episodes 001–003 on YouTube (today they link to DJI, not the site).

## 4. Post-launch checklist

### Within 1 hour
- [ ] Open the 11 pages on mannyxgoat.com (phone and computer): menu, footer, language selector.
- [ ] `https://mannyxgoat.com/robots.txt` shows `Allow: /` and the sitemap line.
- [ ] `https://mannyxgoat.com/sitemap.xml` opens and lists 11 URLs.
- [ ] View page source on 3 pages: no `noindex`.
- [ ] Old links: `mannyxgoat.com/#shop` → /shop, `/#vote` → /crew.
- [ ] X Crew form: subscribe with a test email, confirm, land on the site; delete the test subscriber in Kit.
- [ ] Poll: vote once from the phone, see the results bar; check the count in the votes API.
- [ ] Affiliate links: one Amazon, one Awin (Redodo), one DJI, Expedia shop open correctly.
- [ ] Shark is hidden (not visible on home).

### Day 1
- [ ] Search Console: verify the domain (TXT record), submit `https://mannyxgoat.com/sitemap.xml`.
- [ ] URL Inspection → "Request indexing" for /, /watch, /projects, /shop, /crew, /episodes.
- [ ] Rich Results Test on /episodes (VideoObject) and / (Person, WebSite).
- [ ] PageSpeed Insights on the home page and /sea-ray (mobile and desktop) — expect SEO 100.
- [ ] GA4 Realtime shows your own visit (once GA4 is installed).

### Week 1
- [ ] Search Console → Pages: the 11 URLs move to "Indexed"; no "Duplicate" or "Excluded by noindex".
- [ ] Search Console → Sitemaps: status "Success".
- [ ] Search Console → Videos: report on the 3 episodes (Google may say the video is not the main content because the page shows thumbnails; that is expected).
- [ ] GA4: traffic sources include YouTube.
- [ ] Recheck Shark merchant site; if back online, unhide it.

### Rollback (if something breaks)
Cloudflare → Workers & Pages → mannyxgoat-site → Deployments → the December 4 ~09:57 ET deployment → Rollback. Details in `backup/ROLLBACK.md`.

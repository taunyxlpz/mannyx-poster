# MannyXGoat.com — Launch report (December 4, 2026)

**Status: published and verified.** New version live on https://mannyxgoat.com since about 11:30 AM ET.

## 1. Incident during publication (resolved)
| Time (ET) | What happened |
|---|---|
| ~11:20 | First publish. Pages were served as `application/octet-stream` (some browsers would download them instead of showing them). |
| ~11:23 | **Rolled back** to the previous version (as you asked). Confirmed `text/html`. |
| ~11:25 | Second publish with file types set. The problem stayed, because Cloudflare reuses files it already has (same content = same stored file, same wrong type). Rolled back again at ~11:27. |
| ~11:30 | Third publish: every file was made unique (a tiny build tag, no visible change; images and fonts are pixel- and glyph-identical). **All 55 files now have the right type.** |

The site showed the wrong content type for about 3 + 2 minutes in total. Nothing was lost; backup and rollback stay as they were.

## 2. Production checks (evidence)
- **Content types:** 12 HTML, 10 WebP, 9 AVIF, 16 fonts, 2 PNG, 1 JPG, 1 PDF, 1 XML, 3 TXT — 0 wrong.
- **Routes:** the 11 pages → 200. `/watch/` and `/watch.html` → `/watch`. Unknown page → branded 404.
- **Old links:** `mannyxgoat.com/#vote` → `/crew#vote` (5 poll options), `/#shop` → `/shop#shop` (26 products).
- **Indexing:** no noindex, no X-Robots-Tag; robots.txt `Allow: /` + sitemap; sitemap lists 11 URLs.
- **Staging:** still blocked (`noindex` meta + header + `Disallow: /`).
- **Canonical:** each page points to its own clean URL.
- **Structured data:** 2 JSON-LD blocks per page, 3 on /episodes (adds the episode videos).
- **Identity:** home shows "Content creator · Music producer · Entrepreneur · Audiovisual production".
- **Shark:** 3 elements kept in the code, 0 visible.
- **Forms:** X Crew form → Kit form 10282988. Kit post-confirmation redirect changed to `https://mannyxgoat.com/crew?subscribed=1` (used to count confirmed sign-ups).
- **Polls:** the votes server answers from mannyxgoat.com (current counts: Sea Ray 1, others 0).
- **Translations:** EN/ES switch works; French tested live (menu: Accueil, Regarder, Projets, Explorer, Boutique, X Crew).
- **Affiliates:** Amazon, Awin (Redodo AW8, Gill, Yak Power…), DJI and Expedia links present; Shark hidden.

## 3. Lighthouse on production (PageSpeed Insights)
Performance / Accessibility / Best practices / **SEO**

| Page | Mobile | Desktop |
|---|---|---|
| Home | 97 / 100 / 100 / **100** | 97 / 100 / 100 / **100** |
| Watch | 99 / 100 / 100 / **100** | 100 / 100 / 100 / **100** |
| Projects | 98 / 100 / 100 / **100** | 99 / 100 / 100 / **100** |
| Shop | 97 / 100 / 100 / **100** | 99 / 100 / 100 / **100** |
| X Crew | 99 / 100 / 100 / **100** | 100 / 100 / 100 / **100** |
| Sea Ray | 91 / 100 / 100 / **100** | 99 / 100 / 100 / **100** |
| Auction car | 99 / 100 / 100 / **100** | 99 / 100 / 100 / **100** |
| Brands | 98 / 100 / 100 / **100** | 98 / 100 / 100 / **100** |
| Episodes | 99 / 100 / 100 / **100** | 100 / 100 / 100 / **100** |
| Privacy | 99 / 100 / 100 / **100** | 100 / 100 / 100 / **100** |
| Terms | 98 / 100 / 100 / **100** | 100 / 100 / 100 / **100** |

SEO 100, Accessibility 100 and Best practices 100 on all 22 runs. Sea Ray mobile (91) and Privacy desktop (89 on the first run, 100 on the rerun) were measured right after publishing, while Cloudflare was still caching the new files; Sea Ray mobile went from 81 to 91 on the rerun.

## 4. Google Search Console
- TXT record added in Cloudflare (only that one; 11 → 12 records).
- Domain property **mannyxgoat.com verified** (account taunyxlpz@gmail.com).
- Sitemap submitted: "Sitemap submitted successfully", 11 pages discovered.
- Indexing requested: /, /watch, /projects, /shop, /crew, /episodes, /sea-ray.

## 5. Google Analytics 4
- New account **Manny X**, property **MannyXGoat.com** (ID 567438263), stream "MannyXGoat.com web", Measurement ID **G-QEQ5DX87PJ**. No earlier Manny X property existed (only a Firebase "shootspot" property, untouched).
- Time zone New York, currency USD, event data retention 14 months, enhanced measurement on.
- Custom dimensions: Project name, Affiliate merchant, Product category.
- Realtime already shows data from mannyxgoat.com (page_view, project_view, product_interaction, collab_request…). Those test events came from my checks.

**Events tracked**
| Requested | Event | When |
|---|---|---|
| Clicks to YouTube | `youtube_click` (+ `video_click` for a single video) | any link to youtube.com / youtu.be |
| Affiliate clicks | `affiliate_click` (merchant) | Amazon, Awin, DJI, Expedia, sponsored links |
| Confirmed X Crew sign-ups | `sign_up` | page opened from Kit's confirmation redirect |
| Form submits | `generate_lead` | X Crew form submitted (before confirmation) |
| Project visits | `project_view` (project name) | /sea-ray, /auction-car, /brands, /episodes, /projects |
| Product interactions | `product_interaction` (filter or click, category) | Shop filters and product cards |
| Video plays | `video_start_click` + GA's automatic video events | "Watch latest video" player |
| Collaboration requests | `collab_request` (email / media kit / link) | email links, media kit, Work with me section |

**Consent and privacy**
- Consent Mode v2. EEA, UK and Switzerland: analytics off until the visitor accepts (banner in EN/ES). Rest of the world: on by default, with **"Cookie settings"** in every footer to turn it off. Global Privacy Control is respected. Ads storage, ad personalization and ad data always off.
- Privacy policy updated: new "Analytics and cookies" section (EN/ES). Google Fonts removed from the list, because the fonts are now served from mannyxgoat.com.

## 6. Pending
1. **Key events:** after GA lists the new events (up to 24 h), star `sign_up`, `generate_lead`, `affiliate_click` and `collab_request` in Admin → Events. GA does not allow it before the events appear there.
2. **Confirmed sign-up test:** subscribe with a real test email, confirm, and check that `sign_up` appears in Realtime. Then delete the test subscriber in Kit.
3. **Kit sender hola@mannyxgoat.com** is still "pending" in Kit (confirmation email never arrived).
4. **Shark merchant site** is still down; the card stays hidden until it is back.
5. **YouTube:** nothing changed on the channel. Optional: add the site link to the descriptions of episodes 001–003.
6. **Search Console:** the old home URL was reported as "Duplicate without user-selected canonical" (data from before the launch). It should clear after Google recrawls the home page.

## 7. Backup and rollback
- Previous production: branch `backup-prod-2026-12-04` + `backup/ROLLBACK.md`.
- Cloudflare: Workers & Pages → mannyxgoat-site → Deployments → version **3428a6ef** → ⋯ → Rollback (the same procedure was used twice today and worked).
- Release published today: `prod-release/` in branch `tmp-mannyxgoat-deploy` (commit 9e96159).

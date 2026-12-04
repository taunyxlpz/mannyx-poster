#!/usr/bin/env python3
# v16 -> v17: share image, phone icon, legal links. Also patches sea-ray.html (rerun after sea_ray.py).
OG = ('<meta property="og:image" content="https://mannyxgoat.com/og.jpg">\n'
      '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
      '<meta property="og:image:alt" content="Manny X · Real life. No limits. · Vida real. Sin límites.">\n'
      '<meta name="twitter:image" content="https://mannyxgoat.com/og.jpg">\n'
      '<link rel="apple-touch-icon" href="/icon.png">\n')
LEGAL = (' · <a href="/privacy"><span data-en="">Privacy</span><span data-es="">Privacidad</span></a>'
         ' · <a href="/terms"><span data-en="">Terms</span><span data-es="">Términos</span></a>')

def patch(s, footer_anchor):
    if 'og:image' not in s:
        k = s.find('</head>'); s = s[:k] + OG + s[k:]
    if '/privacy' not in s:
        k = s.find(footer_anchor); assert k > 0, footer_anchor
        k += len(footer_anchor); s = s[:k] + LEGAL + s[k:]
    return s

s = open('v16.html').read()
s = patch(s, '<a href="mailto:office@taunyx.com">office@taunyx.com</a>')
if 'twitter:card' in s and 'twitter:site' not in s:
    s = s.replace('<meta name="twitter:card"', '<meta name="twitter:site" content="@mannyxgoat">\n<meta name="twitter:card"', 1)
open('v17.html', 'w').write(s)

r = open('sea-ray.html').read()
r = patch(r, '<a href="/">mannyxgoat.com</a>')
open('sea-ray.html', 'w').write(r)

open('sitemap.xml', 'w').write('''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://mannyxgoat.com/</loc><lastmod>2026-12-04</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>
<url><loc>https://mannyxgoat.com/sea-ray</loc><lastmod>2026-12-04</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>
<url><loc>https://mannyxgoat.com/privacy</loc><lastmod>2026-12-04</lastmod><priority>0.2</priority></url>
<url><loc>https://mannyxgoat.com/terms</loc><lastmod>2026-12-04</lastmod><priority>0.2</priority></url>
</urlset>
''')
open('robots.txt', 'w').write('User-agent: *\nAllow: /\n\nSitemap: https://mannyxgoat.com/sitemap.xml\n')
print('ok', s.count('og:image'), r.count('/privacy'))

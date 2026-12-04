import shutil,os,glob
PAGES=['','watch','projects','shop','crew','sea-ray','auction-car','brands','episodes','privacy','terms']
for mode in ['staging','prod']:
    d=f'dist/{mode}'
    for f in ['privacy.html','terms.html','media-kit.pdf','og.jpg']: shutil.copy(f,d)
    open(f'{d}/sea-ray.html','w').write(open('sea-ray.html').read().replace('href="/#projects"','href="/projects"'))
    for f in glob.glob('img/*.webp'): shutil.copy(f,d)
    shutil.copy('/home/claude/logo/mannyx-icon.png',f'{d}/icon.png'); shutil.copy('/home/claude/logo/mannyx-logo.png',f'{d}/logo.png')
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://mannyxgoat.com/{p}</loc><lastmod>2026-12-04</lastmod></url>\n' for p in PAGES)+'</urlset>\n'
    open(f'{d}/sitemap.xml','w').write(sm)
    cache='/*.webp\n  Cache-Control: public, max-age=31536000, immutable\n/og.jpg\n  Cache-Control: public, max-age=86400\n/icon.png\n  Cache-Control: public, max-age=86400\n/logo.png\n  Cache-Control: public, max-age=86400\n'
    if mode=='staging':
        open(f'{d}/robots.txt','w').write('User-agent: *\nDisallow: /\n')
        open(f'{d}/_headers','w').write('/*\n  X-Robots-Tag: noindex, nofollow\n'+cache)
    else:
        open(f'{d}/robots.txt','w').write('User-agent: *\nAllow: /\n\nSitemap: https://mannyxgoat.com/sitemap.xml\n')
        open(f'{d}/_headers','w').write(cache)
    print(mode,sorted(os.listdir(d)))

#!/usr/bin/env python3
# v18 -> v19: premium navigation, homepage hierarchy, honest partner labels, performance.
# Writes v19.html and img/ files. Does NOT deploy.
import re, base64, io, os, sys
from PIL import Image
sys.path.insert(0, '/tmp'); from blocks import blocks

s = open('v18.html').read()
os.makedirs('img', exist_ok=True)

def bi(en, es): return f'<span data-en="">{en}</span><span data-es="">{es}</span>'

# ---------- 1) inline base64 images -> optimized files ----------
def extract(pattern_before, name, width, q=80):
    global s
    m = None
    for mm in re.finditer(r'data:image/([a-z]+);base64,([A-Za-z0-9+/=]+)', s):
        if pattern_before in s[max(0, mm.start()-300):mm.start()]: m = mm; break
    assert m, name
    im = Image.open(io.BytesIO(base64.b64decode(m.group(2)))).convert('RGB')
    if im.width > width: im = im.resize((width, round(im.height*width/im.width)), Image.LANCZOS)
    im.save(f'img/{name}.webp', 'WEBP', quality=q, method=6)
    s = s[:m.start()] + f'/img/{name}.webp' + s[m.end():]
    return im.size
av = extract('<img class="avatar" src="', 'manny-x', 600, 82)
sr = extract('<figure class="feat-img reveal"><img src="', 'sea-ray-dock', 900, 78)
bd = extract("background-image:url('", 'band', 1100, 72)
# hero image: high priority, never lazy
s = s.replace('<img class="avatar" src="/img/manny-x.webp"', '<img class="avatar" src="/img/manny-x.webp" fetchpriority="high" decoding="async"', 1)
# Sea Ray featured image: correct intrinsic size
s = re.sub(r'(<img src="/img/sea-ray-dock\.webp"[^>]*?)width="\d+" height="\d+"', rf'\1width="{sr[0]}" height="{sr[1]}"', s, count=1)

# ---------- 2) fonts: non-blocking ----------
FONT = re.search(r'<link rel="stylesheet" href="(https://fonts\.googleapis\.com/css2[^"]+)">', s)
href = FONT.group(1)
s = s.replace(FONT.group(0),
  f'<link rel="preload" as="style" href="{href}">'
  f'<link rel="stylesheet" href="{href}" media="print" onload="this.media=\'all\'">'
  f'<noscript><link rel="stylesheet" href="{href}"></noscript>'
  '<link rel="preload" as="image" href="/img/manny-x.webp" fetchpriority="high">', 1)

# ---------- 3) navigation: 6 categories + submenus + mobile drawer ----------
LATEST = 'https://www.youtube.com/@MannyXGoat/videos'
MENU = [
 ('home', '#top', bi('Home','Inicio'), []),
 ('watch', '#watch', bi('Watch','Ver'), [
   ('#watch', bi('Latest video','Último video')),
   ('#series', bi('Episode calendar','Calendario de episodios')),
   ('#reels', 'Reels'),
   ('#music', bi('Music','Música')),
   ('#channels', bi('Channels','Canales'))]),
 ('projects', '#projects', bi('Projects','Proyectos'), [
   ('/sea-ray', bi('Project 001 · Sea Ray','Proyecto 001 · Sea Ray')),
   ('#projects', bi('All projects','Todos los proyectos')),
   ('#adventures', bi('Next adventures','Próximas aventuras')),
   ('#vote', bi('Vote the next episode','Vota el próximo episodio'))]),
 ('explore', '#travel', bi('Explore','Explora'), [
   ('#travel', bi('Travel','Viajes')),
   ('#gear', bi('Gear I use','Mi equipo')),
   ('#toolkit', bi('Boat day toolkit','Kit para el bote')),
   ('#guide', bi('Boat &amp; fish guide','Guía de bote y pesca'))]),
 ('shop', '#shop', bi('Shop','Tienda'), [
   ('#shop', 'VANTIDE · VULPAW'),
   ('#local', bi('Partners','Socios')),
   ('#work', bi('Work with me','Trabaja conmigo')),
   ('/media-kit.pdf', 'Media kit')]),
 ('crew', '#crew', 'X Crew', [
   ('#newsletter', bi('Join the newsletter','Únete a la newsletter')),
   ('#crew', bi('The crew','El crew')),
   ('#vote', bi('Polls','Votaciones')),
   ('#about', bi('About Manny','Sobre Manny'))]),
]
def menu_html(mobile=False):
    out = []
    for key, href, label, subs in MENU:
        if not subs:
            out.append(f'<li><a class="nv-top" href="{href}">{label}</a></li>'); continue
        sid = f'{"m" if mobile else "d"}-sub-{key}'
        items = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in subs)
        out.append(f'<li class="has-sub"><a class="nv-top" href="{href}">{label}</a>'
                   f'<button class="nv-caret" type="button" aria-expanded="false" aria-controls="{sid}" aria-label="Open {key} menu"><svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg></button>'
                   f'<ul class="nv-sub" id="{sid}">{items}</ul></li>')
    return ''.join(out)

old_nav = re.search(r'<nav aria-label="Sections">[\s\S]*?</nav>', s).group(0)
new_nav = (f'<nav class="nv" aria-label="Main"><ul class="nv-list">{menu_html()}</ul></nav>'
           '<button class="nv-burger" type="button" aria-expanded="false" aria-controls="nv-drawer" aria-label="Menu">'
           '<span></span><span></span><span></span></button>')
s = s.replace(old_nav, new_nav, 1)
drawer = (f'<div class="nv-drawer" id="nv-drawer" hidden><nav aria-label="Main mobile"><ul class="nv-mlist">{menu_html(True)}</ul></nav>'
          f'<div class="nv-dcta"><a class="btn primary" href="{LATEST}" target="_blank" rel="noopener">{bi("▶ Watch latest video","▶ Ver el último video")}</a>'
          f'<a class="btn" href="#newsletter">{bi("Join X Crew","Únete al X Crew")}</a></div></div>')
s = s.replace('</header>', drawer + '\n</header>', 1)

NAV_CSS = '''
/* ---- v19 navigation ---- */
header .bar{gap:1rem}
.nv{margin-left:auto;display:block!important}
.nv-list{display:flex;align-items:center;gap:.25rem;list-style:none;margin:0;padding:0}
.nv-list>li{position:relative;display:flex;align-items:center}
.nv-top{display:block;padding:.55rem .7rem;border-radius:999px;text-decoration:none;font:700 .9rem/1 var(--display);color:#e6e6e6;letter-spacing:.01em;white-space:nowrap}
.nv-top:hover,.nv-list>li:focus-within>.nv-top{color:#fff;background:#151515}
.nv-caret{display:none}
.nv-list .nv-sub{position:absolute;top:calc(100% + 6px);left:0;min-width:230px;list-style:none;margin:0;padding:.45rem;background:#0d0d0d;border:1px solid var(--line);border-radius:14px;box-shadow:0 18px 40px rgba(0,0,0,.55);opacity:0;visibility:hidden;transform:translateY(-4px);transition:opacity .16s,transform .16s,visibility .16s;z-index:20}
.nv-list>li.has-sub:hover>.nv-sub,.nv-list>li.has-sub:focus-within>.nv-sub{opacity:1;visibility:visible;transform:none}
.nv-sub a{display:block;padding:.6rem .75rem;border-radius:9px;text-decoration:none;color:#d6d6d6;font-weight:600;font-size:.9rem}
.nv-sub a:hover,.nv-sub a:focus{background:#1a1a1a;color:#fff}
.nv-burger{display:none;margin-left:auto;width:44px;height:44px;border:1px solid var(--line);border-radius:12px;background:#0d0d0d;cursor:pointer;flex-direction:column;justify-content:center;align-items:center;gap:5px}
.nv-burger span{display:block;width:20px;height:2px;background:#fff;border-radius:2px;transition:transform .2s,opacity .2s}
.nv-burger[aria-expanded=true] span:nth-child(1){transform:translateY(7px) rotate(45deg)}
.nv-burger[aria-expanded=true] span:nth-child(2){opacity:0}
.nv-burger[aria-expanded=true] span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.nv-drawer{border-top:1px solid var(--line);background:#070707;max-height:calc(100dvh - 64px);overflow:auto;padding:.5rem 16px 1.2rem}
.nv-mlist{list-style:none;margin:0;padding:0}
.nv-mlist>li{display:flex;flex-wrap:wrap;align-items:center;border-bottom:1px solid #1a1a1a}
.nv-mlist .nv-top{flex:1;padding:1rem .25rem;font-size:1.05rem;border-radius:0;background:none!important}
.nv-mlist .nv-caret{display:flex;align-items:center;justify-content:center;width:44px;height:44px;border:0;background:none;color:#fff;cursor:pointer}
.nv-mlist .nv-caret svg{width:14px;transition:transform .2s}
.nv-mlist .nv-caret[aria-expanded=true] svg{transform:rotate(180deg)}
.nv-mlist .nv-sub{flex-basis:100%;list-style:none;margin:0 0 .6rem;padding:0 0 0 .5rem;display:none}
.nv-mlist .nv-sub.open{display:block}
.nv-mlist .nv-sub a{padding:.7rem .5rem}
.nv-dcta{display:grid;gap:.6rem;margin-top:1rem}
.nv-dcta .btn{justify-content:center}
@media (max-width:1100px){.nv-top{padding:.5rem .5rem;font-size:.85rem}}
@media (max-width:960px){.nv{display:none!important}.nv-burger{display:flex}header .toggle{margin-left:.25rem}}
@media (min-width:961px){.nv-drawer{display:none!important}}
html.nv-open{overflow:hidden}
.nv-drawer nav{display:block!important}
nav.nv .nv-sub a,.nv-drawer .nv-sub a{display:block!important}
.mobile-cta{flex-wrap:nowrap!important;gap:.35rem!important}
.mobile-cta a{flex:1 1 0!important;min-width:0;white-space:nowrap;font-size:.8rem!important;padding:.65rem .25rem!important}
'''
NAV_JS = '''<script>(function(){var b=document.querySelector('.nv-burger'),d=document.getElementById('nv-drawer');if(!b||!d)return;
function set(o){b.setAttribute('aria-expanded',o);d.hidden=!o;document.documentElement.classList.toggle('nv-open',o);}
b.addEventListener('click',function(){set(b.getAttribute('aria-expanded')!=='true')});
d.addEventListener('click',function(e){var a=e.target.closest('a');if(a)set(false);});
document.addEventListener('keydown',function(e){if(e.key==='Escape')set(false);});
d.querySelectorAll('.nv-caret').forEach(function(c){c.addEventListener('click',function(){var u=document.getElementById(c.getAttribute('aria-controls'));var o=c.getAttribute('aria-expanded')!=='true';c.setAttribute('aria-expanded',o);u.classList.toggle('open',o);});});
})();</script>
'''

# ---------- 4) hero CTAs ----------
cta = re.search(r'<div class="cta">[\s\S]*?</div>', s[s.find('<div class="wrap hero">'):]).group(0)
new_cta = ('<div class="cta">'
  f'<a class="btn primary" href="{LATEST}" target="_blank" rel="noopener">{bi("▶ Watch latest video","▶ Ver el último video")}</a>'
  f'<a class="btn" href="#projects">{bi("Explore projects","Explora los proyectos")}</a>'
  f'<a class="btn" href="#newsletter">{bi("Join X Crew","Únete al X Crew")}</a></div>')
s = s.replace(cta, new_cta, 1)
# mobile floating bar (nav.mobile-cta) kept as is: Subscribe / Instagram / TikTok / Watch

# ---------- 5) honest partner labels (all current partners are affiliates, none are paid sponsors) ----------
s = s.replace('<span data-en="">Sponsored · affiliate</span><span data-es="">Patrocinado · afiliado</span>', bi('Affiliate partner','Socio afiliado'))
s = s.replace('<span data-en="">Sponsored</span><span data-es="">Patrocinado</span>', bi('Affiliate','Afiliado'))
s = s.replace('<span data-en="">Sponsors &amp; ads</span><span data-es="">Patrocinadores y anuncios</span>', bi('Affiliates &amp; ad spots','Afiliados y espacios de anuncio'))
s = s.replace('<span data-en="">Official partners</span><span data-es="">Socios oficiales</span>', bi('Affiliate partners','Socios afiliados'))

# ---------- 6) homepage hierarchy ----------
a, b, bl = blocks(s)
by = {}
for st, en, h in bl:
    m = re.search(r'id="([^"]+)"', h); key = m.group(1) if m else ('hero' if 'hero' in h else 'ticker' if 'ticker' in h else 'band' if 'band' in h else None)
    assert key, h
    by[key] = s[st:en]
ORDER = ['hero','ticker',
         'watch',                                   # 2 latest video
         'featured','projects',                     # 3 featured projects
         'series','adventures',                     # 4 next adventures
         'reels','band','music','travel','channels',# 5 audiovisual & experiences
         'crew','vote','about',                     # 6 X Crew community
         'shop',                                    # 7 brands & store
         'gear','toolkit','guide',                  # 8 gear & recommendations
         'promo','local','work',                    # 9 partners & collaborators (promo slides are mostly affiliate)
         'newsletter']                              # 10 newsletter & social
assert sorted(ORDER) == sorted(by), (set(ORDER) ^ set(by))
body = '\n\n'.join(by[k] for k in ORDER)
body = re.sub(r'(<section id="[^"]+") style="padding-top:0"', r'\1', body)
s = s[:a] + '\n' + body + '\n' + s[b:]

# ---------- 7) structured data: add WebSite ----------
WS = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"Manny X","alternateName":"MannyXGoat","url":"https://mannyxgoat.com/","inLanguage":["en","es"],"publisher":{"@type":"Person","name":"Manny Lopez","alternateName":"Manny X"}}</script>'''
s = s.replace('</head>', WS + '\n</head>', 1)

# ---------- 8) inject CSS/JS ----------
k = s.rfind('</style>'); s = s[:k] + NAV_CSS + s[k:]
k = s.rfind('</body>'); s = s[:k] + NAV_JS + s[k:]

# ---------- 9) honest shop copy (samples not received yet) ----------
s = s.replace('Two house brands, tested on the water and in the booth:', 'Two house brands made for the water and the booth:')
s = s.replace('Dos marcas propias, probadas en el agua y en la cabina:', 'Dos marcas propias hechas para el agua y la cabina:')
# ---------- 10) flat asset paths (simple uploads) + responsive Sea Ray image ----------
for n in ['manny-x','sea-ray-dock','band']:
    s = s.replace(f'/img/{n}.webp', f'/{n}.webp')
s = s.replace('<img src="/sea-ray-dock.webp"', '<img src="/sea-ray-dock.webp" srcset="/sea-ray-dock-600.webp 600w, /sea-ray-dock.webp 900w" sizes="(max-width: 760px) 92vw, 45vw"', 1)
Image.open('img/sea-ray-dock.webp').resize((600, round(600*sr[1]/sr[0])), Image.LANCZOS).save('img/sea-ray-dock-600.webp', 'WEBP', quality=78, method=6)
open('v19.html', 'w').write(s)
print('ok', len(s), 'avatar', av, 'searay', sr, 'band', bd)

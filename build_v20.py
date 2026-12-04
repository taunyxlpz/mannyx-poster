#!/usr/bin/env python3
# v19 single page -> v20 multi-page site (home, watch, projects, shop, crew + 3 future project pages).
# Output: dist/staging (noindex) and dist/prod (indexable). Never deploys anything.
import re, os, shutil, json, sys, html as H
sys.path.insert(0, '/tmp'); from blocks import blocks

SRC = open('v19.html').read()
BASE = 'https://mannyxgoat.com'
def bi(en, es): return f'<span data-en="">{en}</span><span data-es="">{es}</span>'

s = SRC
# ---------------- identity: creator · music producer · entrepreneur · audiovisual pro (not a DJ) ----------------
s = s.replace('"jobTitle":"Content creator"', '"jobTitle":["Content creator","Music producer","Entrepreneur","Audiovisual producer"]')
s = s.replace(bi('Live DJ set', 'Set de DJ en vivo'), bi('Live night', 'Noche en vivo'))
s = s.replace(bi('Come to a set I play and get on camera.', 'Ven a un set que toque y sal en cámara.'),
              bi('Come to a night I produce, music and A/V, and get on camera.', 'Ven a una noche que produzco, música y A/V, y sal en cámara.'))
ROLE = ('<p class="roles">' + bi('Content creator · Music producer · Entrepreneur · Audiovisual production',
                                 'Creador de contenido · Productor musical · Empresario · Producción audiovisual') + '</p>')
s = s.replace('<h1>Manny<span class="x">X</span></h1>', '<h1>Manny<span class="x">X</span></h1>' + ROLE, 1)
s = s.replace(bi("I'm Manny Lopez. I film my life the way it happens: no studio, no script, just the camera on and whatever the day brings.",
                 "Soy Manny Lopez. Grabo mi vida como pasa: sin estudio, sin guion, la cámara prendida y lo que traiga el día."),
              bi("I'm Manny Lopez: content creator, music producer, entrepreneur and audiovisual professional in New York and New Jersey. I film my life the way it happens: no studio, no script, just the camera on and whatever the day brings.",
                 "Soy Manny Lopez: creador de contenido, productor musical, empresario y profesional audiovisual en Nueva York y New Jersey. Grabo mi vida como pasa: sin estudio, sin guion, la cámara prendida y lo que traiga el día."))
assert 'audiovisual professional in New York' in s and 'Live night' in s

# ---------------- cinematic hero: real Sea Ray photo backdrop + "now showing" strip of the published episodes ----------------
EPS = [('WfYNb1Vctv0', '001', 'A full work day in the Bronx', 'Un día entero en el Bronx'),
       ('f8y3t5QG8Qo', '002', '4 AM in the Lincoln Tunnel', '4 AM en el Lincoln Tunnel'),
       ('v-n07g_BcvM', '003', 'My first good reel', 'Mi primer reel bueno')]
PL = 'https://www.youtube.com/playlist?list=PLNhzOwXwf3P4'
strip = ('<div class="nowon" aria-label="Episodes"><span class="nowon-k">' + bi('Now showing', 'En emisión') + '</span><div class="nowon-row">' +
  ''.join(f'<a class="nowon-ep" href="https://www.youtube.com/watch?v={v}&amp;list=PLNhzOwXwf3P4" target="_blank" rel="noopener">'
          f'<img src="https://i.ytimg.com/vi/{v}/mqdefault.jpg" alt="" width="320" height="180" decoding="async" referrerpolicy="no-referrer">'
          f'<span class="nowon-t"><b>Ep {n}</b> {bi(en, es)}</span></a>' for v, n, en, es in EPS) +
  '</div></div>')
k = s.find('<div class="socials"'); s = s[:k] + strip + s[k:]
a, b, bl = blocks(s)
hst, hen = [(st, en) for st, en, h in bl if 'wrap hero' in h][0]
s = s[:hst] + '<div class="hero-cine">' + s[hst:hen] + '<div class="cine-bars" aria-hidden="true"></div></div>' + s[hen:]

# project cards -> their new pages (were pointing at the subscribe link)
cards = s[s.find('<section id="projects"'):]
cards = cards[:cards.find('</section>')]
new = cards
SUB = 'https://www.youtube.com/@MannyXGoat?sub_confirmation=1'
for slug, marker in [('auction-car', 'An auction car. Can I fix it?'), ('brands', 'Building my own brands from zero')]:
    i = new.find(marker); j = new.find(f'href="{SUB}"', i)
    new = new[:j] + f'href="/{slug}"' + new[j + len(f'href="{SUB}"'):]
i = new.find('Real life, one episode at a time'); j = new.find(f'href="{PL}"', i)
new = new[:j] + 'href="/episodes"' + new[j + len(f'href="{PL}"'):]
new = re.sub(r'(href="/(?:auction-car|brands|episodes)") target="_blank" rel="noopener"', r'\1', new)
s = s.replace(cards, new)

CSS = '''
/* ---- v20 cinematic hero ---- */
.hero-cine{position:relative;isolation:isolate;overflow:hidden}
.hero-cine::before{content:"";position:absolute;inset:0;z-index:-2;background:url(/sea-ray-dock-600.webp) center 40%/cover no-repeat;opacity:.16;filter:saturate(.7) contrast(1.1)}
.hero-cine::after{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(ellipse at 70% 40%,rgba(227,18,11,.22),transparent 55%),linear-gradient(180deg,rgba(7,7,7,.35),#070707 92%)}
.cine-bars{position:absolute;inset:0;pointer-events:none;background:linear-gradient(#000 0 0) top/100% 10px no-repeat,linear-gradient(#000 0 0) bottom/100% 10px no-repeat;opacity:.6}
.roles{margin:.35rem 0 0;font:700 .78rem/1.5 var(--mono,monospace);letter-spacing:.08em;text-transform:uppercase;color:#cfcfcf}
.nowon{margin:1.1rem 0 .4rem}
.nowon-k{display:block;font:700 .72rem/1 var(--mono,monospace);letter-spacing:.16em;text-transform:uppercase;color:var(--reef);margin-bottom:.55rem}
.nowon-row{display:grid;grid-template-columns:repeat(3,1fr);gap:.55rem;max-width:560px}
.nowon-ep{display:block;text-decoration:none;color:#e6e6e6;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#0d0d0d;transition:transform .2s,border-color .2s}
.nowon-ep:hover{transform:translateY(-2px);border-color:var(--brand)}
.nowon-ep img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.nowon-t{display:block;padding:.35rem .45rem;font-size:.72rem;line-height:1.25}
.nowon-t b{color:var(--reef)}
@media (prefers-reduced-motion:reduce){.nowon-ep{transition:none}}
/* ---- v20 hub + page heads ---- */
.hub{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
.hub a{display:flex;flex-direction:column;gap:.35rem;min-height:170px;padding:1.2rem;border:1px solid var(--line);border-radius:18px;background:linear-gradient(160deg,#141414,#0b0b0b);text-decoration:none;color:#fff;transition:border-color .2s,transform .2s}
.hub a:hover{border-color:var(--brand);transform:translateY(-3px)}
.hub .hk{font:700 .72rem/1 var(--mono,monospace);letter-spacing:.14em;text-transform:uppercase;color:var(--reef)}
.hub h3{margin:.2rem 0;font:800 1.35rem/1.1 var(--display)}
.hub p{margin:0;color:#bdbdbd;font-size:.92rem}
.hub .go{margin-top:auto;color:var(--reef);font-weight:700}
@media (max-width:900px){.hub{grid-template-columns:1fr 1fr}}
@media (max-width:520px){.hub{grid-template-columns:1fr}}
.phead{padding:clamp(40px,7vw,80px) 0 10px}
.phead h1{font:900 clamp(2.2rem,6vw,4rem)/1 var(--display);margin:.4rem 0 .6rem}
.phead p{max-width:62ch;color:#cfcfcf}
.crumbs{font-size:.85rem;color:#9a9a9a}.crumbs a{color:#cfcfcf}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]


# ---------------- guard toolkit/tide script so it does nothing on pages without the toolkit ----------------
_i = s.find("document.getElementById('ckReset').addEventListener(")
s = s.replace("document.getElementById('ckReset').addEventListener(", "document.getElementById('ckReset')?.addEventListener(", 1)
_u = s.find("  upd();\n", s.find("ckReset')?.addEventListener("))
s = s[:_u] + "  if(document.getElementById('ckCount'))upd();\n" + s[_u+len("  upd();\n"):]
_t = s.find("  const st=document.getElementById('tdSt')")
_e = s.find("  load();\n}\n</script>", _t)
assert _t > 0 and _e > _t
s = s[:_t] + "  if(document.getElementById('tdSt')){\n" + s[_t:_e] + "  load();\n  }\n}\n</script>" + s[_e+len("  load();\n}\n</script>"):]

# block scripts: page-specific parts come after the shared parts, so contain errors on pages that lack those elements
s, _n = re.subn(r'<script>(\s*)\{([\s\S]*?)\n\}(\s*)</script>', lambda m: '<script>' + m.group(1) + 'try{' + m.group(2) + '\n}catch(e){}' + m.group(3) + '</script>', s)
assert _n >= 4, _n

# ---------------- split into pages ----------------
a, b, bl = blocks(s)
by = {}
for st, en, h in bl:
    m = re.search(r'id="([^"]+)"', h)
    key = m.group(1) if m else ('hero' if 'hero-cine' in h else 'ticker' if 'ticker' in h else 'band' if 'band' in h else None)
    assert key, h; by[key] = s[st:en]
HEAD, TAIL = s[:a], s[b:]

def phead(kick_en, kick_es, h_en, h_es, p_en, p_es, crumb_en, crumb_es):
    return (f'<div class="wrap phead"><p class="crumbs"><a href="/">{bi("Home","Inicio")}</a> · {bi(crumb_en, crumb_es)}</p>'
            f'<div class="label kicker">{bi(kick_en, kick_es)}</div><h1>{bi(h_en, h_es)}</h1><p>{bi(p_en, p_es)}</p></div>')

HUB = ('<section id="explore-hub"><div class="wrap"><div class="label kicker">' + bi('The Manny X world', 'El mundo Manny X') + '</div>'
  '<h2>' + bi('Pick where to go', 'Escoge a dónde ir') + '</h2><div class="hub">' +
  ''.join(f'<a href="{h}"><span class="hk">{k}</span><h3>{t}</h3><p>{d}</p><span class="go">{g} →</span></a>' for h, k, t, d, g in [
   ('/watch', bi('Watch', 'Ver'), bi('Episodes, Reels &amp; music', 'Episodios, Reels y música'), bi('The latest video, the episode calendar, Reels, my music and my other channels.', 'El último video, el calendario de episodios, Reels, mi música y mis otros canales.'), bi('Go to Watch', 'Ir a Ver')),
   ('/projects', bi('Projects', 'Proyectos'), bi('Real projects', 'Proyectos reales'), bi('The Sea Ray, the auction car, my brands and the episode series, each with its real status.', 'El Sea Ray, el carro de subasta, mis marcas y la serie de episodios, cada uno con su estado real.'), bi('Go to Projects', 'Ir a Proyectos')),
   ('/shop', bi('Shop', 'Tienda'), 'VANTIDE · VULPAW', bi('My two house brands. The store opens February 7, 2027.', 'Mis dos marcas propias. La tienda abre el 7 de febrero de 2027.'), bi('Go to Shop', 'Ir a la Tienda')),
   ('/crew', 'X Crew', bi('Join the crew', 'Únete al crew'), bi('Newsletter, polls and the creators I ride with.', 'Newsletter, votaciones y los creadores con los que me muevo.'), bi('Go to X Crew', 'Ir a X Crew')),
  ]) + '</div></div></section>')

PAGES = {
 'index': dict(blocks=['hero', 'ticker', 'watch', 'featured', 'HUB', 'series', 'about', 'travel', 'gear', 'toolkit', 'guide', 'promo', 'local', 'work', 'newsletter'],
               title=None),
 'watch': dict(blocks=['PHEAD', 'watch', 'series', 'reels', 'band', 'music', 'channels'],
               title='Watch · Manny X', desc='Watch Manny X: the latest video, the episode calendar (Tue &amp; Fri 7 PM ET), Reels, original music and channels.',
               head=phead('Watch', 'Ver', 'Watch', 'Ver', 'The latest video, the episode calendar, Reels, my music and my other channels.', 'El último video, el calendario de episodios, Reels, mi música y mis otros canales.', 'Watch', 'Ver')),
 'projects': dict(blocks=['PHEAD', 'featured', 'projects', 'adventures'],
               title='Projects · Manny X', desc='Real projects by Manny X with their real status: the 1997 Sea Ray, an auction car, the VANTIDE and VULPAW brands and the episode series.',
               head=phead('Projects', 'Proyectos', 'Real projects', 'Proyectos reales', 'Every project is a story with a start, problems and an ending. Here is where each one really is.', 'Cada proyecto es una historia con un inicio, problemas y un final. Aquí ves en qué va cada uno de verdad.', 'Projects', 'Proyectos')),
 'shop': dict(blocks=['PHEAD', 'shop'],
               title='Shop · VANTIDE &amp; VULPAW · Manny X', desc='VANTIDE and VULPAW, the house brands of Manny X. The store opens February 7, 2027.',
               head=phead('Shop', 'Tienda', 'The Store', 'La Tienda', 'VANTIDE and VULPAW, my two house brands. Opens February 7, 2027.', 'VANTIDE y VULPAW, mis dos marcas propias. Abre el 7 de febrero de 2027.', 'Shop', 'Tienda')),
 'crew': dict(blocks=['PHEAD', 'newsletter', 'vote', 'crew'],
               title='X Crew · Manny X', desc='Join the X Crew: newsletter, polls on the next episode and the creators Manny X rides with.',
               head=phead('Community', 'Comunidad', 'X Crew', 'X Crew', 'Get new episodes first, vote on what comes next and meet the creators I ride with.', 'Recibe los episodios primero, vota qué viene después y conoce a los creadores con los que me muevo.', 'X Crew', 'X Crew')),
}

# where each id lives (first page that holds it, index last so pages win for moved blocks)
def ids_in(html_): return set(re.findall(r'\bid="([^"]+)"', html_))
PAGE_OF = {}
for p in ['watch', 'projects', 'shop', 'crew', 'index']:
    for k in PAGES[p]['blocks']:
        if k in by:
            for i in ids_in(by[k]): PAGE_OF.setdefault(i, p)
PAGE_OF['explore-hub'] = 'index'; PAGE_OF['top'] = 'index'
URL = lambda p: '/' if p == 'index' else f'/{p}'

# nav: point to pages
NAVMAP = {'#top': '/', '#watch': '/watch', '#projects': '/projects', '#travel': '/#travel', '#shop': '/shop', '#crew': '/crew'}
def fix_links(h, page):
    def rep(m):
        frag = m.group(1)
        tgt = PAGE_OF.get(frag)
        if tgt is None: return m.group(0)
        if tgt == page: return f'href="#{frag}"'
        return f'href="{URL(tgt)}#{frag}"'
    h = re.sub(r'href="#([A-Za-z][\w-]*)"', rep, h)
    h = re.sub(r'href="https://mannyxgoat\.com/#([A-Za-z][\w-]*)"', lambda m: rep(m) if PAGE_OF.get(m.group(1)) else m.group(0), h)
    return h

def head_for(p, cfg, prod):
    h = HEAD
    url = BASE + URL(p)
    if cfg.get('title'):
        h = re.sub(r'<title>[\s\S]*?</title>', f'<title>{cfg["title"]}</title>', h, count=1)
        h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{cfg["desc"]}">', h, count=1)
        h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{cfg["title"]}">', h, count=1)
        h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{cfg["desc"]}">', h, count=1)
        h = h.replace('<meta name="twitter:title" content="Manny X · Real life. No limits.">', f'<meta name="twitter:title" content="{cfg["title"]}">')
        h = h.replace('<link rel="preload" as="image" href="/manny-x.webp" fetchpriority="high">', '')
        h = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"WebSite"[\s\S]*?</script>', '', h)
        h = h.replace('</head>', '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Manny X", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": re.sub(r' ·.*', '', H.unescape(cfg["title"])), "item": url}]}) + '</script>\n</head>', 1)
    h = h.replace('<link rel="canonical" href="https://mannyxgoat.com/">', f'<link rel="canonical" href="{url}">')
    h = h.replace('<meta property="og:url" content="https://mannyxgoat.com/">', f'<meta property="og:url" content="{url}">')
    if not prod:
        h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1) if '<meta charset="utf-8">' in h else h.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    # nav hrefs
    for old, newh in NAVMAP.items():
        h = h.replace(f'<a class="nv-top" href="{old}">', f'<a class="nv-top" href="{newh}">')
    return h

REDIR = '''<script>(function(){var m=%s,h=location.hash.slice(1);if(m[h])location.replace(m[h]+'#'+h);})();</script>'''
moved = {i: URL(p) for i, p in PAGE_OF.items() if p != 'index' and i not in ids_in(''.join(by[k] for k in PAGES['index']['blocks'] if k in by))}

def build(prod):
    out = {}
    for p, cfg in PAGES.items():
        parts = []
        for k in cfg['blocks']:
            if k == 'HUB': parts.append(HUB)
            elif k == 'PHEAD': parts.append(cfg['head'])
            else: parts.append(by[k])
        main = '\n\n'.join(parts)
        page = head_for(p, cfg, prod) + '\n' + main + '\n' + TAIL
        page = fix_links(page, p)
        if p == 'index':
            page = page.replace('</head>', (REDIR % json.dumps(moved)) + '\n</head>', 1)
        else:
            page = page.replace('<main id="top">', '<main id="top" class="subpage">', 1)
        out[p] = page
    return out


# ---------------- future project pages (real info + planning status only) ----------------
sys.path.insert(0, '.')
from brand import vantide, foxlab
def stage_list(items):
    return '<ol class="pp-stages">' + ''.join(f'<li class="{c}"><span class="dot"></span>{t}</li>' for c, t in items) + '</ol>'
def pp_main(num, kick, h_en, h_es, d_en, d_es, now_en, now_es, stages, cover, videos, nxt_en, nxt_es, extra=''):
    return f"""<div class="wrap phead pp"><p class="crumbs"><a href="/">{bi("Home","Inicio")}</a> · <a href="/projects">{bi("Projects","Proyectos")}</a> · {num}</p>
<div class="pp-grid"><div><div class="label kicker">{bi("Project","Proyecto")} {num} · {kick}</div><h1>{bi(h_en,h_es)}</h1><p class="pp-lede">{bi(d_en,d_es)}</p>
<div class="pp-status"><span class="pp-badge">{bi("Status","Estado")}</span> {bi(now_en,now_es)}</div></div>
<figure class="pp-cover" aria-hidden="true">{cover}</figure></div></div>
<section><div class="wrap"><h2>{bi("Stages","Etapas")}</h2>{stage_list(stages)}
<p class="pp-note">{bi("Progress is shown by stage, never as an estimated percentage. A stage is marked done only when it really happened on camera.","El avance se muestra por etapas, nunca como un porcentaje estimado. Una etapa se marca como hecha solo cuando de verdad pasó en cámara.")}</p></div></section>
<section><div class="wrap pp-cols"><div class="pp-box"><h2>{bi("Videos","Videos")}</h2>{videos}</div>
<div class="pp-box"><h2>{bi("Budget &amp; real costs","Presupuesto y gastos reales")}</h2><p>{bi("No costs logged yet. Every real cost goes here as it happens, with the receipt.","Todavía no hay gastos registrados. Cada gasto real se anota aquí cuando pase, con su recibo.")}</p></div>
<div class="pp-box"><h2>{bi("Next step","Próximo paso")}</h2><p>{bi(nxt_en,nxt_es)}</p></div></div></section>
{extra}
<section><div class="wrap pp-cta"><h2>{bi("Follow it live","Síguelo en vivo")}</h2><p>{bi("Get every update first and vote on what comes next.","Recibe cada novedad primero y vota qué viene después.")}</p>
<div class="cta"><a class="btn primary" href="/crew#newsletter">{bi("Join X Crew","Únete al X Crew")}</a><a class="btn" href="/crew#vote">{bi("Vote the next episode","Vota el próximo episodio")}</a><a class="btn" href="/projects">{bi("All projects","Todos los proyectos")}</a></div></div></section>"""

def ep_cards(done_only=False):
    c = ''.join(f'<a class="nowon-ep" href="https://www.youtube.com/watch?v={v}&amp;list=PLNhzOwXwf3P4" target="_blank" rel="noopener"><img src="https://i.ytimg.com/vi/{v}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" referrerpolicy="no-referrer"><span class="nowon-t"><b>Ep {n}</b> {bi(en,es)}</span></a>' for v, n, en, es in EPS)
    return f'<div class="nowon-row pp-eps">{c}</div>'
NOVID = '<p>' + bi('No episode yet. The first one comes out when this stage starts on camera.','Todavía no hay episodio. El primero sale cuando esta etapa empiece en cámara.') + '</p>'
PP = {
 'auction-car': dict(title='Project 002 · An auction car · Manny X', desc='Project 002: Manny X buys a car nobody wants at auction and tries to put it back on the road. Status: looking for the first car.',
   main=pp_main('002', bi('Garage','Garaje'), 'An auction car. Can I fix it?', 'Un carro de subasta. ¿Lo podré arreglar?',
     'I buy a car nobody wants at auction and try to put it back on the road. Real costs, real mistakes.', 'Compro en subasta un carro que nadie quiere y trato de ponerlo a andar. Costos reales, errores reales.',
     'Planning: looking for the first car.', 'En planificación: buscando el primer carro.',
     [('now', bi('The hunt','La búsqueda')), ('', bi('The buy','La compra')), ('', bi('The fix','El arreglo')), ('', bi('Does it run?','¿Arranca?'))],
     '<span class="pp-num">002</span><span class="pp-cap">' + bi('Auction car','Carro de subasta') + '</span>', NOVID,
     'Find the first car at auction.', 'Encontrar el primer carro en subasta.')),
 'brands': dict(title='Project 003 · VANTIDE &amp; VULPAW · Manny X', desc='Project 003: Manny X builds his own brands from zero, VANTIDE and VULPAW. Status: talking to factories. The store opens February 7, 2027.',
   main=pp_main('003', bi('Business','Negocio'), 'Building my own brands from zero', 'Creando mis propias marcas desde cero',
     'VANTIDE for the boat and the booth, VULPAW for your dog. From supplier to the first box shipped.', 'VANTIDE para el bote y la cabina, VULPAW para tu perro. Desde el proveedor hasta la primera caja enviada.',
     'Talking to factories and choosing products. The store opens February 7, 2027.', 'Hablando con fábricas y eligiendo productos. La tienda abre el 7 de febrero de 2027.',
     [('done', bi('Brands created','Marcas creadas')), ('now', bi('Suppliers','Proveedores')), ('', bi('Samples','Muestras')), ('', bi('Store opens · Feb 7, 2027','Abre la tienda · 7 feb 2027'))],
     '<span class="pp-logos">' + vantide('#fff') + foxlab('#fff') + '</span>', NOVID,
     'Choose the suppliers and order the first samples.', 'Escoger los proveedores y pedir las primeras muestras.',
     '<section><div class="wrap"><a class="btn" href="/shop">' + bi('See the store line-up','Ver los productos de la tienda') + ' →</a></div></section>')),
 'episodes': dict(title='Project 004 · Real life, one episode at a time · Manny X', desc='Project 004: the Manny X episode series. Episodes 001 to 003 are out, 004 is in preparation. New episodes Tue &amp; Fri 7 PM ET.',
   main=pp_main('004', bi('Episodes','Episodios'), 'Real life, one episode at a time', 'La vida real, episodio por episodio',
     'A work day in the Bronx, 4 AM in the Lincoln Tunnel, my first good fishing reel. Three episodes out, the next one is on the way.', 'Un día de trabajo en el Bronx, las 4 AM en el Lincoln Tunnel, mi primer reel bueno. Tres episodios publicados y el próximo ya viene.',
     'Working on episode 004.', 'Trabajando en el episodio 004.',
     [('done', bi('Episode 001','Episodio 001')), ('done', bi('Episode 002','Episodio 002')), ('done', bi('Episode 003','Episodio 003')), ('now', bi('Episode 004','Episodio 004'))],
     ''.join(f'<img src="https://i.ytimg.com/vi/{v}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" referrerpolicy="no-referrer">' for v, *_ in EPS),
     ep_cards() + f'<p><a href="{PL}" target="_blank" rel="noopener">' + bi('Full playlist','Lista completa') + ' →</a></p>',
     'Episode 004. New episodes Tuesday and Friday at 7 PM ET.', 'El episodio 004. Episodios nuevos martes y viernes a las 7 PM ET.')),
}
PP_CSS = """
.pp-grid{display:grid;grid-template-columns:1.2fr .8fr;gap:2rem;align-items:center}
.pp-lede{font-size:1.1rem;color:#e6e6e6;max-width:60ch}
.pp-status{display:inline-flex;gap:.6rem;align-items:center;margin-top:.6rem;padding:.6rem .9rem;border:1px solid var(--line);border-radius:999px;background:#0d0d0d;font-weight:600}
.pp-badge{font:700 .7rem/1 var(--mono,monospace);letter-spacing:.12em;text-transform:uppercase;color:#070707;background:var(--reef);padding:.3rem .5rem;border-radius:999px}
.pp-cover{margin:0;min-height:240px;border-radius:22px;border:1px solid var(--line);background:radial-gradient(circle at 70% 30%,rgba(227,18,11,.35),transparent 60%),#0d0d0d;display:grid;place-items:center;overflow:hidden;position:relative;box-shadow:0 0 50px rgba(227,18,11,.15)}
.pp-num{font:900 clamp(5rem,14vw,9rem)/1 var(--display);color:transparent;-webkit-text-stroke:2px var(--brand)}
.pp-cap{position:absolute;bottom:14px;left:16px;font:700 .75rem/1 var(--mono,monospace);letter-spacing:.14em;text-transform:uppercase;color:#cfcfcf}
.pp-logos{display:grid;gap:1.2rem;padding:1.5rem;width:100%}.pp-logos svg{width:78%;height:auto;margin:auto;display:block}
.pp-cover img{width:100%;height:100%;object-fit:cover}
.pp-cover:has(img){display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:4px;padding:4px}
.pp-stages{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:.6rem;counter-reset:st}
.pp-stages li{position:relative;padding:1rem;border:1px solid var(--line);border-radius:14px;background:#0d0d0d;font-weight:700;color:#9a9a9a}
.pp-stages li .dot{display:block;width:12px;height:12px;border-radius:50%;border:2px solid #555;margin-bottom:.6rem}
.pp-stages li.done{color:#fff}.pp-stages li.done .dot{background:var(--brand);border-color:var(--brand)}
.pp-stages li.now{color:#fff;border-color:var(--brand)}.pp-stages li.now .dot{border-color:var(--reef);box-shadow:0 0 0 4px rgba(255,59,48,.2)}
.pp-note{color:#9a9a9a;font-size:.88rem;margin-top:.8rem}
.pp-cols{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:1rem}
.pp-box{padding:1.2rem;border:1px solid var(--line);border-radius:16px;background:#0b0b0b}.pp-box h2{font-size:1.15rem;margin-top:0}
.pp-eps{grid-template-columns:repeat(3,1fr);max-width:none}
.pp-cta .cta{display:flex;flex-wrap:wrap;gap:.6rem}
@media (max-width:860px){.pp-grid,.pp-cols{grid-template-columns:1fr}.pp-stages{grid-template-columns:1fr 1fr}}
"""
def build_projects(prod):
    out = {}
    for slug, cfg in PP.items():
        h = head_for(slug, cfg, prod).replace('</style>', PP_CSS + '</style>', 1) if False else head_for(slug, cfg, prod)
        k = h.rfind('</style>'); h = h[:k] + PP_CSS + h[k:]
        # breadcrumb: Home > Projects > page
        h = re.sub(r'(\{"@type": "ListItem", "position": 2, "name": ")[^"]*(", "item": ")[^"]*("\})',
                   lambda m: f'{{"@type": "ListItem", "position": 2, "name": "Projects", "item": "{BASE}/projects"}}, {{"@type": "ListItem", "position": 3, "name": "{H.unescape(cfg["title"]).split(" · ")[1]}", "item": "{BASE}/{slug}"}}', h, count=1)
        page = h + '\n' + cfg['main'] + '\n' + TAIL
        page = fix_links(page, slug).replace('<main id="top">', '<main id="top" class="subpage">', 1)
        out[slug] = page
    return out

if __name__ == '__main__':
    for mode in ['staging', 'prod']:
        d = f'dist/{mode}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        allp = build(mode == 'prod'); allp.update(build_projects(mode == 'prod'))
        for p, html_ in allp.items():
            open(f'{d}/{p}.html', 'w').write(html_)
    print('moved ids ->', len(moved), sorted(set(moved.values())))
    print({p: len(open(f"dist/staging/{p}.html").read()) for p in PAGES})

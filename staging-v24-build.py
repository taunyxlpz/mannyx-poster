import re,glob,os
os.chdir('stage')
s=open('index.html').read()
m0=s.find('<main');m1=s.find('</main>')
mopen=s[m0:s.find('>',m0)+1]
main=s[s.find('>',m0)+1:m1]
tagre=re.compile(r'<(/?)([a-zA-Z0-9]+)([^>]*?)(/?)>',re.S)
void={'img','br','hr','input','meta','link','source','area','col','embed','wbr','track','param'}
blocks=[];depth=0;cur=None;last=0
for m in tagre.finditer(main):
    close,tag,attrs,selfc=m.groups();tag=tag.lower()
    if tag in void or selfc: continue
    if not close:
        if depth==0: cur=m.start()
        depth+=1
    else:
        depth-=1
        if depth==0 and cur is not None: blocks.append(main[cur:m.end()]);cur=None
def key(b):
    m=re.search(r'(?:id|class)="([^"]+)"',b[:200]);return m.group(1)
B={key(b):b for b in blocks}
print(list(B))
hero=B['hero-cine']
# hero: drop pillars line, two CTAs
hero=re.sub(r'<p class="pillars-line">.*?</p>\s*','',hero,flags=re.S)
hero=re.sub(r'<a class="btn" href="/projects#projects">.*?</a>','<a class="btn" href="/explore"><span data-en="">Explore the Manny X universe</span><span data-es="">Explora el universo Manny X</span></a>',hero,count=1,flags=re.S)
hero=re.sub(r'\s*<a class="btn" href="/crew#newsletter">.*?</a>','',hero,count=1,flags=re.S)
B['hero-cine']=hero
home=['hero-cine','ticker','watch','featured','series','explore-hub','wrap promo','newsletter','work']
newmain='\n'.join(B[k] for k in home)
def page(mainhtml,title,desc,path):
    p=s[:m0]+mopen+mainhtml+s[m1:]
    p=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',p,count=1)
    p=re.sub(r'(<meta name="description" content=")[^"]*',r'\g<1>'+desc,p,count=1)
    p=re.sub(r'(<meta property="og:description" content=")[^"]*',r'\g<1>'+desc,p,count=1)
    p=re.sub(r'(<meta name="twitter:description" content=")[^"]*',r'\g<1>'+desc,p,count=1)
    p=re.sub(r'(<meta property="og:title" content=")[^"]*',r'\g<1>'+title,p,count=1)
    p=re.sub(r'(<meta name="twitter:title" content=")[^"]*',r'\g<1>'+title,p,count=1)
    p=re.sub(r'(<link rel="canonical" href=")[^"]*',r'\g<1>https://mannyxgoat.com'+path,p,count=1)
    p=re.sub(r'(<meta property="og:url" content=")[^"]*',r'\g<1>https://mannyxgoat.com'+path,p,count=1)
    return p
def phead(en,es,h1en,h1es,pen,pes):
    return (f'<div class="wrap phead"><p class="crumbs"><a href="/"><span data-en="">Home</span><span data-es="">Inicio</span></a> · <span data-en="">{en}</span><span data-es="">{es}</span></p>'
            f'<h1><span data-en="">{h1en}</span><span data-es="">{h1es}</span></h1><p><span data-en="">{pen}</span><span data-es="">{pes}</span></p></div>')
css='<style>.phead{padding-top:clamp(40px,7vw,80px);padding-bottom:10px}.phead h1{font:900 clamp(2.2rem,6vw,4rem)/1 var(--display);margin:.4rem 0 .6rem}.phead p{max-width:62ch;color:#cfcfcf}.crumbs{font-size:.85rem;color:#9a9a9a}.crumbs a{color:#cfcfcf}</style>'
open('index.html','w').write(s[:m0]+mopen+newmain+s[m1:])
ex=page(phead('Explore','Explora','Explore the Manny X universe','Explora el universo Manny X','Travel, the gear I shoot with, free boat-day tools and a fishing, boating and camping guide for NJ and NY.','Viajes, el equipo con el que grabo, herramientas gratis para el día de bote y una guía de pesca, navegación y camping para NJ y NY.')+'\n'.join(B[k] for k in ['travel','gear','toolkit','guide']),
   'Explore · Travel, gear &amp; boat tools · Manny X','Explore the Manny X universe: travel picks, the gear I use, free boat-day tools (tides, checklists, permits) and a fishing, boating and camping guide for NJ and NY.','/explore')
open('explore.html','w').write(ex.replace('</head>',css+'</head>',1))
ab=page(phead('About','Sobre mí','About Manny X','Sobre Manny X','Content creator, music producer, entrepreneur and audiovisual professional in New York and New Jersey.','Creador de contenido, productor musical, empresario y profesional audiovisual en Nueva York y New Jersey.')+B['about'],
   'About Manny X · Manny Lopez · Real life. No limits.','About Manny X (Manny Lopez): content creator, music producer, entrepreneur and audiovisual professional in New York and New Jersey. Real life, no script.','/about')
open('about.html','w').write(ab.replace('</head>',css+'</head>',1))
wk=page(phead('Work with me','Trabaja conmigo','Work with Manny X','Trabaja con Manny X','Collaborations, product integrations, affiliate partners and ad spots. Media kit and contact below.','Colaboraciones, integraciones de producto, socios afiliados y espacios de anuncio. Media kit y contacto abajo.')+B['work']+B['local'],
   'Work with Manny X · Collaborations &amp; partners','Work with Manny X: bilingual product integrations, Reels and YouTube episodes, affiliate partners and local ad spots. Media kit and contact.','/work-with-me')
open('work-with-me.html','w').write(wk.replace('</head>',css+'</head>',1))
# global replacements on all pages
R=[('href="/#travel"','href="/explore"'),('href="#travel"','href="/explore#travel"'),('href="/#gear"','href="/explore#gear"'),('href="#gear"','href="/explore#gear"'),
('href="/#toolkit"','href="/explore#toolkit"'),('href="#toolkit"','href="/explore#toolkit"'),('href="/#guide"','href="/explore#guide"'),('href="#guide"','href="/explore#guide"'),
('href="/#local"','href="/work-with-me#local"'),('href="#local"','href="/work-with-me#local"'),('href="/#about"','href="/about"'),('href="#about"','href="/about"'),
('New episodes Tue &amp; Fri 7 PM ET.','New episode every Tuesday, 7 PM ET.'),('<span>Tue &amp; Fri 7 PM ET</span>','<span>Tuesdays 7 PM ET</span>'),('<span>Mar y Vie 7 PM ET</span>','<span>Martes 7 PM ET</span>'),
("Subscribe · don't miss Friday","Subscribe · don't miss Tuesday"),('Suscríbete · no te pierdas el viernes','Suscríbete · no te pierdas el martes'),
('Full episodes, Tue &amp; Fri','A full episode every Tuesday'),('Episodios completos, mar y vie','Un episodio completo cada martes'),
('Tue &amp; Fri · 7 PM ET','Tuesday · 7 PM ET'),('Mar y Vie · 7 PM ET','Martes · 7 PM ET'),('Tue / Fri · 7 PM ET','Tuesday · 7 PM ET'),
('(Tue &amp; Fri 7 PM ET)','(Tuesdays 7 PM ET)'),('New episodes Tuesday and Friday at 7 PM ET.','A new episode every Tuesday at 7 PM ET.'),('Episodios nuevos martes y viernes a las 7 PM ET.','Un episodio nuevo cada martes a las 7 PM ET.'),
('if(wd!==2&&wd!==5) continue;','if(wd!==2) continue;'),
('.phead{padding:clamp(40px,7vw,80px) 0 10px}','.phead{padding-top:clamp(40px,7vw,80px);padding-bottom:10px}')]
extra='<style id="mx-v23">@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}.reveal{opacity:1!important;transform:none!important}}@media (max-width:900px){body{padding-bottom:88px}}</style><noscript><style>.reveal{opacity:1!important;transform:none!important}</style></noscript>'
for f in glob.glob('*.html'):
    t=open(f).read()
    for a,b in R: t=t.replace(a,b)
    if 'id="mx-v23"' not in t: t=t.replace('</head>',extra+'</head>',1)
    open(f,'w').write(t)
sm=open('sitemap.xml').read()
add=''.join(f'<url><loc>https://mannyxgoat.com/{p}</loc></url>' for p in ['explore','about','work-with-me'])
open('sitemap.xml','w').write(sm.replace('</urlset>',add+'</urlset>'))

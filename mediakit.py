AV = open('/tmp/avatar.txt').read()
SR = 'data:image/webp;base64,' + __import__('base64').b64encode(open('/tmp/searay.webp','rb').read()).decode()
html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Manny X — Media Kit</title>
<style>
@page{{size:Letter;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:Montserrat,DejaVu Sans,sans-serif;color:#fff;background:#070707}}
.page{{width:8.5in;height:11in;padding:.55in .6in;position:relative;overflow:hidden;page-break-after:always;background:#070707 radial-gradient(rgba(255,255,255,.05) 1px,transparent 1px);background-size:18px 18px}}
.page:last-child{{page-break-after:auto}}
.k{{font:600 9pt/1 DejaVu Sans Mono,monospace;letter-spacing:.16em;text-transform:uppercase;color:#FF3B30}}
h1{{font-weight:900;font-size:46pt;line-height:.95;margin:.1in 0 .08in}}h1 b{{color:#E3120B;font-style:italic}}
h2{{font-weight:800;font-size:17pt;margin:.05in 0 .12in}}
.tag{{font-weight:800;font-size:13pt;letter-spacing:.14em;color:#FF3B30;text-transform:uppercase}}
.top{{display:grid;grid-template-columns:1.25fr 1fr;gap:.35in;align-items:center}}
.av{{width:100%;border-radius:18px;border:2px solid #E3120B;box-shadow:0 0 30px rgba(227,18,11,.45)}}
p{{font-size:10.5pt;line-height:1.5;color:#dcdcdc;margin:.06in 0}}
.grid3{{display:grid;grid-template-columns:repeat(3,1fr);gap:.16in}}
.grid4{{display:grid;grid-template-columns:repeat(4,1fr);gap:.14in}}
.box{{border:1px solid #2a2a2a;border-radius:14px;padding:.14in .16in;background:#111}}
.num{{font-weight:900;font-size:24pt;line-height:1}}.lab{{font-size:8.5pt;color:#9a9a9a;margin-top:.05in}}
.sec{{margin-top:.24in}}
ul{{margin:.04in 0;padding-left:.18in}}li{{font-size:10pt;line-height:1.45;color:#dcdcdc;margin:.03in 0}}
.pk b{{display:block;font-size:12pt;margin:.04in 0}}.pk .k{{font-size:8pt}}
.foot{{position:absolute;left:.6in;right:.6in;bottom:.45in;display:flex;justify-content:space-between;font-size:9pt;color:#9a9a9a;border-top:1px solid #2a2a2a;padding-top:.1in}}
.img{{width:100%;height:1.6in;object-fit:cover;border-radius:14px;border:1px solid #2a2a2a}}
.red{{color:#FF3B30}}
</style></head><body>
<div class="page">
  <div class="top">
    <div>
      <div class="k">Media kit · December 2026</div>
      <h1>Manny <b>X</b></h1>
      <div class="tag">Real life. No limits.</div>
      <p style="margin-top:.16in">Content creator, music producer, entrepreneur and audiovisual professional, Dominican, based in New Jersey / New York. Real projects, real problems and real results: a 1997 boat that won't start, auction cars, music production and audiovisual work behind the shows, and building his own brands. In Spanish and English.</p>
      <p><span class="red">ES ·</span> Creador dominicano en New Jersey / Nueva York. Proyectos reales, problemas reales y resultados reales, en español e inglés.</p>
    </div>
    <img class="av" src="{AV}" alt="">
  </div>

  <div class="sec"><div class="k">Audience · as of Dec 4, 2026</div><h2>Where people watch</h2>
  <div class="grid4">
    <div class="box"><div class="num">10.6K</div><div class="lab">YouTube views, last 28 days</div></div>
    <div class="box"><div class="num">1,370</div><div class="lab">Instagram followers · @mannyxgoat</div></div>
    <div class="box"><div class="num">871</div><div class="lab">TikTok followers · @mannyxgoat</div></div>
    <div class="box"><div class="num">191</div><div class="lab">YouTube subscribers · @MannyXGoat</div></div>
  </div>
  <div class="grid3" style="margin-top:.14in">
    <div class="box"><div class="num">59.5%</div><div class="lab">of YouTube views from the United States</div></div>
    <div class="box"><div class="num">2.8K</div><div class="lab">views on the top video, "I found a President's boat…"</div></div>
    <div class="box"><div class="num">2×</div><div class="lab">new episodes a week, Tue &amp; Fri 7 PM ET, plus Shorts</div></div>
  </div></div>

  <div class="sec"><div class="k">Content</div><h2>What the channel is about</h2>
  <div class="grid3">
    <div class="box"><b>Projects</b><p>The '97 Sea Ray comeback, an auction car to fix, real costs and mistakes.</p></div>
    <div class="box"><b>Behind the show</b><p>Audiovisual production and music in New York clubs and events, from setup to 4 AM.</p></div>
    <div class="box"><b>Adventures &amp; business</b><p>Boating, fishing, road trips, and building the VANTIDE and VULPAW brands.</p></div>
  </div></div>

  <div class="foot"><span>mannyxgoat.com</span><span>office@taunyx.com</span><span>1 / 2</span></div>
</div>

<div class="page">
  <div class="k">Partnerships</div><h2>Ways to work together</h2>
  <div class="grid3">
    <div class="box pk"><div class="k">Quick hit</div><b>Reel / Short feature</b><ul><li>Your product in real use: on the boat, the road or the booth</li><li>Instagram + YouTube Shorts</li><li>Bilingual caption</li></ul></div>
    <div class="box pk"><div class="k">Most impact</div><b>Episode integration</b><ul><li>A story-driven segment inside a full YouTube episode</li><li>Cut-downs into Reels and Shorts</li><li>Link in description + pinned comment</li></ul></div>
    <div class="box pk"><div class="k">Long run</div><b>Ambassador / gear partner</b><ul><li>Your gear in every shoot, over months</li><li>Featured in "The kit" on mannyxgoat.com</li><li>Affiliate or sponsored</li></ul></div>
  </div>

  <div class="sec"><div class="k">Gear &amp; affiliate programs</div><h2>Brands already on the site</h2>
  <p>DJI (direct affiliate: Osmo Pocket 3, Action 6, Nano) · Gill · Redodo (code AW8 · 8% off) · Yak Power · Boat Trader · COLABOX · Expedia</p></div>

  <div class="sec"><div class="k">Featured project</div><h2>Project 001 — Save the Sea Ray</h2>
  <img class="img" src="{SR}" alt="">
  <p>Can a 1997 Sea Ray 250 Sundancer that shut down and never restarted get back in the water by April 2027? Every episode, repair and cost documented at mannyxgoat.com/sea-ray. A natural fit for marine, tools, electrical and outdoor brands.</p></div>

  <div class="sec"><div class="k">Why Manny X</div>
  <ul><li>Bilingual Spanish / English, with a US-based Hispanic audience</li><li>Products shown in real use, never scripted reviews</li><li>Every sponsored piece is clearly disclosed</li></ul></div>

  <div class="sec box" style="text-align:center"><div class="k">Rates &amp; availability</div><h2 style="margin:.06in 0">office@taunyx.com</h2><p>Instagram / TikTok @mannyxgoat · YouTube @MannyXGoat · mannyxgoat.com</p></div>
  <div class="foot"><span>Manny X · Real life. No limits.</span><span>2 / 2</span></div>
</div>
</body></html>'''
open('/tmp/mediakit.html','w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/mediakit.html');pg.wait_for_timeout(800)
    pg.pdf(path='/home/claude/site/media-kit.pdf',format='Letter',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
    pg.set_viewport_size({'width':816,'height':1056});pg.screenshot(path='/tmp/mk.png',full_page=True)
print('ok')

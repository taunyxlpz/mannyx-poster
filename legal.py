#!/usr/bin/env python3
# Builds privacy.html and terms.html for mannyxgoat.com (bilingual EN/ES toggle)
UPDATED_EN = "December 4, 2026"
UPDATED_ES = "4 de diciembre de 2026"
MAIL = "hola@mannyxgoat.com"

def page(slug, title_en, title_es, desc, body):
    return f'''<!DOCTYPE html>
<html lang="en" class="lang-en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en} · Manny X</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://mannyxgoat.com/{slug}">
<meta name="robots" content="index,follow">
<link rel="icon" href="/icon.png" type="image/png"><link rel="apple-touch-icon" href="/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800;900&display=swap" rel="stylesheet">
<style>
:root{{--ink:#070707;--line:#262626;--fg:#fff;--muted:#a3a3a3;--brand:#E3120B;--reef:#FF3B30;--display:"Montserrat","Arial Black",system-ui,sans-serif;--body:"Montserrat",system-ui,sans-serif}}
*{{box-sizing:border-box}}
html.lang-en [data-es],html.lang-es [data-en]{{display:none}}
body{{margin:0;background:var(--ink);color:var(--fg);font:400 16px/1.7 var(--body)}}
a{{color:var(--reef)}}
.wrap{{max-width:780px;margin:0 auto;padding:0 clamp(16px,4vw,32px)}}
header{{position:sticky;top:0;background:rgba(7,7,7,.92);border-bottom:1px solid var(--line)}}
header .wrap{{display:flex;align-items:center;gap:1rem;height:60px;max-width:1120px}}
.logo{{font:900 1.3rem/1 var(--display);text-decoration:none;color:#fff}}.logo b{{color:var(--brand);font-style:italic}}
.back{{margin-left:auto;font-weight:600;font-size:.9rem;color:#cfcfcf;text-decoration:none}}
.lang{{display:flex;border:1px solid var(--line);border-radius:999px;overflow:hidden}}
.lang button{{background:none;border:0;color:#cfcfcf;font:700 .78rem var(--body);padding:.45rem .7rem;cursor:pointer}}
.lang button[aria-pressed=true]{{background:var(--brand);color:#fff}}
main{{padding:40px 0 60px}}
h1{{font:900 clamp(2rem,5vw,3rem)/1.05 var(--display);margin:.2rem 0 .4rem}}
h2{{font:800 1.2rem/1.3 var(--display);margin:2rem 0 .4rem}}
.upd{{color:var(--muted);font-size:.9rem}}
li{{margin:.25rem 0}}
footer{{border-top:1px solid var(--line);padding:24px 0;color:var(--muted);font-size:.9rem}}
footer a{{color:#cfcfcf}}
</style>
</head>
<body>
<header><div class="wrap"><a class="logo" href="/">Manny <b>X</b></a>
<a class="back" href="/"><span data-en="">← Back to mannyxgoat.com</span><span data-es="">← Volver a mannyxgoat.com</span></a>
<div class="lang" role="group" aria-label="Language"><button id="b-en" aria-pressed="true">EN</button><button id="b-es" aria-pressed="false">ES</button></div></div></header>
<main><div class="wrap">
<h1><span data-en="">{title_en}</span><span data-es="">{title_es}</span></h1>
<p class="upd"><span data-en="">Last updated: {UPDATED_EN}</span><span data-es="">Última actualización: {UPDATED_ES}</span></p>
{body}
</div></main>
<footer><div class="wrap">© 2026 Manny X · Manny Lopez · <a href="mailto:{MAIL}">{MAIL}</a> · <a href="/privacy"><span data-en="">Privacy</span><span data-es="">Privacidad</span></a> · <a href="/terms"><span data-en="">Terms</span><span data-es="">Términos</span></a></div></footer>
<script>(function(){{var r=document.documentElement;function s(l){{r.classList.remove('lang-en','lang-es');r.classList.add('lang-'+l);r.lang=l;document.getElementById('b-en').setAttribute('aria-pressed',l==='en');document.getElementById('b-es').setAttribute('aria-pressed',l==='es');try{{localStorage.setItem('mx-lang',l)}}catch(e){{}}}}var v=null;try{{v=localStorage.getItem('mx-lang')}}catch(e){{}}s(v==='es'||(!v&&(navigator.language||'').toLowerCase().indexOf('es')===0)?'es':'en');document.getElementById('b-en').onclick=function(){{s('en')}};document.getElementById('b-es').onclick=function(){{s('es')}};}})();</script>
</body></html>
'''

def sec(h_en, h_es, en, es):
    return f'<h2><span data-en="">{h_en}</span><span data-es="">{h_es}</span></h2>\n<div data-en="">{en}</div><div data-es="">{es}</div>\n'

M = f'<a href="mailto:{MAIL}">{MAIL}</a>'

privacy = (
 sec("Who we are", "Quiénes somos",
  f"<p>mannyxgoat.com is the website of Manny Lopez, known as Manny X (“we”, “I”), based in New Jersey, USA. Questions about this policy: {M}.</p>",
  f"<p>mannyxgoat.com es la web de Manny Lopez, conocido como Manny X (“nosotros”, “yo”), con base en New Jersey, EE. UU. Preguntas sobre esta política: {M}.</p>")
 + sec("What we collect and why", "Qué recogemos y para qué",
  "<ul><li><b>Newsletter (X Crew):</b> if you sign up, your email address is stored by our email provider Kit (kit.com) so we can send you new episodes and news. You confirm by email and can unsubscribe from any email.</li>"
  "<li><b>Polls:</b> when you vote, we store the vote count and a one-way coded (hashed) version of your IP address for up to 7 days, only to stop duplicate votes. We cannot read your IP from it and it is deleted automatically.</li>"
  "<li><b>On your device:</b> your browser saves your language choice and whether you already voted (local storage). It never leaves your device.</li>"
  "<li><b>Emails you send us:</b> if you write to us, we keep the message to reply.</li></ul>"
  "<p>We do not sell your personal information and we do not use advertising trackers.</p>",
  "<ul><li><b>Newsletter (X Crew):</b> si te suscribes, tu correo se guarda en nuestro proveedor de email Kit (kit.com) para enviarte episodios nuevos y novedades. Lo confirmas por correo y puedes darte de baja desde cualquier email.</li>"
  "<li><b>Votaciones:</b> al votar guardamos el conteo de votos y una versión codificada en un solo sentido (hash) de tu dirección IP durante un máximo de 7 días, solo para evitar votos repetidos. No podemos leer tu IP a partir de ella y se borra sola.</li>"
  "<li><b>En tu dispositivo:</b> tu navegador guarda el idioma que eliges y si ya votaste (almacenamiento local). Nunca sale de tu dispositivo.</li>"
  "<li><b>Correos que nos envías:</b> si nos escribes, guardamos el mensaje para responderte.</li></ul>"
  "<p>No vendemos tu información personal ni usamos rastreadores publicitarios.</p>")
 + sec("Services that load on this site", "Servicios que se cargan en esta web",
  "<ul><li><b>Cloudflare</b> hosts the site and keeps basic security and traffic logs.</li>"
  "<li><b>Google Translate</b> loads only if you pick a language other than English or Spanish; Google then receives the page and may set a cookie.</li>"
  "<li><b>YouTube, Google Fonts and image hosts</b> (for example Shopify, Alibaba and brand sites) serve videos, fonts and pictures; like any website they receive your IP address when your browser loads them.</li>"
  "<li><b>Affiliate partners</b> (Amazon Associates, Awin, Expedia, DJI and others) may set cookies when you click their links, so they can credit the sale. See their own privacy policies.</li></ul>",
  "<ul><li><b>Cloudflare</b> aloja la web y guarda registros básicos de seguridad y tráfico.</li>"
  "<li><b>Google Translate</b> solo se carga si eliges un idioma distinto de inglés o español; Google recibe entonces la página y puede guardar una cookie.</li>"
  "<li><b>YouTube, Google Fonts y servidores de imágenes</b> (por ejemplo Shopify, Alibaba y webs de marcas) sirven videos, fuentes e imágenes; como cualquier web, reciben tu dirección IP cuando tu navegador los carga.</li>"
  "<li><b>Socios de afiliados</b> (Amazon Associates, Awin, Expedia, DJI y otros) pueden guardar cookies al hacer clic en sus enlaces, para acreditar la venta. Consulta sus propias políticas de privacidad.</li></ul>")
 + sec("The Manny X Store", "La tienda Manny X",
  "<p>Purchases in our online store are processed by Shopify. The store has its own privacy policy, shown in the store, covering orders, payment and shipping data.</p>",
  "<p>Las compras en nuestra tienda online las procesa Shopify. La tienda tiene su propia política de privacidad, visible en la tienda, para los datos de pedidos, pagos y envíos.</p>")
 + sec("Your choices and rights", "Tus opciones y derechos",
  f"<p>You can unsubscribe from the newsletter at any time with the link in every email. You can ask us to see, correct or delete your personal information by writing to {M}; we answer within 30 days. Depending on where you live (for example California or the EU) you may have additional rights, which we will honor.</p>",
  f"<p>Puedes darte de baja de la newsletter cuando quieras con el enlace de cada correo. Puedes pedirnos ver, corregir o borrar tu información personal escribiendo a {M}; respondemos en un máximo de 30 días. Según dónde vivas (por ejemplo California o la UE) puedes tener derechos adicionales, que respetaremos.</p>")
 + sec("Children", "Menores",
  "<p>This site is not directed to children under 13 and we do not knowingly collect their information. If you think a child gave us information, write to us and we will delete it.</p>",
  "<p>Esta web no está dirigida a menores de 13 años y no recogemos sus datos a sabiendas. Si crees que un menor nos dio información, escríbenos y la borraremos.</p>")
 + sec("Changes", "Cambios",
  "<p>If this policy changes, we will update the date at the top of this page.</p>",
  "<p>Si esta política cambia, actualizaremos la fecha al principio de esta página.</p>")
)

terms = (
 sec("Using this site", "Uso de esta web",
  "<p>By using mannyxgoat.com you agree to these terms. The site shares the projects, videos and opinions of Manny Lopez (Manny X).</p>",
  "<p>Al usar mannyxgoat.com aceptas estos términos. La web comparte los proyectos, videos y opiniones de Manny Lopez (Manny X).</p>")
 + sec("Content and copyright", "Contenido y derechos de autor",
  "<p>Videos, photos, text and logos on this site belong to Manny X unless stated otherwise. You can share links to them; please do not copy, re-upload or use them commercially without written permission. Brand names and logos of other companies belong to their owners.</p>",
  "<p>Los videos, fotos, textos y logos de esta web son de Manny X salvo que se indique lo contrario. Puedes compartir enlaces; no los copies, vuelvas a subir ni uses con fines comerciales sin permiso por escrito. Los nombres y logos de otras marcas pertenecen a sus dueños.</p>")
 + sec("Not professional advice", "No es asesoría profesional",
  "<p>Repairs, boating, fishing, travel and product content shows my own experience. It is not professional, mechanical, legal or safety advice. Check the rules, licenses and safety requirements where you are, and hire a qualified professional when needed. You do anything you see here at your own risk.</p>",
  "<p>El contenido sobre reparaciones, barcos, pesca, viajes y productos muestra mi propia experiencia. No es asesoría profesional, mecánica, legal ni de seguridad. Revisa las normas, licencias y requisitos de seguridad de tu zona y contrata a un profesional cualificado cuando haga falta. Lo que hagas a partir de lo que ves aquí es bajo tu propio riesgo.</p>")
 + sec("Affiliate links and sponsors", "Enlaces de afiliado y patrocinios",
  "<p>Some links are affiliate links: if you buy through them I may earn a commission, at no extra cost to you. As an Amazon Associate I earn from qualifying purchases. Paid sponsorships are always disclosed in the video or post. Prices and availability on other sites can change and are the seller’s responsibility.</p>",
  "<p>Algunos enlaces son de afiliado: si compras a través de ellos puedo ganar una comisión, sin costo extra para ti. Como Afiliado de Amazon, gano con las compras que califican. Los patrocinios pagados siempre se indican en el video o la publicación. Los precios y la disponibilidad en otras webs pueden cambiar y son responsabilidad del vendedor.</p>")
 + sec("Other websites", "Otras webs",
  "<p>Links to other websites are for convenience. We are not responsible for their content, products or policies.</p>",
  "<p>Los enlaces a otras webs son por comodidad. No somos responsables de su contenido, productos ni políticas.</p>")
 + sec("Polls and newsletter", "Votaciones y newsletter",
  "<p>Polls are for fun and help choose upcoming episodes; results are not binding. Please vote once and do not use automated tools. You can leave the newsletter at any time.</p>",
  "<p>Las votaciones son para divertirse y ayudan a elegir próximos episodios; los resultados no son vinculantes. Vota una vez y no uses herramientas automáticas. Puedes salir de la newsletter cuando quieras.</p>")
 + sec("Store purchases", "Compras en la tienda",
  "<p>Purchases in the Manny X Store are governed by the store’s own terms, shipping and refund policies, shown in the store.</p>",
  "<p>Las compras en la tienda Manny X se rigen por los términos, la política de envíos y la de devoluciones de la propia tienda, visibles en la tienda.</p>")
 + sec("Limitation of liability", "Limitación de responsabilidad",
  "<p>The site is provided “as is”. To the extent allowed by law, Manny X is not liable for any loss or damage arising from using this site or relying on its content.</p>",
  "<p>La web se ofrece “tal cual”. En la medida que permita la ley, Manny X no es responsable de pérdidas o daños derivados del uso de esta web o de confiar en su contenido.</p>")
 + sec("Law and contact", "Ley aplicable y contacto",
  f"<p>These terms are governed by the laws of the State of New Jersey, USA. We may update them; the date at the top shows the latest version. Contact: {M}.</p>",
  f"<p>Estos términos se rigen por las leyes del Estado de New Jersey, EE. UU. Podemos actualizarlos; la fecha de arriba indica la versión más reciente. Contacto: {M}.</p>")
)

open('privacy.html','w').write(page('privacy','Privacy Policy','Política de privacidad','How mannyxgoat.com handles your information: newsletter, polls, cookies and affiliate links.',privacy))
open('terms.html','w').write(page('terms','Terms of Use','Términos de uso','Terms of use for mannyxgoat.com: content, affiliate links, sponsors and store purchases.',terms))
print('ok')

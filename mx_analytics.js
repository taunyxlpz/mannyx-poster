(function(){
var GA='__GA_ID__',ON=GA.indexOf('G-')===0,L=document.documentElement;
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}window.gtag=gtag;
var EU=['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IS','IE','IT','LV','LI','LT','LU','MT','NL','NO','PL','PT','RO','SK','SI','ES','SE','GB','CH'];
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted',wait_for_update:500});
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:EU});
var saved=null;try{saved=localStorage.getItem('mx-consent')}catch(e){}
if(navigator.globalPrivacyControl&&!saved)saved='denied';
if(saved)gtag('consent','update',{analytics_storage:saved});
gtag('js',new Date());
if(ON)gtag('config',GA,{anonymize_ip:true});
function load(){if(!ON||window._mxga)return;window._mxga=1;var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.appendChild(s)}
addEventListener('load',function(){if(window.requestIdleCallback)requestIdleCallback(load,{timeout:3000});else setTimeout(load,1500)});
['pointerdown','keydown','scroll'].forEach(function(t){addEventListener(t,load,{once:true,passive:true})});
function ev(n,p){try{gtag('event',n,p||{})}catch(e){}}
window.mxEvent=ev;
/* consent banner (Europe time zones without a saved choice) + footer link for everyone */
function es(){return L.classList.contains('lang-es')}
function setC(v){try{localStorage.setItem('mx-consent',v)}catch(e){}gtag('consent','update',{analytics_storage:v});var b=document.getElementById('mx-cc');if(b)b.remove()}
function banner(){if(document.getElementById('mx-cc'))return;var d=document.createElement('div');d.id='mx-cc';d.setAttribute('role','dialog');d.setAttribute('aria-label','Cookies');
d.innerHTML='<p><span data-en>I use Google Analytics cookies to see which videos and projects you like. No ads, no selling your data.</span><span data-es>Uso cookies de Google Analytics para saber qué videos y proyectos te gustan. Sin anuncios y sin vender tus datos.</span> <a href="/privacy#cookies"><span data-en>Details</span><span data-es>Detalles</span></a></p><div><button type="button" data-v="denied"><span data-en>Reject</span><span data-es>Rechazar</span></button><button type="button" data-v="granted" class="ok"><span data-en>Accept</span><span data-es>Aceptar</span></button></div>';
d.addEventListener('click',function(e){var b=e.target.closest('button');if(b)setC(b.getAttribute('data-v'))});document.body.appendChild(d)}
window.mxCookieSettings=banner;
document.addEventListener('DOMContentLoaded',function(){
 var tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}
 if(!saved&&/^Europe\//.test(tz))banner();
 document.querySelectorAll('footer .wrap').forEach(function(f){var a=document.createElement('a');a.href='#cookies';a.className='mx-cc-link';a.innerHTML='<span data-en>Cookie settings</span><span data-es>Preferencias de cookies</span>';a.addEventListener('click',function(e){e.preventDefault();banner()});f.appendChild(document.createTextNode(' · '));f.appendChild(a)});
 var p=location.pathname.replace(/\/$/,'')||'/',PR={'/sea-ray':'001 Sea Ray','/auction-car':'002 Auction car','/brands':'003 VANTIDE & VULPAW','/episodes':'004 Episodes','/projects':'All projects'};
 if(PR[p])ev('project_view',{project_name:PR[p]});
 if(/[?&]subscribed=1/.test(location.search))ev('sign_up',{method:'x_crew_newsletter'});
 document.querySelectorAll('form[action*="kit.com"]').forEach(function(f){f.addEventListener('submit',function(){ev('generate_lead',{form_name:'x_crew_newsletter'})})});
});
document.addEventListener('click',function(e){var a=e.target.closest('a,button'),pr=e.target.closest('.prod');if(pr)ev('product_interaction',{action:'click',item_name:((pr.querySelector('h3,.name,b')||{}).innerText||'').slice(0,80),item_category:pr.getAttribute('data-cat')||''});if(!a)return;var h=a.href||'',t=((a.innerText||a.getAttribute('aria-label')||'').trim()).slice(0,80);
 if(a.id==='playBtn')ev('video_start_click',{video_title:'Latest uploads (playlist)',video_provider:'youtube'});
 if(/youtube\.com|youtu\.be/.test(h)){ev('youtube_click',{link_url:h,link_text:t});if(/watch\?v=|youtu\.be\//.test(h))ev('video_click',{link_url:h,video_title:t})}
 var m=h.match(/https?:\/\/(?:www\.)?(amazon\.com|amzn\.to|awin1\.com|click\.dji\.com|expedia\.com\/shop)/);
 if(m||/sponsored/.test(a.getAttribute('rel')||''))ev('affiliate_click',{link_url:h,merchant:m?m[1]:(a.hostname||''),link_text:t});
 if(/^mailto:/.test(h)||/media-kit\.pdf/.test(h)||a.closest('#work'))ev('collab_request',{method:/^mailto:/.test(h)?'email':/media-kit/.test(h)?'media_kit':'link',link_url:h});
 if(a.matches('.cats button'))ev('product_interaction',{action:'filter',item_category:a.getAttribute('data-c')||''});
},true);
})();

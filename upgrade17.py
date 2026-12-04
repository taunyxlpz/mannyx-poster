# v17 -> v18: Redodo AW8 code
s=open('v17.html').read()
C='<span class="code" style="display:inline-block;margin-top:.35rem;font:700 .8rem/1.2 var(--mono,monospace);color:var(--reef);letter-spacing:.04em"><span data-en="">Code AW8 · 8% off</span><span data-es="">Código AW8 · 8% de descuento</span></span>'
for t in ['<span data-es="">Baterías LiFePO4 para motores eléctricos, electrónicos y camping.</span></p>','<span data-es="">Energía LiFePO4 para el bote y el camping.</span></p>']:
    assert s.count(t)==1; s=s.replace(t,t+C)
open('v18.html','w').write(s); print('ok', s.count('AW8'))

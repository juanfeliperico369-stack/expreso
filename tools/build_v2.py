#!/usr/bin/env python3
"""Genera la VERSIÓN 2 de Expreso ("firma Noir") a partir del mismo index.html.

Mismo motor, mismos datos y mismas funciones: cambia la firma visual y el orden editorial.
Así las dos versiones nunca se desincronizan: cualquier mejora a index.html llega a la v2 al regenerarla.

Uso:  python3 tools/build_v2.py   →  versiones/v2/index.html
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
s = (ROOT / 'index.html').read_text(encoding='utf-8')

def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit(f'✘ build_v2: no encontré (x{n}): {a[:70]}')
    s = s.replace(a, b)

# 1) Identidad
rep('<title>Expreso · Café con Ganoderma en Colombia</title>', '<title>Expreso Noir · Café con Ganoderma</title>')
rep('<meta name="theme-color" content="#fffdf5">', '<meta name="theme-color" content="#14100d">')
fonts_old = re.search(r'https://fonts\.googleapis\.com/css2\?[^"]+', s).group(0)
s = s.replace(fonts_old, 'https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,600;1,9..144,300;1,9..144,400&family=Manrope:wght@400;500;600;700;800&display=swap')

# 2) Tema "noir" por defecto (los otros 4 siguen disponibles)
rep("if(['revista','cafe','bosque','contraste'].indexOf(t)<0){t=window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches?'cafe':'revista'}",
    "if(['noir','revista','cafe','bosque','contraste'].indexOf(t)<0){t='noir'}")
rep("const TEMAS = [['revista','Revista'], ['cafe','Café'], ['bosque','Bosque'], ['contraste','Contraste']];",
    "const TEMAS = [['noir','Noir'], ['revista','Revista'], ['cafe','Café'], ['bosque','Bosque'], ['contraste','Contraste']];")
s = s.replace("'expreso.tema'", "'expreso2.tema'")  # preferencia de tema separada de la v1

# 3) Orden editorial: la tienda primero, la explicación después
m1 = s.index('<!-- ===== SESIÓN 1: GANODERMA ===== -->'); m2 = s.index('<!-- ===== SESIÓN 2: CATÁLOGO ===== -->'); m3 = s.index('<!-- ===== SESIÓN 3: CIENCIA ===== -->')
s = s[:m1] + s[m2:m3] + s[m1:m2] + s[m3:]
for a, b in [('Sesión 2:', '01 · Tienda'), ('Sesión 1:', '02 · El hongo'), ('Sesión 3:', '03 · Evidencia'), ('Tu ritual</p>', '04 · Ritual</p>'),
             ('Sesión 4:', '05 · Oportunidad'), ('<p class="sh-n">Club</p>', '<p class="sh-n">06 · Comunidad</p>')]:
    rep(a if '</p>' in a else f'<p class="sh-n">{a}</p>', a.replace(a, b) if '</p>' in a else f'<p class="sh-n">{b}</p>')
rep('Te mostramos qué dice en la Sesión 3.', 'Te mostramos qué dice en el capítulo 03 · Evidencia.')
rep('En la Sesión 3 te mostramos', 'En el capítulo 03 · Evidencia te mostramos')

# 4) Firma visual Noir (se agrega al final del CSS: mismo HTML, otra piel)
noir = '''
/* =================== v2 · FIRMA NOIR =================== */
[data-theme=noir]{color-scheme:dark;--bg:#14100d;--paper:#1c1612;--paper2:#241c17;--card:#1b1511;--ink:#f2e8d8;--muted:#c2b19a;--brand:#d9b56b;--teal:#9cc3ad;--accent:#ee7a63;--band:#0d0a08;--bandInk:#d9b56b;--line:#4a3d33;--onBrand:#14100d;--imgbg:#efe6d6;--shadow:0 24px 60px rgba(0,0,0,.5);--glass:rgba(20,16,13,.86)}
:root{--fd:"Fraunces",Georgia,"Times New Roman",serif;--fs:"Manrope",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;--fserif:"Fraunces",Georgia,serif;--r:8px}
body{letter-spacing:.005em}
.band{letter-spacing:.5em;font-weight:600}
.logo b{font:italic 400 1.9rem/1 var(--fd);letter-spacing:0}
.nav{border-bottom-width:1px}
.links a,.tema-b,.btn,.chip{letter-spacing:.14em}
.btn,.chip,.tema-b,.search,.sel,.qty{border-width:1px}
.btn-a{box-shadow:0 8px 24px color-mix(in srgb,var(--brand) 30%,transparent)}
/* portada: dividida y tipográfica en vez de superpuesta */
.cover{padding-top:clamp(1.6rem,5vw,4rem)}
.cv-kick{font:600 .78rem/1.5 var(--fs);letter-spacing:.42em;color:var(--brand);text-wrap:balance}
.stage{display:flex;flex-direction:column;align-items:center;gap:.6rem}
.big{font:italic 300 clamp(3.4rem,15vw,8.6rem)/.92 var(--fd);letter-spacing:-.025em;text-transform:none;text-shadow:none;color:var(--ink)}
.big.l2{margin:0;color:var(--brand)}
.cv-q{margin:0;justify-self:auto;align-self:center;background:none;font:400 1.05rem/1.4 var(--fs);letter-spacing:.06em;color:var(--accent)}
.ph{order:4;margin:1.4rem 0 0;width:min(520px,100%);aspect-ratio:4/5;border-radius:4px}
.cv-sub{order:5;align-self:center;margin:-2.2rem 0 0;max-width:22ch;text-align:center;font:italic 400 clamp(1.15rem,3.4vw,1.6rem)/1.3 var(--fd);text-transform:none;color:var(--ink);background:var(--bg);padding:.7em 1.2em;box-shadow:none;border:1px solid var(--line)}
@media (min-width:900px){
 .stage{display:grid;grid-template-columns:1.05fr .95fr;grid-template-rows:auto auto auto 1fr;column-gap:3.5rem;align-items:start}
 .stage>*{grid-area:auto}
 .big{text-align:left;font-size:clamp(4.4rem,8.6vw,8.8rem)}
 .big.l1{grid-column:1;grid-row:1;margin-top:2rem}.big.l2{grid-column:1;grid-row:2}
 .cv-q{grid-column:1;grid-row:3;justify-self:start;margin-top:1rem}
 .cv-sub{grid-column:1;grid-row:4;justify-self:start;align-self:start;margin:1.4rem 0 0;text-align:left}
 .ph{grid-column:2;grid-row:1/span 4;margin:0;align-self:stretch;height:100%;aspect-ratio:auto;max-height:720px;width:100%}
 .cv-cta{justify-content:flex-start}
 .cover .wrap>.cv-kick{text-align:left;margin-left:0}
}
.ticker{background:var(--band);border-color:var(--line)}
.ticker div{font:italic 400 1.15rem/1 var(--fd);letter-spacing:.02em}
.stats,.stats div{border-color:var(--line)}
.stats b{font:300 clamp(2.2rem,5vw,3.2rem)/1 var(--fd)}
/* encabezados de capítulo: editorial, sin caja */
.sh{display:block;border:0;border-top:1px solid var(--line);padding:1.1rem 0 0;margin-bottom:2rem;width:100%}
.sh-n{font:700 .72rem/1.4 var(--fs);letter-spacing:.38em;color:var(--brand)}
.sh-t{font:300 clamp(2.1rem,6.4vw,4rem)/1.04 var(--fd);letter-spacing:-.015em;text-transform:none;margin-top:.35rem}
.kicker{font-family:var(--fd)}
.lead{font:400 clamp(1.08rem,2.2vw,1.3rem)/1.7 var(--fd)}
/* tarjetas y marcos: líneas finas */
.card,.fact,.evc,.opp div,.kit,.who,.obox,.how,.how li,.framed,.dash,.ritem,.faq details{border-width:1px!important}
.card{border-radius:10px}.card:hover{box-shadow:var(--shadow)}
.card-t,.mgrid h2{font:600 1.15rem/1.2 var(--fd);text-transform:none;letter-spacing:0}
.card-l::after{background:var(--brand)}
.precio{border-color:var(--line);border-radius:4px}
.fact h3,.evc h3,.kit h3,.caf h3,.art h3,.opp b,.who b,.dh h2,.ltxt h2,.tvc b{font-family:var(--fd);font-weight:400;letter-spacing:-.005em}
.art-n,.onum,.step::before{-webkit-text-stroke:1px var(--brand)}
.otitle{letter-spacing:.3em;font-family:var(--fs)}
.cban span{border-radius:2px;letter-spacing:.3em;font-family:var(--fs)}
.foot{background:var(--band);color:var(--ink);border-top:1px solid var(--line)}
.foot .big2{font:italic 300 clamp(3rem,12vw,7rem)/.9 var(--fd);color:var(--brand)}
.legal{border-top-color:var(--line)}
.promo{font-family:var(--fs)}
[data-theme=noir] .card-tag{color:var(--onBrand)}
[data-theme=noir] .card-tag.soon{background:var(--accent);color:var(--onBrand)}
[data-theme=noir] .lvl-limitada{color:#f3c56b}
[data-theme=noir] .promo{color:var(--onBrand)}
/* =================== fin firma Noir =================== */
'''
rep('</style>\n</head>', noir + '</style>\n</head>')
rep('Expreso es un distribuidor independiente de productos Gano Excel.', 'Expreso (edición Noir · v2) es un distribuidor independiente de productos Gano Excel.')
out = ROOT / 'versiones' / 'v2' / 'index.html'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(s, encoding='utf-8')
print(f'v2 generada: {out.relative_to(ROOT)} ({len(s.encode())//1024} KB)')

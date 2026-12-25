#!/usr/bin/env python3
"""Guarda la tienda Gano como UN solo HTML que funciona sin internet (fotos y fuentes incluidas).
Uso: python3 tools/archivar.py  ->  archivo/expreso-gano.html"""
import base64, pathlib, re, subprocess
R = pathlib.Path(__file__).resolve().parent.parent
s = (R/'index.html').read_text(encoding='utf-8')
get = lambda u: subprocess.run(['curl','-sSf','-A','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130.0 Safari/537.36',u],capture_output=True,check=True).stdout
url = re.search(r'https://fonts\.googleapis\.com/css2\?[^"]+', s).group(0).replace('&amp;','&')
css, cache = [], {}
for sub, blk in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})', get(url).decode(), re.S):
    if sub != 'latin': continue
    u = re.search(r'url\((https:[^)]+)\)', blk).group(1)
    cache.setdefault(u, base64.b64encode(get(u)).decode())
    css.append((blk, u))
# las fuentes variables repiten archivo por peso: se declara una vez con rango de pesos
out, vistos = [], {}
for blk, u in css: vistos.setdefault(u, []).append(blk)
for u, bs in vistos.items():
    w = [int(re.search(r'font-weight: (\d+)', b).group(1)) for b in bs]
    b = re.sub(r'font-weight: \d+', f'font-weight: {min(w)} {max(w)}' if len(w) > 1 else f'font-weight: {w[0]}', bs[0])
    out.append(b.replace(u, 'data:font/woff2;base64,' + cache[u]))
s = re.sub(r'<link rel="preconnect"[^>]*>\n?', '', s)
s = re.sub(r'<link href="https://fonts\.googleapis[^>]*id="gf">\n?', '', s)
s = re.sub(r'<noscript><link href="https://fonts[^<]*</noscript>\n?', '', s)
s = re.sub(r'<!-- DOMINIO:.*?<!-- /DOMINIO -->', '<meta name="robots" content="noindex">', s, flags=re.S)
s = s.replace('<style>', '<style>\n' + '\n'.join(out) + '\n', 1)
(R/'archivo').mkdir(exist_ok=True); (R/'archivo/expreso-gano.html').write_text(s, encoding='utf-8')
print(len(out), 'fuentes,', len(s)//1024, 'KB')

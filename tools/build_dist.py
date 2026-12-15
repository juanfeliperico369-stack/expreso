#!/usr/bin/env python3
"""Arma la carpeta dist/ con SOLO lo que debe ser público (la web y sus imágenes).
Los documentos internos (BITACORA, GUIA, PLAN, docs/, tools/) nunca se publican.

Uso:  python3 tools/build_dist.py   →  luego publica dist/ (Cloudflare Pages: carpeta de salida "dist")
"""
import pathlib, shutil

import sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
# Uso opcional: python3 tools/build_dist.py versiones/v2/index.html dist-v2   (otra versión, misma seguridad)
HTML_SRC = (ROOT / sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'index.html'
DIST = ROOT / (sys.argv[2] if len(sys.argv) > 2 else 'dist')
shutil.rmtree(DIST, ignore_errors=True)
(DIST / 'assets').mkdir(parents=True)
shutil.copy2(HTML_SRC, DIST / 'index.html')
for f in ['_headers', 'robots.txt', 'sitemap.xml']:  # nada más sale a internet
    if (ROOT / f).exists(): shutil.copy2(ROOT / f, DIST / f)
if (ROOT / 'assets' / 'og.jpg').exists(): shutil.copy2(ROOT / 'assets' / 'og.jpg', DIST / 'assets' / 'og.jpg')
if (ROOT / 'assets' / 'catalogo').exists(): shutil.copytree(ROOT / 'assets' / 'catalogo', DIST / 'assets' / 'catalogo')
# ---- CSP estricta: solo se ejecutan los scripts inline de index.html (por huella sha256) y los que ellos carguen ----
import base64, hashlib, re
html = (DIST / 'index.html').read_text(encoding='utf-8')
hashes = []
for attrs, body in re.findall(r'<script([^>]*)>(.*?)</script>', html, re.S):
    if 'src=' in attrs or re.search(r'type="application/(ld\+)?json"', attrs): continue  # bloques de datos no se ejecutan
    hashes.append("'sha256-" + base64.b64encode(hashlib.sha256(body.encode('utf-8')).digest()).decode() + "'")
if re.search(r'\son[a-z]+="', html): raise SystemExit('✘ index.html tiene manejadores inline (onclick=…): la CSP los bloquearía')
ga = 'https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com'
csp = '; '.join([
    "default-src 'self'",
    "script-src " + ' '.join(hashes) + " 'strict-dynamic' https:",
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
    "font-src https://fonts.gstatic.com",
    f"img-src 'self' data: blob: https://www.facebook.com {ga}",
    f"connect-src 'self' https://www.facebook.com https://connect.facebook.net {ga}",
    "frame-src 'none'", "object-src 'none'", "base-uri 'none'", "form-action 'none'", "frame-ancestors 'none'",
    "upgrade-insecure-requests"])
h = (DIST / '_headers').read_text(encoding='utf-8')
if 'CSP_GENERADA_EN_BUILD' not in h: raise SystemExit('✘ _headers sin el marcador CSP_GENERADA_EN_BUILD')
(DIST / '_headers').write_text(h.replace('CSP_GENERADA_EN_BUILD', csp), encoding='utf-8')
print(f'CSP: {len(hashes)} scripts permitidos por huella')
archivos = [p for p in DIST.rglob('*') if p.is_file()]
print(f'dist/ listo: {len(archivos)} archivos, {sum(p.stat().st_size for p in archivos)//1024} KB')

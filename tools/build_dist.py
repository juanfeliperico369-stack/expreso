#!/usr/bin/env python3
"""Arma la carpeta dist/ con SOLO lo que debe ser público (la web y sus imágenes).
Los documentos internos (BITACORA, GUIA, PLAN, docs/, tools/) nunca se publican.

Uso:  python3 tools/build_dist.py   →  luego publica dist/ (Cloudflare Pages: carpeta de salida "dist")
"""
import pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
shutil.rmtree(DIST, ignore_errors=True)
(DIST / 'assets').mkdir(parents=True)
for f in ['index.html', '_headers', 'robots.txt', 'sitemap.xml']:
    if (ROOT / f).exists(): shutil.copy2(ROOT / f, DIST / f)
if (ROOT / 'assets' / 'og.jpg').exists(): shutil.copy2(ROOT / 'assets' / 'og.jpg', DIST / 'assets' / 'og.jpg')
if (ROOT / 'assets' / 'catalogo').exists(): shutil.copytree(ROOT / 'assets' / 'catalogo', DIST / 'assets' / 'catalogo')
archivos = [p for p in DIST.rglob('*') if p.is_file()]
print(f'dist/ listo: {len(archivos)} archivos, {sum(p.stat().st_size for p in archivos)//1024} KB')

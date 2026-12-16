# Expreso

> **Estado:** en pausa, archivado en buen estado (diciembre de 2026). Ver [`docs/BIBLIA-DEL-PROYECTO.md`](docs/BIBLIA-DEL-PROYECTO.md).

🌐 **En línea:** https://expreso.juanfeliperico123.workers.dev/

Tienda web de café y productos con Ganoderma lucidum (Gano Excel) para Colombia. Todo está en **un solo archivo HTML**.

- **Web:** `index.html`. Ábrelo en el navegador o publícalo en Cloudflare Pages o Netlify (GitHub Pages no permite tiendas).
- **Plan de uso y del negocio (empieza aquí):** [`PLAN-DE-ACCION.md`](PLAN-DE-ACCION.md)
- **Contexto, decisiones y pendientes:** [`BITACORA.md`](BITACORA.md). **Léelo primero.**
- **Estrategia del negocio:** [`GUIA-NEGOCIO.md`](GUIA-NEGOCIO.md)
- **Evidencia científica:** [`docs/EVIDENCIA.md`](docs/EVIDENCIA.md)

```bash
python3 tools/admin.py listar   # cambios del día a día: whatsapp, precio, agotado, promo, envío, ga4, pixel…
python3 tools/inline_imgs.py   # vuelve a incrustar las fotos de assets/img
python3 tools/set_domain.py https://tu-dominio.com   # al publicar: SEO + robots + sitemap
node tools/test_site.js        # pruebas automáticas (Playwright)
```

## Versiones
| Versión | Qué es | Cómo obtenerla |
|---|---|---|
| v1.1 original | La que estuvo en línea (commit `6929cee`) | `git archive 6929cee` + `python3 tools/build_dist.py` |
| v1.2 | Original + seguridad estricta (CSP) | `python3 tools/build_dist.py` → `dist/` |
| v2.0 "Noir" | Otra firma visual, mismo motor | `python3 tools/build_v2.py` → `versiones/v2/index.html` |

## Documentos
[Biblia](docs/BIBLIA-DEL-PROYECTO.md) · [Plan de acción](PLAN-DE-ACCION.md) · [Guía de negocio](GUIA-NEGOCIO.md) · [Propiedad intelectual](docs/PROPIEDAD-INTELECTUAL.md) · [Futuro y mercado](docs/FUTURO-Y-MERCADO.md) · [Siguiente proyecto](docs/SIGUIENTE-PROYECTO.md) · [Idea de ropa](docs/IDEA-ROPA-POD.md) · [Prompt próximo chat](docs/PROMPT-PROXIMO-CHAT.md) · [Evidencia](docs/EVIDENCIA.md) · [Guiones](docs/GUIONES-VIDEOS.md) · [Plantillas WhatsApp](docs/WHATSAPP-PLANTILLAS.md) · [Seguridad](SECURITY.md) · [Bitácora](BITACORA.md)

© 2026 · Todos los derechos reservados (ver [LICENSE](LICENSE) y [NOTICE](NOTICE.md)).

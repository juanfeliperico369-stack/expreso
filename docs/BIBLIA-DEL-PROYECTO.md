# Biblia del proyecto · EXPRESO

> **Estado:** en pausa (archivado, en buen estado), 15-dic-2026. La web está en línea y completa. El proyecto se detuvo por decisión del dueño cuando Gano Excel lanzó su propia tienda online (ver §10).
> Esta biblia es la fuente única de verdad del proyecto: qué es, cómo se ve, cómo funciona, qué se decidió y por qué. Para el día a día, ver `BITACORA.md`.

---

## 1. Esencia
- **Nombre:** Expreso.
- **Qué es:** una tienda online colombiana de café y productos con *Ganoderma lucidum* (reishi), de la marca Gano Excel, contada como una **revista**: educa primero y vende después.
- **Promesa:** "La salud y el café no pasan de moda. Nosotros solo te los contamos claro."
- **Diferencial:** honestidad con evidencia. Mientras el mercado promete curas, Expreso explica qué dice la ciencia (PubMed, Cochrane, EFSA), con fuente y nivel de evidencia.
- **Modelo:**
  1. Reventa con pedido por WhatsApp.
  2. Comunidad y referidos.
  3. Opcional: la red de Gano Excel (ver `PLAN-DE-ACCION.md`).
- **Público:** adultos de 25 a 60 años en Colombia que toman café a diario, curiosos del bienestar, desconfiados de las promesas exageradas, y que compran desde el celular.

## 2. Voz y tono
- **Directa, cálida y sin humo.** Frases cortas, segunda persona ("tú").
- **Prohibido:** "cura", "previene", "trata", promesas de ingresos y testimonios inventados.
- **Recursos editoriales:** "Sesión 1, 2, 3…", "¿Sabías…?", "Mito o realidad".
- **Fórmula para hablar de salud:** composición + uso + "lo que dice la investigación" + fuente.

## 3. Identidad visual
### 3.1 Inspiración
- La revista escolar del dueño ("Evolución Musical"): titulares altos y angostos en azul petróleo, bandas teal y crema, páginas amarillo pálido, cajas con marco negro y letras muy espaciadas, una sección gris con texto en contorno y número gigante, y marcos punteados.
- Su juego en HTML ("INDUSTRY ART"): temas de color intercambiables y botones táctiles de 44 px.

### 3.2 Firma v1 "Revista" (original)

| Token | Revista | Café | Bosque | Contraste |
|---|---|---|---|---|
| `--bg` | #fffdf5 | #15100c | #0e2418 | #000 |
| `--paper` | #fbe8a8 | #221a12 | #143322 | #000 |
| `--brand` | #134a72 | #e6b866 | #ead9b5 | #ffe600 |
| `--teal` | #0f7470 | #8fd3c1 | #d0a985 | #5ff3ff |
| `--accent` | #b23424 | #ff8a6b | #f39a74 | #ff8f8f |

- **Fuentes:** Bebas Neue (titulares), Montserrat (texto y etiquetas espaciadas), Libre Baskerville (entradillas e itálica roja).
- **Piezas firma:**
  - portada con titular gigante superpuesto a la foto;
  - caja "SESIÓN N:" con marco;
  - texto en contorno con número gigante;
  - cinta animada;
  - tarjetas con una esquina recortada.

### 3.3 Firma v2 "Noir" (`versiones/v2/`)
- **Paleta:** espresso #14100d, crema #f2e8d8, latón #d9b56b, salvia #9cc3ad y rojo reishi #ee7a63.
- **Fuentes:** Fraunces (serif editorial en itálica) y Manrope.
- **Portada dividida:** el título a la izquierda y la foto a la derecha, sin superposición.
- **Capítulos numerados** ("01 · Tienda") con líneas finas en vez de cajas.
- **La tienda va primero**, antes de la explicación.
- Se genera desde el mismo `index.html` con `tools/build_v2.py`, así que comparte motor, datos y pruebas.

## 4. Mapa de la experiencia (v1)
1. **Portada:** titular "GANODERMA & CAFÉ", llamados a la acción, cinta y datos de la compañía.
2. **Sesión 1 · ¿Qué es el Ganoderma?:** explicación y 4 datos clave.
3. **Sesión 2 · Catálogo:**
   - recomendador "¿Cuál es para ti?";
   - 4 combos;
   - banners, filtros y buscador con sinónimos;
   - 21 productos (18 a la venta y 3 de dropshipping en "Próximamente").
   - Cada producto tiene su ficha con enlace propio `#p-<id>`.
4. **Sesión 3 · Ciencia:**
   - 10 hallazgos con nivel de evidencia;
   - el juego "¿Mito o realidad?" (6 preguntas);
   - avisos de seguridad y enlaces a PubMed, Cochrane y ClinicalTrials.gov.
5. **Ritual:**
   - preparación en 3 pasos;
   - calculadora de cafeína (EFSA);
   - Expreso TV;
   - Revista con 3 artículos.
6. **Sesión 4 · Oportunidad:** la red de Gano Excel explicada sin promesas.
7. **Club:** "Te atiende", formulario, enlace de referido y preguntas frecuentes.
8. **Pie:** avisos legales, política de datos, retracto, preferencias de cookies y selector de tema.
9. **Elementos fijos:** botón de WhatsApp, barra "Ver pedido", carrito, franja de promo y banner de cookies.

## 5. Arquitectura
- **Un solo `index.html`** (~600 KB): HTML, CSS y JS sin dependencias. Las imágenes van en WebP base64, en un bloque JSON al final.
- **Datos editables al inicio del script:** `CONFIG`, `PROVEEDORES`, `CATS`, `PRODUCTOS`, `CIENCIA`, `MITOS`, `SEGURIDAD`, `KITS`, `SINONIMOS`, `RECO`, `VIDEOS`, `FAQ` y `CAFEINA`.
- **Estado en el navegador** (`localStorage`, con try/catch):
  - `expreso.cart`, `expreso.ultimo` y `expreso.cliente`;
  - `expreso.tema`, `expreso.origen` y `expreso.visto`;
  - `expreso.cookies` y `expreso.vend`.
- **Sin servidor:** los pedidos y formularios abren WhatsApp (`wa.me`) con el mensaje armado, que incluye SKU, origen UTM, referido y frecuencia.
- **Acceso para herramientas y pruebas:** `window.EXPRESO`, con `CONFIG`, `PRODUCTOS`, `KITS`, `consentimiento` y `rerender()`.
- **Herramientas** (`tools/`):

| Herramienta | Qué hace |
|---|---|
| `admin.py` | Cambios del día a día: WhatsApp, precio, agotado, promo, envío, analítica, redes, vendedor y la lista de lanzamiento (`estado`) |
| `set_domain.py` | Configura el SEO del dominio y regenera los catálogos |
| `export_catalog.py` | Catálogos para Meta y marketplaces, con fotos de 800×800 |
| `inline_imgs.py` | Mete las fotos dentro del HTML |
| `build_dist.py` | Arma la carpeta pública y calcula la CSP |
| `build_v2.py` | Genera la versión 2 |
| `test_site.js` | 88 verificaciones con Playwright y axe-core |

## 6. Catálogo (precios sugeridos, noviembre de 2026)

| Categoría | Productos |
|---|---|
| Bebidas | Tinto Clásico $147.900 · Gano Café 3 en 1 $147.900 · Latte Rico $156.900 · Mocha Rico $156.900 · Gano Schokolade $166.500 · Shoko Rico $166.500 · Oleaf Rooibos $156.900 · Gano C'Real Spirulina $156.900 |
| Suplementos | Cápsulas de Ganoderma $332.500 · Cápsulas Excellium $332.500 · CordyGold $424.500 · Reskine Colágeno $276.900 |
| Cuidado personal | Gano Soap $96.900 · Gano Transparent Soap $101.500 · Gano Fresh $96.900 · Shampoo, Acondicionador y Exfoliante Piel&Brillo $96.900 c/u |
| Accesorios | Prensa francesa · Termo Expreso · Taza doble pared (dropshipping, "Próximamente") |

## 7. Conversión y medición
- **Para vender más:** recomendador, combos, "Repetir mi último pedido", pedido mensual, recordatorio de carrito, promos con vencimiento y barra de envío gratis.
- **Para medir sin herramientas externas:** el mensaje del pedido trae SKU, "Origen" (UTM) y "Recomendado por" (referido).
- **Con consentimiento de cookies:** GA4 y Meta Pixel con 5 eventos de comercio.

## 8. Legal y ética
- Suplementos dietarios con aviso INVIMA y lenguaje sin promesas terapéuticas (Decreto 3249 de 2006).
- Ley 1480 de 2011 (retracto y garantías), Ley 1581 de 2012 (datos), Ley 1700 de 2013 (multinivel).
- Aviso de distribuidor independiente: "Expreso no es Gano Excel S.A.".
- Materiales de terceros y propiedad intelectual: `NOTICE.md` y `docs/PROPIEDAD-INTELECTUAL.md`.

## 9. Seguridad
CSP estricta con huellas sha256, cabeceras endurecidas, sin servidor, sin datos personales guardados y una prueba de XSS simulado. Detalle en `SECURITY.md`.

## 10. Historia y versiones

| Versión | Fecha | Hito |
|---|---|---|
| v0.1–v0.5 | 5-nov-2026 | Portada revista, catálogo, carrito por WhatsApp, ciencia verificada, dropshipping, recomendador, referidos, kit de publicación |
| v0.6–v0.9 | 10-nov-2026 | Accesibilidad (axe), combos, buscador, calculadora de cafeína, recompra, exportador de catálogo, agotados y promos |
| v1.0–v1.1 | 10-nov-2026 | Analítica con consentimiento, `admin.py`, "Te atiende" y plan del negocio |
| **v1.1 original** | 16-nov-2026 | **En línea** en `expreso.juanfeliperico123.workers.dev` (commit `6929cee`) |
| **v1.2** | 15-dic-2026 | CSP estricta, cabeceras, LICENSE, NOTICE, SECURITY, documentación final |
| **v2.0 Noir** | 15-dic-2026 | Segunda firma visual desde el mismo motor |

**Por qué se pausó:** Gano Excel lanzó su propia tienda online. Eso vuelve muy difícil competir como revendedor en precio y en confianza de marca. Las opciones para una segunda vida están en `docs/FUTURO-Y-MERCADO.md`.

## 11. Lecciones aprendidas
1. **Un canal propio de la marca puede borrar a un revendedor de la noche a la mañana.** Antes de construir sobre la marca de otro, pide su política por escrito.
2. **La honestidad con evidencia es un diferencial real**, y además protege las cuentas de anuncios.
3. **Un solo HTML bien hecho llega muy lejos:** tienda completa, segura, medible y probada, por $0 de hosting.
4. **Lo que más frenó el proyecto no fue el código sino los pasos manuales** (token de Cloudflare, número de WhatsApp, permisos de fotos). La próxima vez hay que resolverlos el primer día.
5. **La recompra vale más que la pauta:** con un CAC de unos $92.000, los anuncios en frío casi no dejan utilidad (simulación en `FUTURO-Y-MERCADO.md`).

# Propiedad intelectual · Expreso

> Guía práctica, no asesoría legal. Para un conflicto real, consulta a un abogado de propiedad intelectual. Normas: Decisión Andina 351 de 1993 (derecho de autor), Ley 23 de 1982, Decisión Andina 486 de 2000 (propiedad industrial) y Código Penal colombiano, arts. 270 a 272.

## 1. Qué es tuyo y qué no

| Elemento | ¿Es tuyo? | Cómo se protege |
|---|---|---|
| Código de la web y de las herramientas (`index.html`, `tools/`, `versiones/v2`) | **Sí**, como obra creada bajo tu dirección (ver §5 sobre la IA) | Derecho de autor como "soporte lógico" (software, Decisión 351, art. 23) |
| Textos de la web, guía, plan, biblia, guiones y plantillas | **Sí** | Derecho de autor (obra literaria) |
| Diseño, estructura, selección y orden de los contenidos | **Sí** | Derecho de autor, como parte de la obra |
| La estética de origen: tu revista "Evolución Musical" y tu juego "INDUSTRY ART" | **Sí** (obras previas tuyas) | Derecho de autor, cada una por separado |
| Marcas y fotos de Gano Excel, y fotos del catálogo "Visión Continental" | **No** | Son de sus dueños; ver `NOTICE.md` |
| Fuentes tipográficas | **No** | Licencia OFL: puedes usarlas, no reclamarlas |
| Resúmenes de estudios científicos | Tu redacción sí; los datos no | Derecho de cita |

**El derecho de autor nace al crear la obra; no necesitas registro para tenerlo.** El registro sirve como **prueba** fuerte de fecha y autoría.

## 2. Registro de derecho de autor (recomendado, gratis)
La **Dirección Nacional de Derecho de Autor (DNDA)** registra obras en línea de forma **voluntaria y gratuita**. Toma de 1 a 5 días hábiles y emite el "Certificado de Registro de Soporte Lógico – Software". Verifica la dirección actual del portal en la web oficial de la DNDA: hay fuentes que citan `derechosdeautor.gov.co` y otras `registroenlinea.gov.co`.

**Qué registrar (3 solicitudes):**
1. **Software "Expreso"**:
   - Archivos: `index.html`, `tools/` y `versiones/v2/index.html`.
   - En "descripción" pon una síntesis de `docs/BIBLIA-DEL-PROYECTO.md` §5.
   - Usa como respaldo el zip de `expreso-v1.2-segura-web.zip` y el código fuente.
2. **Obra literaria: "Expreso, guía y plan de negocio"**: `GUIA-NEGOCIO.md`, `PLAN-DE-ACCION.md` y `docs/BIBLIA-DEL-PROYECTO.md`.
3. **Obra literaria: "Guiones Expreso, serie 01"**: `docs/GUIONES-VIDEOS.md`.

**Qué necesitas:** una cuenta en el portal, tu cédula, el título de la obra, la fecha de creación (5-nov-2026 para la v0.1), si está publicada o no (sí: en línea desde el 16-nov-2026) y los archivos.

## 3. Marca
- **"Expreso" es muy difícil de registrar para café**, porque es descriptivo ("expreso" = espresso). La Decisión 486, art. 135, prohíbe registrar signos descriptivos o genéricos. En clase 35 (comercio en línea) también sería débil.
- **Si relanzas**, usa un nombre inventado y distintivo, y regístralo en la **Superintendencia de Industria y Comercio (SIC)**: clase 30 para café, 35 para tienda y 5 para suplementos. Revisa las tarifas vigentes en sic.gov.co y haz antes la búsqueda de antecedentes, que es gratis.
- Mientras tanto, usar "Expreso" no es ilegal, pero **no te da exclusividad**.

## 4. Patentes: evaluación honesta
**Conclusión: el proyecto no tiene nada patentable.** No es falta de mérito; así funciona la ley:
- La Decisión 486, art. 15, dice que **no son invenciones** los programas de ordenador como tales, los métodos para actividades económico-comerciales ni las formas de presentar información.
- **Funciones como el pedido por WhatsApp con SKU, la CSP con huellas, el recomendador o la calculadora** son software, métodos de negocio o presentación de información. Además, ya existen técnicas parecidas, así que tampoco son "nuevas" en el sentido de patentes.
- **Sí te sirve:**
  - el **derecho de autor**, para el código y los textos;
  - el **secreto empresarial**, para estrategia y precios: solo si los mantienes privados (ver §7);
  - una **marca distintiva**, en un relanzamiento.

## 5. Sobre la ayuda de la IA
- El código y gran parte de los textos se escribieron con un asistente de IA (Claude), bajo tu dirección.
- **Tu aporte** fue la idea, el concepto de "revista que vende con honestidad", las referencias estéticas (obras tuyas), la selección, las decisiones, los requisitos y la revisión.
- Las condiciones de uso de Anthropic, en su versión de consumidor, ceden al usuario los derechos que pudiera tener sobre los resultados. Verifica la versión vigente.
- **El criterio general del derecho de autor exige autoría humana.** Por eso:
  - al registrar, describe tu aporte creativo (concepto, dirección, selección y disposición);
  - di con transparencia que usaste herramientas de IA;
  - guarda las pruebas de tu proceso (§6).
- La protección es más fuerte sobre lo que tú creaste o decidiste, y más débil sobre fragmentos genéricos. Ante una disputa real, consulta a un abogado.

## 6. Pruebas de autoría que ya tienes
1. **Historial de Git en GitHub**: cada cambio tiene fecha, hora y huella. Repo `juanfeliperico369-stack/expreso`, rama `ccr-86135d3b-7omnh7`. La v1.1 original es el commit `6929cee` y la v1.2 está documentada en `BITACORA.md`.
2. **Huellas SHA-256** de los archivos clave en `docs/HUELLAS-v1.2.txt`. Si alguien copia tu obra, comparas huellas y fechas.
3. **La web publicada** desde el 16-nov-2026 en `expreso.juanfeliperico123.workers.dev`.
4. **Esta conversación con la IA**: descárgala o guárdala, porque muestra tu dirección creativa paso a paso.
5. **Tus obras previas** (la revista y el juego) con sus fechas.
6. El **certificado de la DNDA**, cuando registres.

## 7. Repositorio público vs. privado
- Hoy el repositorio es **público**: cualquiera puede leer la estrategia, la guía y el plan.
- **No hay secretos** (claves ni datos de clientes): se revisó todo el historial.
- **Público:** sirve como portafolio y deja fechas visibles, pero no hay secreto empresarial.
- **Privado:** protege la estrategia; las fechas de Git se mantienen.
- **Recomendación:** si vas a relanzar, hazlo **privado** (GitHub → Settings → General → Danger Zone → Change visibility). Si es solo portafolio, déjalo público: la licencia (`LICENSE`) ya prohíbe copiar.

## 8. Cómo reclamar si te copian (paso a paso)
1. **Documenta:** capturas con fecha, URL, una copia del sitio infractor y la comparación con tus huellas y commits.
2. **Pide el retiro en la plataforma** (es lo más rápido):

| Plataforma | Canal |
|---|---|
| GitHub | Formulario DMCA |
| Cloudflare | Reporte de abuso por copyright |
| Meta / Instagram / TikTok / YouTube | Formularios de propiedad intelectual |
| Google | Retiro de resultados (DMCA) |

3. **Envía una carta de cese y desista** (modelo B) al infractor.
4. **Si no cede:**
   - conciliación;
   - demanda ante la **DNDA**, que tiene funciones jurisdiccionales en derecho de autor (Código General del Proceso, art. 24), o ante un juez civil;
   - en casos graves, **denuncia penal** ante la Fiscalía (Código Penal, arts. 270 a 272).
5. **Contrata a un abogado** si hay dinero o reputación en juego.

---

## Modelo A · Declaración de autoría

> Yo, **[NOMBRE COMPLETO]**, identificado con cédula **[NÚMERO]**, declaro que soy el autor y titular de los derechos patrimoniales de la obra **"Expreso"**, compuesta por el software de la tienda web (código HTML, CSS y JavaScript y sus herramientas), sus textos, su diseño y su documentación. La obra fue creada entre el 5 de noviembre y el 15 de diciembre de 2026 bajo mi dirección creativa, con apoyo de herramientas de inteligencia artificial, y su historial está en el repositorio `github.com/juanfeliperico369-stack/expreso`. Se excluyen los materiales de terceros listados en `NOTICE.md`.
>
> Ciudad y fecha: ________ Firma: ________

## Modelo B · Carta de cese y desista

> Señor(a) **[INFRACTOR]**:
> Soy el titular de los derechos de autor sobre la obra "Expreso" (tienda web, textos y diseño), creada en noviembre de 2026 y publicada en `expreso.juanfeliperico123.workers.dev`. Constato que en **[URL]** se reproduce o adapta sin mi autorización **[QUÉ COPIARON]**, lo que vulnera la Decisión Andina 351 de 1993 y la Ley 23 de 1982. Le solicito retirar ese contenido en un plazo de **5 días hábiles**. De lo contrario, acudiré a las plataformas, a la Dirección Nacional de Derecho de Autor y a las autoridades competentes. Adjunto pruebas de autoría (historial con fechas y huellas SHA-256).
>
> **[NOMBRE] · [CONTACTO] · [FECHA]**

## Modelo C · Aviso de retiro (para formularios de plataformas)

> Soy el titular de los derechos de autor de "Expreso". El contenido en **[URL INFRACTORA]** copia mi obra original, publicada en **[URL ORIGINAL]** el **[FECHA]**. Pruebas: **[ENLACE AL COMMIT / CAPTURAS]**. Declaro de buena fe que el uso no está autorizado por mí, por mi representante ni por la ley, y que la información es exacta. Firma: **[NOMBRE]**.

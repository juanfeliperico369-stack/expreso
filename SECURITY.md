# Seguridad · Expreso

## Qué protege la web
- **CSP estricta**: solo se ejecutan los 2 scripts propios de `index.html`, autorizados por su huella sha256, y lo que ellos carguen (`'strict-dynamic'`). Están bloqueados los manejadores inline, `<object>`, el uso en iframes de otros sitios, `<base>` y el envío de formularios. Las huellas las calcula `tools/build_dist.py` en cada compilación.
- **Cabeceras**: HSTS, nosniff, `X-Frame-Options: DENY`, Referrer-Policy, Permissions-Policy (sin cámara, micrófono, ubicación ni pagos) y COOP.
- **Sin servidor ni base de datos**: no se guardan datos personales. El carrito y las preferencias viven en el navegador del visitante, y los pedidos se envían por WhatsApp solo si el cliente toca "Enviar".
- **Datos de terceros**: Google Analytics y el Meta Pixel solo se cargan después de que el visitante acepta las cookies (Ley 1581 de 2012).
- **Entradas**: todo texto que viene de la URL (`?ref`, `?utm_*`) se limpia con `limpio()`, el HTML dinámico pasa por `esc()` y los datos de `localStorage` se validan antes de usarlos.
- **Publicación**: solo se publica `dist/`, con la web y sus imágenes. La bitácora, la guía, el plan, `docs/` y `tools/` nunca salen a internet. Esto está verificado en vivo: esas rutas responden 404.

## Reglas para quien continúe
1. **Nunca** subas al repositorio tokens, claves, contraseñas ni datos de clientes. Los tokens de Cloudflare se guardan como secretos del entorno, no en archivos.
2. Si agregas un `<script>` inline, vuelve a correr `python3 tools/build_dist.py`, porque la CSP depende de la huella. No uses `onclick=""` ni otros manejadores inline: usa `addEventListener`.
3. Todo texto que venga del usuario o de la URL se inserta con `textContent` o pasa por `esc()`.
4. Antes de publicar, `node tools/test_site.js` debe terminar en verde. Incluye una prueba de XSS simulado y la de la CSP real.

## Reportar un problema
Escribe al titular por su perfil de GitHub. No abras un issue público con los detalles de una vulnerabilidad.

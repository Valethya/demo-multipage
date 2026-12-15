# Intersticio

Demo estática en Astro 5 y CSS nativo para Atmósfera Studio. URL prevista `https://demo.atmosferastudio.cl/intersticio/`. Se mantiene `noindex, nofollow`.

## Desarrollo local

Con Node 24, ejecutar `npm ci` y `npm run dev`. Abrir `/intersticio/`. Para verificar la distribución ejecutar `npm run check`, `npm run build` y `npx wrangler dev --local --port 8787`. Usar un directorio de compilación limpio, especialmente al cambiar desde la configuración anterior.

Astro usa `base` para generar URL y `outDir` para escribir las páginas en `dist/intersticio/`. Cada página tiene su propio `index.html`. Usar `import.meta.env.BASE_URL` (incluye barra final) más una ruta sin barra inicial para enlaces y recursos de public. Astro resuelve las importaciones de CSS y scripts. Las fotos siguen pendientes.

## Cloudflare Workers Static Assets

- Wrangler sirve `dist` conservando el prefijo de la petición. Verificar que solo contenga `intersticio/`. Se fuerzan barras finales para HTML, sin fallback SPA.
- Antes de publicar, confirmar que el nombre de Worker `intersticio` esté libre o reservado para esta demo, que la zona sea `atmosferastudio.cl`, que el DNS de demo esté proxied y que la ruta no tenga conflictos. Revisar también cualquier automatización de despliegue vinculada al repositorio.
- Usar solo la Worker Route `demo.atmosferastudio.cl/intersticio/*`. No asociar el host como Custom Domain ni reemplazar el Worker del índice. Workers.dev y las vistas previas públicas están desactivados en la configuración.
- La petición sin barra queda fuera de esa ruta. Configurar en la zona una Single Redirect con expresión `(http.host eq "demo.atmosferastudio.cl" and http.request.uri.path eq "/intersticio")`, destino estático `https://demo.atmosferastudio.cl/intersticio/`, 301 y conservación de consulta. Evitar el comodín `/intersticio*` que también capturaría otras demos.
- Configuración remota pendiente de autorización. Tras una publicación autorizada comparar la raíz y otras demos con su estado previo y repetir las pruebas locales en el dominio.

## Contacto

El formulario usa el método HTML dialog sin diálogo asociado, controles sin nombre y autocompletado desactivado. La validación es local. JavaScript solo añade el aviso de resultado. No hay backend ni persistencia de la aplicación.

## Verificación local de F1 · 15 de diciembre de 2026

- Node 24.22.3, npm 11.19.1. Instalación y generación del lockfile correctas. `npm ci` instaló 426 paquetes. npm avisó de dependencias transitivas obsoletas y scripts sin política explícita.
- Astro 5.18.2. `npm run check` analizó 11 archivos sin errores, avisos ni sugerencias. `npm run build` produjo cinco HTML bajo `dist/intersticio/`, con estilos y script de contacto integrados.
- Chromium con Playwright y Wrangler local 4.173.1. Acceso directo y recarga correctos en Inicio, Estudio, Proyectos, Casa Umbral y Contacto a 320, 390, 768 y 1440 px, con y sin JavaScript. Sin desbordamiento horizontal. Se verificaron canonical, destinos de enlaces, un h1 dentro de main por página, salto de teclado al contenido, navegación por clic y desplazamiento con movimiento reducido.
- Contacto con datos de prueba válidos, Enter y clic en ambos modos. Cero solicitudes, URL intacta, sin cookies ni entradas en localStorage o sessionStorage.
- Wrangler local devolvió 307 hacia la barra final en `/intersticio` y `/intersticio/estudio`. Devolvió 404 en `/`, `/otra/`, `/intersticio-extra/` y `/intersticio/no/`. Esto verifica el contenido del Worker aislado. La selección de Worker en el dominio real sigue sin probarse.

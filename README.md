# Intersticio

Demo estática en Astro 5 y CSS nativo para Atmósfera Studio. URL prevista `https://demo.atmosferastudio.cl/intersticio/`. Se mantiene `noindex, nofollow`.

## Desarrollo local

Con Node 24, ejecutar `npm ci` y `npm run dev`. Abrir `/intersticio/`. Para verificar la distribución ejecutar `npm run check`, `npm run build` y `npx wrangler dev --local --port 8787`. Usar un directorio de compilación limpio, especialmente al cambiar desde la configuración anterior.

Astro usa `base` para generar URL y `outDir` para escribir las páginas en `dist/intersticio/`. Cada página tiene su propio `index.html`. Usar `import.meta.env.BASE_URL` (incluye barra final) más una ruta sin barra inicial para enlaces y recursos de public. Astro resuelve las importaciones de CSS y scripts. Astro genera las variantes de imagen bajo `/intersticio/_astro/`.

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

## Portada y fichas

Estudio, Proyectos y Contacto son secciones de `/intersticio/` con los fragmentos `#estudio`, `#proyectos` y `#contacto`. Las tres rutas anteriores conservan un HTML de redirección con enlace de respaldo. Las tarjetas abren fichas independientes en `/intersticio/proyectos/{slug}/`. La colección de `src/data/projects.json` determina el orden del listado y de la navegación circular. Cada ficha admite portada y galería opcionales. Las tres fichas nuevas reutilizan la foto del listado y tienen textos de demostración.

| Vista | Escritorio | Móvil |
| --- | --- | --- |
| Portada completa | [1280 px](docs/landing/escritorio.png) | [402 px](docs/landing/movil.png) |
| Casa Umbral | [1280 px](docs/casa-umbral/escritorio.png) | [402 px](docs/casa-umbral/movil.png) |
| Pabellón Norte | [1280 px](docs/pabellon-norte/escritorio.png) | [402 px](docs/pabellon-norte/movil.png) |
| Edificio Eje | [1280 px](docs/edificio-eje/escritorio.png) | [402 px](docs/edificio-eje/movil.png) |
| Patio Interior | [1280 px](docs/patio-interior/escritorio.png) | [402 px](docs/patio-interior/movil.png) |

Capturas completas realizadas en Chromium con ventanas de 1280 × 1200 y 402 × 874. La altura de la imagen aumenta con el contenido.

### Reproducir la revisión

Tras instalar y compilar, ejecutar `npx wrangler dev --local --port 8792`. Desde otra terminal con Python, Playwright y Chromium en `/usr/bin/chromium`, ejecutar `python tests/preview.py` y `python tests/capturas.py`. El segundo comando actualiza los PNG de docs.

- npm ci y build correctos, cinco páginas y tres redirecciones HTML. Astro check analizó 15 archivos sin diagnósticos.
- Chromium con y sin JS a 320, 390, 402, 700, 701, 768, 1024, 1280 y 1440 px. Acceso directo, recarga, canonical, un h1 por página, enlaces, apertura y cierre del menú y ausencia de desbordamiento horizontal.
- Salto con teclado, ficha y anclas del listado. Contacto con Enter y clic sin solicitudes ni cambios de URL, cookies o almacenamiento web.
- Comparación visual de los diez estados con la referencia. En Inicio se muestreó el fondo bajo los glifos negros en Chromium a escala 1× en los nueve anchos. Mínimo observado de 16,98:1 en reposo. INTERSTICIO es el primer enlace de la fila de navegación y vuelve a la portada. Pendiente la aprobación editorial.

### Menú móvil

[Captura desde Patio Interior a 402 × 874](docs/menu/movil.png). La fotografía de Inicio se llama `src/assets/hero.jpg`. El diálogo usa una variante WebP de 720 px en las cinco rutas, con desenfoque de 8 px y velo blanco al 50 %. Se abre con los controles nativos de diálogo y cuenta con un respaldo JavaScript para navegadores sin soporte de commandfor.

Ejecutar `python tests/menu.py` contra el mismo servidor de pruebas. En Chromium se verificaron el centrado, el bloqueo de desplazamiento, el cierre con X, la restauración del foco, el fundido y el cambio a escritorio. La prueba general cubre Escape y movimiento reducido con y sin JavaScript.

La cabecera se compacta al bajar. En móvil sin JavaScript se ofrecen enlaces directos en lugar del diálogo para garantizar el acceso a las secciones. Las pruebas comprueban que el documento no cambia al navegar dentro de la portada. Ejecutar también `python tests/portatiles.py` para revisar el primer pantallazo.

### Secciones en portátil

En escritorio, [Estudio](docs/estudio/portatil.png) ajusta la fotografía al espacio que dejan la cabecera, el título y los textos. En [Proyectos](docs/proyectos/portatil.png) las cuatro tarjetas comparten dimensiones y la primera fila cabe junto al título. [Contacto](docs/contacto/portatil.png) muestra el mensaje de validación solo después de pulsar Enviar con datos válidos.

Se ejecutaron `npm ci`, `npm run check` (sin diagnósticos) y `npm run build` (8 páginas). La prueba `tests/portatiles.py` comprueba las tres secciones en diez ventanas de Chromium, incluida 2048 × 1098.

### Fotografías de proyectos

Las tarjetas incluyen «Ver más» dentro del mismo enlace. El zoom del 3,5 % dura 350 ms y solo se activa con un puntero compatible y sin preferencia de movimiento reducido.

La prueba `python tests/fichas.py` verificó en Chromium las cuatro portadas en seis ventanas de 320 × 568 a 2048 × 1098, las dos fotografías de la galería juntas en escritorio y el efecto con y sin movimiento reducido. Se ejecutaron también las pruebas de navegación con y sin JavaScript.

[Patio Interior en portátil](docs/patio-interior/portatil.png) · [Galería de Casa Umbral](docs/casa-umbral/galeria.png)

### Recorrido de la portada

En escritorio apaisado, la fotografía se prolonga por debajo de la [primera pantalla](docs/inicio/portatil.png). Al [desplazarse](docs/inicio/recorrido.png) se descubre la curva inferior antes de llegar a Estudio. El desplazamiento es nativo. En Chromium a 2048 × 1098 la portada mide 1624 px de alto. Se comprobaron diez ventanas de portátil y las referencias de 402 × 874 y 1280 × 1200. Se ejecutaron npm ci, Astro check sin diagnósticos y el build de ocho páginas.

### Separación entre secciones

Inicio añade un margen exterior adaptable entre portada, Estudio, Proyectos y Contacto: 96–160 px en escritorio y 40–64 px en móvil. No altera la altura interna ni el encuadre al acceder desde el menú. Las fichas individuales conservan su composición.

Verificación: `npm ci`, `npm run check` (15 archivos, sin diagnósticos) y `npm run build` (8 HTML) completados. Se comprobó el CSS compilado y la estructura HTML de las ocho rutas. Las pruebas `tests/portatiles.py` y `tests/preview.py` incluyen comprobaciones del nuevo margen; queda pendiente ejecutarlas en Chromium porque el ejecutable no está disponible en este entorno. Wrangler local tampoco pudo iniciar por un error de interfaces de red. Sin despliegue.

### Navegación al final de cada ficha

Los enlaces anterior y siguiente usan tipografía de 14–20 px en escritorio y 14–16 px en móvil, con áreas de interacción de al menos 44 px. En escritorio la galería reserva espacio para la cabecera, los enlaces y los márgenes según la altura disponible. En móvil se mantienen las fotos apiladas y se compacta el espacio antes de la navegación.

Verificación: `npm ci`, `npm run check` (15 archivos, sin diagnósticos), `npm run build` (8 HTML) completados. Se comprobó el HTML de las cuatro fichas, sus enlaces circulares y el CSS compilado, y se calculó el presupuesto de alturas para cinco tamaños de escritorio. La prueba `tests/fichas.py` ahora comprueba la visibilidad conjunta de las fotos y enlaces al final de Casa Umbral, y los enlaces en las otras fichas. Ejecución visual pendiente: el binario de Chromium no está disponible en este entorno. Sin despliegue.

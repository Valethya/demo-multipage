# Intersticio — Sistema de diseño (provisional)

## Dirección
Sitio de arquitectura editorial: blanco, negro y grises; fotografía arquitectónica como elemento central; jerarquía tipográfica, retícula estricta y espacios negativos. Reproducir las vistas de Figma, no rediseñarlas.

## Tokens iniciales
- Fondo: #FFFFFF
- Superficie secundaria: #F5F5F5
- Texto principal: #000000
- Texto secundario: #666666
- Líneas: #D4D4D4
- Sin sombras, degradados decorativos, bordes redondeados grandes ni colores de acento.

## Tipografía
Usar Manrope SemiBold local en las cinco páginas con sans-serif de respaldo. No descargar ni distribuir fuentes de pago sin autorización.

## Composición
- Desktop: retícula editorial, contenido con ancho máximo, márgenes generosos.
- Mobile: columna única, navegación reducida, imágenes sin recortes arbitrarios.
- Imágenes: conservar proporciones según cada diseño; usar assets propios/licenciados.

## Movimiento
- Duraciones orientativas 180–700 ms, easing suave.
- Al revelar: traslación vertical máxima ~12 px y opacidad.
- Hover en proyectos: escala máxima 1.035, solo si el dispositivo soporta hover.
- Respetar prefers-reduced-motion en todos los estados.
- No instalar GSAP ni librerías de animación por defecto.

## Referencia
Captura de Figma proporcionada en la conversación (15-12-2026): Inicio, Estudio, Proyectos, Casa Umbral y Contacto, en escritorio y móvil. Los tamaños de las páginas interiores se estiman desde la lámina adjunta.

## Inicio · Figma MCP

[Escritorio 1:3](https://www.figma.com/design/2rAKHmWrNkAikhq9Yb1qS9/Untitled?node-id=1-3) y [móvil 8:6](https://www.figma.com/design/2rAKHmWrNkAikhq9Yb1qS9/Untitled?node-id=8-6). Manrope SemiBold 600, WOFF2 latino de Fontsource 5.3.2 con licencia OFL en src/fonts. Las medidas exactas de esta tabla corresponden solo a Inicio.

| Medida en px | 1280 × 1200 | 402 × 874 |
| --- | --- | --- |
| Título y tracking | 96 / 19,2 | 45 / 9 |
| Posición superior del título | 344 | 376 |
| Posición superior del subtítulo | 483 | 457 |
| Lema (x, y) | 695, 649 | 205, 566 |
| Fotografía | ancho completo, alineación inferior | altura completa, centrada |

Se conserva la proporción de cada frame. Hasta 700 px se usa un diálogo modal de 100dvh. La marca enlaza a Inicio y la X cierra el menú. Movimiento reducido desactiva el fundido de 250 ms.

## Páginas interiores

Ancho de contenido aproximado del 86,25 % en escritorio y 85 % en móvil. Las retículas dobles pasan a una columna hasta 700 px. La galería conserva ambos marcos en orden vertical. En [Contacto](docs/contacto/portatil.png), el título queda a la izquierda y el formulario a la derecha en escritorio. Los espaciados se ajustan a la altura disponible para incluir el pie negro en la misma pantalla. Los fondos #E8E8E8 y #F5F5F5 se conservan durante la carga de las fotografías. El menú usa una transición de opacidad y las tarjetas de proyectos amplían la fotografía suavemente al pasar el cursor. Ambos efectos respetan la preferencia de movimiento reducido.

## Inicio en portátiles

Desde 701 px de ancho y una relación de aspecto de 16:15 en adelante, Inicio usa la altura visible del navegador. El anclaje vertical del cielo acompaña al título y el tamaño de la marca se limita según la altura. En ventanas extremadamente bajas se conserva una altura mínima de 36vw para no superponer el contenido. El diseño móvil y las páginas interiores conservan sus reglas originales.

[Referencia de portátil a 1440 × 780](docs/inicio/portatil.png). Con Wrangler local en el puerto 8792, ejecutar `python tests/portatiles.py` para comprobar diez ventanas, verificar el orden y la visibilidad de los textos y regenerar la captura.

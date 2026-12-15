# Intersticio — Sistema de diseño (provisional)

## Dirección
Sitio de arquitectura editorial: blanco, negro y grises; fotografía arquitectónica como elemento central; jerarquía tipográfica, retícula estricta y espacios negativos. Reproducir las vistas de Figma, no rediseñarlas.

## Tokens iniciales
- Fondo: #FFFFFF
- Superficie secundaria: #F5F5F5
- Texto principal: #111111
- Texto secundario: #777777
- Líneas: #D4D4D4
- Sin sombras, degradados decorativos, bordes redondeados grandes ni colores de acento.

## Tipografía
Usar system-ui como reemplazo **temporal** hasta contar con archivos licenciados y pesos exactos de Figma. No descargar ni distribuir fuentes de pago sin autorización.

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
Captura de Figma proporcionada en la conversación (15-12-2026): Inicio, Estudio, Proyectos, Casa Umbral y Contacto, en escritorio y móvil. Aún faltan medidas precisas y recursos originales.

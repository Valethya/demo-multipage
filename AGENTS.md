# Instrucciones para agentes — Intersticio

- Proyecto: demo multipágina de arquitectura para Atmósfera Studio.
- Stack existente: Astro 5, Cloudflare Workers Static Assets, salida estática. Respetar configuración existente.
- La rama por defecto es `master`; trabajar en ramas `feat/*`, con PR y sin merge automático.
- Prioridad: fidelidad a Figma, semántica, accesibilidad, rendimiento y simplicidad.
- No agregar React, Tailwind, GSAP, CMS o backend sin justificación y autorización.
- Mantener arquitectura por componentes; proyectos mediante Content Collections en F3.
- Conservar Manrope local. Mantener intactos los originales de IMAGE_ASSETS.md y generar variantes con astro:assets. Los textos son de demostración.
- Publicar únicamente bajo `https://demo.atmosferastudio.cl/intersticio/` con Worker independiente. No modificar el índice, otros Workers ni desplegar sin autorización.
- Usar `import.meta.env.BASE_URL` y barra final en páginas. Mantener `dist/intersticio/` dentro de la raíz de assets de Wrangler.
- Formularios: no fingir un envío real; no transmitir ni guardar datos con o sin JavaScript.
- Animaciones pequeñas y siempre compatibles con `prefers-reduced-motion`.
- Antes de entregar: ejecutar y documentar `npm ci`, `npm run check`, `npm run build`, comprobar rutas y responsive, revisar `NEXT_TASK.md`.
- No declarar pruebas aprobadas sin ejecución o reporte verificable.

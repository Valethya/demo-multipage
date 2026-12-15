# Instrucciones para agentes — Intersticio

- Proyecto: demo multipágina de arquitectura para Atmósfera Studio.
- Stack existente: Astro 5, Cloudflare Workers Static Assets, salida estática. Respetar configuración existente.
- La rama por defecto es `master`; trabajar en ramas `feat/*`, con PR y sin merge automático.
- Prioridad: fidelidad a Figma, semántica, accesibilidad, rendimiento y simplicidad.
- No agregar React, Tailwind, GSAP, CMS o backend sin justificación y autorización.
- Mantener arquitectura por componentes; proyectos mediante Content Collections en F3.
- Texto, fotografías y tipografías definitivos están pendientes; marcar placeholders como tal y evitar recursos externos sin licencia.
- El dominio del repositorio actualmente apunta a `demo.atmosferastudio.cl`. No desplegar sobre su raíz hasta decidir subruta o subdominio.
- Formularios: no fingir un envío real; no almacenar datos personales hasta tener backend y política apropiados.
- Animaciones pequeñas y siempre compatibles con `prefers-reduced-motion`.
- Antes de entregar: ejecutar y documentar `npm run build`, comprobar rutas y responsive, revisar `NEXT_TASK.md`.
- No declarar pruebas aprobadas sin ejecución o reporte verificable.

# Intersticio — Roadmap

## Objetivo
Construir una demo multipágina de estudio de arquitectura en Astro, fiel a los diseños de Figma, con estética editorial monocromática, animaciones sobrias y rendimiento alto. Esta es la **versión esencial**; no incorporar complejidad de las versiones intermedia y avanzada antes de cerrar el MVP.

## F1 — Fundación
- [x] Revisar el repositorio, Astro 5 y configuración de Cloudflare.
- [x] Crear rama de trabajo sin alterar master.
- [x] Documentar decisiones, arquitectura, diseño y tareas.
- [x] Crear layout base, tokens CSS, navegación, footer y estructura inicial de páginas.
- [x] Validar instalación reproducible, build y astro check. Resultados en README.md.
- [x] Verificar cinco rutas, metadatos, responsive, teclado y contacto sin transmisión en Wrangler local.
- [x] Confirmar Manrope 600 y dimensiones de Inicio. La integración fotográfica continúa en F2.

**Criterios:** rutas accesibles, estructura semántica, metadatos por página, responsive básico y sin dependencias visuales innecesarias.

## F2 — Fidelidad visual
- [x] Implementar las cinco vistas con marcos neutros y documentar nueve recursos en IMAGE_ASSETS.md.
- [x] Revisar las capturas de escritorio y móvil y validar nueve anchos. Evidencia en README.md.
- [x] Compartir navegación y comprobar formulario local con y sin JavaScript.
- [x] Inicio · extraer medidas de ambos frames, integrar Manrope local y comprobar la navegación.
- [x] Inicio · incorporar JPEG original, validar recortes y renovar capturas antes de aprobar.
- [x] Reproducir hero y estudio con fotografías definitivas.
- [ ] Ajustar retículas, pesos tipográficos y espaciados desde Figma.
- [x] Integrar nueve fotos locales, verificar sus variantes y comprobar el contraste en Inicio.
- [ ] Confirmar textos, licencias y créditos antes de publicar.
- [ ] Aceptación visual en escritorio y móvil.

## F3 — Portada continua y proyectos
- [x] Unificar las tres secciones y conservar sus antiguas URL mediante redirecciones.
- [x] Crear Content Collection tipada para proyectos.
- [x] Listado y detalle generados desde colección, sin páginas duplicadas.
- [x] Galería, metadatos y navegación anterior/siguiente.
- [x] Verificar las cuatro fichas, las secciones y la navegación sin galería adicional.

## F4 — Contacto
- [x] Validar campos obligatorios y correo, con aviso de demostración y estado accesible.
- [ ] Mantener envío como demostración explícita hasta contar con backend seguro.
- [ ] Nunca simular envíos reales ni almacenar datos personales en la demo.

## F5 — Movimiento y accesibilidad
- [ ] Reveal con Intersection Observer, de forma progresiva.
- [ ] Microinteracciones discretas; prefers-reduced-motion.
- [ ] Evaluar View Transitions nativas sin alterar navegación.
- [ ] Auditoría de teclado, contraste, navegación y responsive.

## F6 — QA y despliegue
- [ ] npm run build, revisión estática y QA visual.
- [ ] Lighthouse y validación accesibilidad.
- [x] Definir la subruta exclusiva `/intersticio/`.
- [ ] Confirmar en Cloudflare el enrutamiento y la redirección exacta según README.md.
- [ ] Publicar únicamente tras autorización de destino.

## Regla de avance
Cada fase debe incluir evidencia de verificación y actualizar NEXT_TASK.md. No hacer merge automático.

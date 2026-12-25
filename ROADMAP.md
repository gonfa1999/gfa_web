# Roadmap

Lista de mejoras pendientes para el portfolio. Marca cada casilla al completarla.

## 🚀 Prioridad alta (rápidas y con impacto)

- [x] **Cargar las fuentes en todas las páginas.** Solo `index.html` carga Manrope y DM Sans; `sobre-mi.html`, `planes.html` y `contactos.html` se ven con la fuente del sistema.
- [x] **Completar la traducción ES/EN.** La lista "FOCUS AREAS" de la portada y varias etiquetas ("EXPERTISE", "LET'S CONNECT", "SELECTED WORK", "GET IN TOUCH"…) no cambian de idioma.
- [x] **Borrar archivos sin uso:** `styles/contact.css` (no se enlaza en ninguna página y además pisa el estilo global de `button`), `imgs/fisio.jpg` e `imgs/prog.jpg`.
- [x] **Favicon y etiquetas Open Graph** (`og:title`, `og:description`, `og:image`, Twitter card) para que el enlace se vea bien en LinkedIn y WhatsApp.
- [x] **Quitar el teléfono personal** de la página de contacto o protegerlo frente a bots.

## 📂 Contenido

- [x] **Imágenes en los proyectos:** miniatura o GIF de cada demo. _(Falta la del robot manipulador pick & place: el vídeo no tiene un fotograma aprovechable.)_
- [ ] **Enlaces a GitHub** en cada proyecto que tenga código; ahora casi todo enlaza a vídeos de LinkedIn (piden iniciar sesión).
- [x] **Etiquetas de tecnologías visibles** en cada tarjeta de proyecto.
- [x] **Botón "Descargar CV (PDF)"** en la portada y en "Sobre mí".
- [ ] **Proyectos recientes:** describir el trabajo en Bertrandt / ETRAIR o añadir proyectos personales actuales (Go, cloud, ROS 2…).
- [x] **Sustituir frases genéricas** ("creativo, organizado, aprendo rápido") por logros concretos, con cifras si es posible.
- [x] Quitar o dar sentido al indicador "01 / 04" de la portada.

## 🔍 SEO

- [ ] Versión en inglés con URL propia (`/en/`) o, como mínimo, aplicar el idioma antes de pintar la página para evitar el parpadeo. _(El parpadeo ya está resuelto; faltan las URLs propias.)_
- [ ] Añadir `hreflang`, `<link rel="canonical">`, `sitemap.xml` y `robots.txt`.

## ⚡ Rendimiento y accesibilidad

- [ ] Optimizar la foto de perfil: `imgs/8x8.jpg` pesa 232 KB (976×733) y se muestra a ~250 px → WebP de ~500 px, con un nombre descriptivo (`gonzalo-ferrando.webp`).
- [x] Indicar a lectores de pantalla los enlaces que abren en otra pestaña.
- [x] Revisar el contraste del texto gris claro sobre el fondo azul marino.

## ✉️ Formulario de contacto

- [x] Campo trampa (honeypot, `_gotcha`) contra spam en Formspree.
- [x] Envío sin salir de la página (fetch) con mensaje de "Mensaje enviado".

## 🧱 Estructura del proyecto

- [x] Evitar copiar a mano la cabecera y el pie en cada página (generador estático tipo Eleventy o includes); ahora ya hay diferencias entre páginas.
- [ ] Renombrar `htmls/planes.html` → `proyectos.html` (y actualizar enlaces).

# Gonzalo Ferrando — Personal Portfolio

Personal portfolio website showcasing my background, projects and interests in software engineering and robotics.

**Live website:** [https://gonfa1999.github.io/gfa_web/](https://gonfa1999.github.io/gfa_web/)

## About

The site brings together selected academic and personal projects, professional experience, technical interests and contact information. It is built with a lightweight stack so it can be hosted as a static website.

## Technology

- HTML5
- CSS3
- JavaScript (no frameworks, no external requests)
- GitHub Pages

## Project structure

```text
.
├── index.html
├── htmls/
│   ├── contactos.html
│   ├── planes.html        (Proyectos)
│   └── sobre-mi.html      (Trayectoria)
├── styles/style.css
├── script.js              (idioma, formulario y nube de puntos)
├── fonts/                 (Archivo, alojada en el repo, licencia OFL)
├── files/                 (CV en PDF)
├── imgs/
└── tools/build_pages.py   (genera las cuatro páginas)
```

## Editing pages

The four HTML pages are generated from a single template so the header, footer and meta tags stay identical. Edit the content in `tools/build_pages.py` and run:

```bash
python3 tools/build_pages.py
```

The generated HTML is committed, so GitHub Pages needs no build step.

## Design

The visual language comes from ROS and RViz: a grey 3D viewport with a live point cloud on the home page, and the red/green/blue axis colours, which also mark the three areas of work (X: embedded software, Y: robotics, Z: perception). Typography is a single family, Archivo, using its wide width for headings.

## Run locally

Clone the repository and open `index.html` in your browser. For a more representative local preview, serve the folder with a static HTTP server.

## Deployment

The website is published with GitHub Pages. Changes pushed to the configured publishing branch are deployed by GitHub Pages.

## Author

**Gonzalo Ferrando**  
[GitHub](https://github.com/gonfa1999) · [LinkedIn](https://www.linkedin.com/in/gonzalo-ferrando-alonso-54b77817a/)

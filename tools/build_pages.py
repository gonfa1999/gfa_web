"""Generate the four portfolio pages from one shared template (header, footer, meta tags).

Edit the content in this file and run:  python3 tools/build_pages.py
The generated HTML files are committed, so GitHub Pages needs no build step."""
import sys, pathlib, html, hashlib

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
SITE = "https://gonfa1999.github.io/gfa_web/"

def version(rel_path):
    """Short content hash, appended as ?v= so browsers fetch the new file after every change
    instead of reusing a cached copy (GitHub Pages caches assets for 10 minutes)."""
    return hashlib.sha256((ROOT / rel_path).read_bytes()).hexdigest()[:10]
CV = "files/Gonzalo-Ferrando-CV.pdf"
LI = "https://www.linkedin.com/in/gonzalo-ferrando-alonso-54b77817a/"
GH = "https://github.com/gonfa1999"
EMAIL = "gonfa1999@gmail.com"

def bi(es, en, tag="span"):
    return f'<{tag} class="lang-es">{es}</{tag}><{tag} class="lang-en" hidden>{en}</{tag}>'

def ext(href, text, cls=None):
    c = f' class="{cls}"' if cls else ""
    note = '<span class="sr-only"> ' + bi("(se abre en una pestaña nueva)", "(opens in a new tab)") + "</span>"
    return f'<a{c} href="{href}" target="_blank" rel="noopener noreferrer">{text}{note}</a>'

AXES_SVG = ('<svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true" focusable="false">'
            '<path d="M5 17 L19 17" stroke="#e0353f" stroke-width="2.4" stroke-linecap="round"/>'
            '<path d="M5 17 L5 3" stroke="#2e9e4f" stroke-width="2.4" stroke-linecap="round"/>'
            '<path d="M5 17 L13 9.5" stroke="#2f6ae0" stroke-width="2.4" stroke-linecap="round"/></svg>')
DOWNLOAD_SVG = ('<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M8 2v8m0 0 3.5-3.5M8 10 4.5 6.5M3 13.5h10" '
                'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')

PAGES = [  # key, file, es label, en label
    ("home", "index.html", "Inicio", "Home"),
    ("projects", "htmls/planes.html", "Proyectos", "Projects"),
    ("about", "htmls/sobre-mi.html", "Trayectoria", "Background"),
    ("contact", "htmls/contactos.html", "Contacto", "Contact"),
]

def page(key, title, desc, body, extra_head=""):
    file = dict((k, f) for k, f, *_ in PAGES)[key]
    pre = "" if key == "home" else "../"
    def href(f): return pre + f if key != "home" else f
    def rel(f):
        if key == "home": return f
        return "../index.html" if f == "index.html" else f.split("/")[-1]
    nav = "".join(
        f'<a href="{rel(f)}"{" aria-current=\"page\"" if k == key else ""} data-es="{es}" data-en="{en}">{es}</a>'
        for k, f, es, en in PAGES if k != "home")
    url = SITE + ("" if key == "home" else file)
    t = html.escape(title, quote=True); d = html.escape(desc, quote=True)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="#f3f4f1">
<link rel="canonical" href="{url}">
<link rel="icon" href="{pre}imgs/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{pre}imgs/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Gonzalo Ferrando">
<meta property="og:locale" content="es_ES"><meta property="og:locale:alternate" content="en_GB">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}imgs/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Gonzalo Ferrando, ingeniero de software senior">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{pre}fonts/archivo-latin-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}styles/style.css?v={version('styles/style.css')}">
<script>try{{if(localStorage.getItem("portfolio-language")==="en")document.documentElement.classList.add("pre-en")}}catch(e){{}}</script>{extra_head}
</head>
<body>
<a class="skip-link" href="#main">{bi("Saltar al contenido", "Skip to content")}</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{rel('index.html')}">{AXES_SVG}Gonzalo Ferrando</a>
    <nav class="site-nav" aria-label="Principal">{nav}</nav>
    <button class="language-toggle" type="button" data-language-toggle aria-label="EN, Switch to English">EN</button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <span>© <span data-current-year>2026</span> Gonzalo Ferrando · {bi("Ingeniero de software", "Software engineer")}</span>
    <nav aria-label="{'Contacto'}"><a href="mailto:{EMAIL}">Email</a>{ext(LI, "LinkedIn")}{ext(GH, "GitHub")}<a href="{pre}{CV}" download>{bi("CV (PDF)", "CV (PDF, Spanish)")}</a></nav>
  </div>
</footer>
<script src="{pre}script.js?v={version('script.js')}" defer></script>
</body>
</html>
"""

def cv_button(pre, cls="button-primary"):
    return f'<a class="button {cls}" href="{pre}{CV}" download type="application/pdf">{DOWNLOAD_SVG}{bi("Descargar CV", "Download CV (Spanish)")}</a>'

def tags(items):
    lis = "".join(f'<li data-axis="{a}">{t}</li>' if a else f"<li>{t}</li>" for a, t in items)
    return f'<ul class="tags">{lis}</ul>'

# ---------------------------------------------------------------- projects data
DEMOS = [
    dict(img="3d-perception", href="https://www.linkedin.com/posts/gonzalo-ferrando-alonso-54b77817a_robaejtica-ros-c-activity-6929749054012723200-CZCA",
         title=("Detección y reconocimiento de objetos 3D", "3D object detection and recognition"),
         tags=[("z", bi("Percepción 3D", "3D perception")), ("y", "ROS"), ("x", "C++"), (None, "PCL")],
         text=("Práctica de Sistemas de Percepción del Máster en Automática y Robótica. El objetivo era analizar y seleccionar un detector de objetos 3D basado en características locales, a partir de vistas de objetos conocidos y una escena en la que podían aparecer uno o varios de ellos. El desarrollo utilizó C++, Point Cloud Library (PCL) para procesar y registrar nubes de puntos, ROS y tf para calcular y publicar la posición y orientación del objeto detectado. Los resultados se visualizaron con RViz.",
               "Master's course project in Perception Systems. The goal was to evaluate and select a 3D object detector based on local features, matching known object views against a scene containing one or more objects. The implementation used C++, Point Cloud Library (PCL) for point-cloud processing and registration, and ROS with tf to calculate and publish the detected object's position and orientation. Results were visualised in RViz."),
         alt=("Nube de puntos en RViz con un objeto detectado", "Point cloud in RViz with a detected object")),
    dict(img="hospital-robot", href="https://www.linkedin.com/posts/gonzalo-ferrando-alonso-54b77817a_python-robots-video-activity-6831508197233197056--to3",
         title=("Robot de asistencia hospitalaria", "Hospital assistance robot"),
         tags=[("y", bi("Robótica de servicio", "Service robotics")), ("y", "Gazebo"), ("x", "Python")],
         text=("Proyecto realizado junto con Maria Poveda, Óscar Albujer y Fernando Larrosa Marín. Se simuló un TurtleBot en Gazebo para explorar la navegación autónoma de robots de servicio en plantas hospitalarias, con tareas como transportar agua o medicación y recoger residuos. Se utilizó ROS y Python para la lógica del robot y Tkinter para desarrollar la interfaz de comunicación.",
               "Project developed with Maria Poveda, Óscar Albujer and Fernando Larrosa Marín. A TurtleBot was simulated in Gazebo to explore autonomous navigation for hospital service robots, including tasks such as delivering water or medication and collecting waste. ROS and Python were used for robot logic, with Tkinter for the communication interface."),
         alt=("Planta de hospital simulada en Gazebo", "Hospital floor simulated in Gazebo")),
    dict(img="bot-2048", href="https://www.linkedin.com/posts/gonzalo-ferrando-alonso-54b77817a_python-ros-opencv-activity-6896730075749044224-zlcQ",
         title=("Bot que juega al 2048 mediante visión", "2048: vision-based game-playing bot"),
         tags=[("z", bi("Visión por computador", "Computer vision")), ("x", "Python"), ("y", "ROS"), (None, "OpenCV")],
         text=("Proyecto de Sistemas de Percepción: desarrollo de un bot capaz de jugar automáticamente al 2048. Se utilizaron Python y OpenCV para la captura y el procesamiento de imágenes, extracción de características, detección y umbralización. La automatización de capturas de pantalla y eventos de ratón se realizó con autopy, integrándolo todo mediante ROS.",
               "Perception Systems project: development of a bot able to play 2048 automatically. Python and OpenCV were used for image capture and processing, feature extraction, detection and thresholding. Screen capture and mouse events were automated with autopy, integrating the workflow through ROS."),
         alt=("Tablero del 2048 junto a la ventana de detección", "2048 board next to the detection window")),
    dict(img="palletising-cell", href="https://www.linkedin.com/posts/gonzalo-ferrando-alonso-54b77817a_robots-activity-6825705631211638785-UJsI",
         title=("Célula de paletizado con RobotStudio", "RobotStudio palletising cell"),
         tags=[("y", bi("Robótica industrial", "Industrial robotics")), (None, "RobotStudio"), ("x", "RAPID")],
         text=("Práctica final de Programación de Robots realizada con Dario Peñin. El objetivo fue programar una célula de paletizado completa mediante RobotStudio y el lenguaje RAPID, implementando lógica de control de flujo y animaciones dinámicas basadas en simulación.",
               "Final project for Robot Programming, developed with Dario Peñin. The goal was to program a complete palletising cell using RobotStudio and RAPID, implementing flow-control logic and simulation-based dynamic animations."),
         alt=("Célula robotizada de paletizado en RobotStudio", "Robotic palletising cell in RobotStudio")),
    dict(img=None, href="https://www.linkedin.com/posts/gonzalo-ferrando-alonso-54b77817a_robots-python-ros-activity-6820413188987727872-1Nsx",
         title=("Robot manipulador con movimiento pick & place", "Robotic manipulator with pick & place motion"),
         tags=[("y", bi("Manipulación", "Manipulation")), ("y", "MoveIt"), (None, "URDF"), ("x", "Python")],
         text=("Diseño de un robot manipulador propio descrito mediante ficheros URDF y desarrollado con ROS. Se utilizaron RViz y Gazebo para visualizar y simular el modelo, y MoveIt junto con Python para ejecutar un movimiento pick & place. El diseño planteó un brazo manipulador integrado en una cinta para ampliar su rango de movimiento, inspirado en aplicaciones industriales y farmacéuticas.",
               "Design of a custom robotic manipulator described with URDF files and developed using ROS. RViz and Gazebo were used to visualise and simulate the model, while MoveIt and Python enabled a pick & place motion. The concept featured a manipulator arm integrated into a conveyor to extend its range of motion, inspired by industrial and pharmaceutical applications."),
         alt=None),
    dict(img="virtual-museum", href="https://www.linkedin.com/posts/gonzalo-ferrando-alonso-54b77817a_este-video-que-he-publicado-es-una-muestra-activity-6817097110928793600-TBlz",
         title=("Museo virtual con robot móvil", "Virtual museum with a mobile robot"),
         tags=[("y", bi("Robótica móvil", "Mobile robotics")), ("y", "Gazebo"), ("z", "OpenCV"), ("x", "Python")],
         text=("Proyecto de la asignatura de Robots Móviles, realizado con Óscar Albujer y Dario Peñín. Se simuló un museo virtual en el que un robot podía desplazarse y mostrar información sobre monumentos mediante códigos QR. Se utilizaron ROS, Gazebo, Python y OpenCV.",
               "Mobile Robotics course project developed with Óscar Albujer and Dario Peñín. A virtual museum was simulated, where a robot could navigate and display information about monuments using QR codes. The project used ROS, Gazebo, Python and OpenCV."),
         alt=("Museo simulado en Gazebo con códigos QR", "Museum simulated in Gazebo with QR codes")),
]
SHORT = {  # one-line summaries for the home page
    "3d-perception": ("Detector de objetos 3D con PCL que publica la pose del objeto en ROS mediante tf.", "3D object detector built with PCL that publishes the object's pose to ROS through tf."),
    "hospital-robot": ("TurtleBot en Gazebo que navega por una planta de hospital repartiendo agua y medicación.", "TurtleBot in Gazebo navigating a hospital floor to deliver water and medication."),
    "bot-2048": ("Bot que lee el tablero con OpenCV y juega solo al 2048, integrado mediante ROS.", "Bot that reads the board with OpenCV and plays 2048 by itself, integrated through ROS."),
}

def demo_card(d, pre, short=False):
    title = bi(*d["title"])
    if d["img"]:
        media = (f'<a class="project-media" href="{d["href"]}" target="_blank" rel="noopener noreferrer" tabindex="-1" aria-hidden="true">'
                 f'<img src="{pre}imgs/projects/{d["img"]}.webp" alt="" width="640" height="360" loading="lazy" decoding="async"></a>')
    else:
        media = f'<div class="project-media is-empty" aria-hidden="true">{bi("Sin imagen. Mira el vídeo en LinkedIn.", "No preview. Watch the video on LinkedIn.")}</div>'
    text = bi(*SHORT[d["img"]], tag="p") if short else bi(*d["text"], tag="p")
    link = ext(d["href"], bi("Ver vídeo de la demo en LinkedIn", "Watch the demo video on LinkedIn"), "link")
    return f'<article class="project">{media}{tags(d["tags"])}<h3>{title}</h3>{text}{link}</article>'

# ---------------------------------------------------------------- home
def home():
    pre = ""
    featured = "".join(demo_card(d, pre, short=True) for d in DEMOS if d["img"] in SHORT)
    body = f"""<section class="hero">
  <div class="wrap">
    <div>
      <p class="hero-name">Gonzalo Ferrando</p>
      <h1>{bi("Software para sistemas que ven, se mueven y miden.", "Software for systems that see, move and measure.")}</h1>
      <p class="lead">{bi("Ingeniero de software senior en Indra, con formación en robótica. He trabajado en radar, validación de software de automoción, control de drones y robots de servicio, sobre todo en C++, Python y ROS.",
                          "Senior software engineer at Indra with a robotics background. I have worked on radar, automotive software validation, drone control and service robots, mostly in C++, Python and ROS.")}</p>
      <div class="actions">{cv_button(pre)}<a class="button button-secondary" href="htmls/planes.html">{bi("Ver proyectos", "See projects")}</a></div>
      <p class="now">{bi("<strong>Ahora:</strong> software y diseño de hardware para el radar iKeeper de Indra, en C++.", "<strong>Now:</strong> software and hardware design for Indra's iKeeper radar, in C++.")}</p>
    </div>
    <figure class="viewport">
      <div class="viewport-frame">
        <canvas id="pointcloud" role="img" aria-label="{'Nube de puntos de una mesa con tres objetos; uno está detectado y marcado con su frame de coordenadas'}"></canvas>
        <button class="viewport-toggle" type="button" data-viewport-toggle aria-pressed="false" aria-label="Pausar animación" hidden>
          <svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M4 2.5v9M10 2.5v9" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
        </button>
        <div class="viewport-bar" aria-hidden="true"><span>Fixed Frame: base_link</span><span data-fps>PointCloud2</span></div>
      </div>
      <figcaption>{bi("Una escena como las de mis proyectos de percepción 3D: la nube de puntos de una mesa, con el objeto reconocido y su frame tf.", "A scene like the ones in my 3D perception work: a tabletop point cloud, with the recognised object and its tf frame.")}</figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="career-title">
  <div class="wrap">
    <h2 id="career-title">{bi("Trayectoria", "Career")}</h2>
    <ol class="career">
      <li><span class="year">2021</span><span class="company">Bumerania</span><span class="sector">{bi("Robots de servicio", "Service robots")}</span></li>
      <li><span class="year">2022</span><span class="company">ETRAIR</span><span class="sector">{bi("Drones y UAV", "Drones and UAVs")}</span></li>
      <li><span class="year">2023</span><span class="company">Bertrandt</span><span class="sector">{bi("Automoción (CARIAD, Grupo Volkswagen) y radar", "Automotive (CARIAD, Volkswagen Group) and radar")}</span></li>
      <li class="is-current"><span class="year">2026</span><span class="company">Indra</span><span class="sector">{bi("Defensa: radar iKeeper", "Defence: iKeeper radar")}</span></li>
    </ol>
    <p class="after-list"><a href="htmls/sobre-mi.html">{bi("Ver experiencia, formación y certificaciones", "See experience, education and certifications")}</a></p>
  </div>
</section>

<section class="section" aria-labelledby="areas-title">
  <div class="wrap section-grid">
    <header>
      <h2 id="areas-title">{bi("En qué trabajo", "What I work on")}</h2>
      <p class="muted">{bi("Cada color es un área, igual que los ejes X, Y y Z de un frame en ROS. Los mismos colores marcan las tecnologías de cada proyecto.", "Each colour is an area, like the X, Y and Z axes of a ROS frame. The same colours mark the technologies in each project.")}</p>
    </header>
    <div class="axes">
      <div class="axis" data-axis="x"><h3>{bi("Software embebido", "Embedded software")}</h3><p>{bi("Desarrollo, pruebas y verificación en C, C++ y Python, con Git, CI/CD y TPT.", "Development, testing and verification in C, C++ and Python, with Git, CI/CD and TPT.")}</p></div>
      <div class="axis" data-axis="y"><h3>{bi("Robótica y autonomía", "Robotics and autonomy")}</h3><p>{bi("Integración de sensores, navegación y manipulación con ROS y ROS 2, de la simulación al robot real.", "Sensor integration, navigation and manipulation with ROS and ROS 2, from simulation to real robots.")}</p></div>
      <div class="axis" data-axis="z"><h3>{bi("Percepción", "Perception")}</h3><p>{bi("Visión por computador y nubes de puntos con OpenCV, PCL y Open3D.", "Computer vision and point clouds with OpenCV, PCL and Open3D.")}</p></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="work-title">
  <div class="wrap">
    <div class="row-head"><h2 id="work-title">{bi("Proyectos", "Projects")}</h2><a href="htmls/planes.html">{bi("Ver los 8 proyectos", "See all 8 projects")}</a></div>
    <div class="project-grid is-three">{featured}</div>
  </div>
</section>

<section class="section closing" aria-labelledby="contact-title">
  <div class="wrap">
    <div><h2 id="contact-title">{bi("¿Buscas a alguien para software embebido o robótica?", "Looking for someone in embedded software or robotics?")}</h2>
    <p>{bi("Escríbeme a <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> o por LinkedIn.", "Email me at <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> or message me on LinkedIn.")}</p></div>
    <div class="actions"><a class="button button-primary" href="htmls/contactos.html">{bi("Contactar", "Get in touch")}</a>{cv_button(pre, "button-secondary")}</div>
  </div>
</section>"""
    return page("home", "Gonzalo Ferrando | Ingeniero de software senior",
                "Gonzalo Ferrando, ingeniero de software senior en Indra. Software embebido en C++, robótica con ROS y percepción 3D.", body)

# ---------------------------------------------------------------- projects
def projects():
    pre = "../"
    cards = "".join(demo_card(d, pre) for d in DEMOS)
    body = f"""<section class="page-head">
  <div class="wrap">
    <h1>{bi("Proyectos", "Projects")}</h1>
    <p class="lead">{bi("Trabajos de fin de estudios y proyectos prácticos de robótica, percepción y automatización, hechos durante el grado y el máster en la Universidad de Alicante.", "Thesis work and hands-on projects in robotics, perception and automation, built during my degree and master's at the University of Alicante.")}</p>
    <p class="small muted axis-key"><span data-axis="x">{bi("Software embebido", "Embedded software")}</span><span data-axis="y">{bi("Robótica", "Robotics")}</span><span data-axis="z">{bi("Percepción", "Perception")}</span></p>
  </div>
</section>
<section class="section" aria-labelledby="demos-title">
  <div class="wrap">
    <h2 id="demos-title" class="mb">{bi("Proyectos prácticos", "Hands-on projects")}</h2>
    <div class="project-grid">{cards}</div>
  </div>
</section>
<section class="section" aria-labelledby="thesis-title">
  <div class="wrap section-grid">
    <header><h2 id="thesis-title">{bi("Trabajos de fin de estudios", "Thesis projects")}</h2></header>
    <div class="thesis-list">
      <article class="thesis"><p class="kind">{bi("Trabajo de fin de grado", "Bachelor's thesis")}</p><h3>{bi("Segmentación de objetos 3D para tareas de interacción con robots", "3D object segmentation for robot interaction tasks")}</h3>{bi("Trabajo de Fin de Grado centrado en la segmentación de objetos 3D para su aplicación en tareas de interacción robótica.", "Bachelor's thesis focused on 3D object segmentation for robotic interaction tasks.", "p")}{ext("http://rua.ua.es/dspace/handle/10045/115948", bi("Leer el trabajo", "Read the thesis"))}</article>
      <article class="thesis"><p class="kind">{bi("Trabajo de fin de máster", "Master's thesis")}</p><h3>Myoelectric control using the Temi robot</h3>{bi("Trabajo de Fin de Máster que explora el control mioeléctrico aplicado a la interacción con el robot temi.", "Master's thesis exploring myoelectric control applied to interaction with the temi robot.", "p")}{ext("https://drive.google.com/file/d/1pHS67J8DL6EQv5swCG9qbdIBR0RCkAcB/view?usp=share_link", bi("Leer el trabajo", "Read the thesis"))}</article>
    </div>
  </div>
</section>
<section class="section closing" aria-labelledby="next-title">
  <div class="wrap">
    <div><h2 id="next-title">{bi("La experiencia profesional está en Trayectoria.", "Professional experience is under Background.")}</h2><p>{bi("Radar en Indra, automoción en Bertrandt y drones en ETRAIR.", "Radar at Indra, automotive at Bertrandt and drones at ETRAIR.")}</p></div>
    <div class="actions"><a class="button button-secondary" href="sobre-mi.html">{bi("Ver trayectoria", "See background")}</a></div>
  </div>
</section>"""
    return page("projects", "Proyectos | Gonzalo Ferrando",
                "Proyectos de robótica, percepción 3D, ROS, visión por computador y automatización de Gonzalo Ferrando.", body)

# ---------------------------------------------------------------- about
JOBS = [
    (bi("jul 2026 – actualidad", "Jul 2026 – present"), "Senior Software Engineer", "Indra · Torrejón de Ardoz, Madrid",
     [("Desarrollo de software en C y C++.", "Software development in C and C++."),
      ("Desarrollo de software y diseño de hardware para el radar iKeeper, con C++ y Eclipse, incluyendo pruebas y verificación de su funcionamiento.", "Software development and hardware design for the iKeeper radar using C++ and Eclipse, including testing and verification."),
      ("Metodología Agile con Jira, Bitbucket y Git para CI/CD.", "Agile methodology with Jira, Bitbucket and Git for CI/CD.")]),
    (bi("jul 2023 – jul 2026", "Jul 2023 – Jul 2026"), "Software Engineer", "Bertrandt Group · Getafe, Madrid",
     [("Desarrollo de aplicaciones de software embebido utilizando C++, Python y ROS.", "Development of embedded software applications using C++, Python and ROS."),
      ("Validación y verificación de componentes de software para CARIAD (Grupo Volkswagen), utilizando TPT como herramienta de verificación y Git en el flujo de trabajo.", "Validation and verification of software components for CARIAD (Volkswagen Group), using TPT for verification and Git in the development workflow."),
      ("Desarrollo de software para un radar de INDRA con C++ y Eclipse.", "Software development for an INDRA radar system using C++ and Eclipse.")]),
    (bi("ago 2022 – jul 2023", "Aug 2022 – Jul 2023"), "Robotics Technician", "ETRAIR · Madrid",
     [("Desarrollo de software para el control de UAVs utilizando Python y C++.", "Software development for UAV control using Python and C++."),
      ("Desarrollo de interfaces web con PHP y HTML5.", "Development of web interfaces with PHP and HTML5."),
      ("Gestión de datos de sensores en diferentes controladores SBC (Single Board Computers).", "Sensor data management across different SBC (Single Board Computer) controllers.")]),
    (bi("oct 2021 – feb 2022", "Oct 2021 – Feb 2022"), "Robotics Engineering Intern", "Bumerania · Elche, Alicante",
     [("Desarrollo de aplicaciones Android y uso de SDKs propias para diferentes robots de servicio, incluidos robots de la gama Pudu y el robot temi.", "Development of Android applications and use of proprietary SDKs for service robots, including Pudu models and the temi robot.")]),
]
CERTS = [
    ("https://courses.edx.org/certificates/4a8814539ac545f39fdf89b66a8851e0", "Python Programming", "Universitat Politècnica de València"),
    ("https://certificates.mooc.fi/validate/munwxwu804s", "Elements of AI", "University of Helsinki"),
    ("https://www.udemy.com/certificate/UC-ee42123b-f6f4-434e-b0ef-658df16e6655/", "Machine Learning & Data Science with Python", "Udemy"),
    ("https://drive.google.com/file/d/1JdEpOLQlKomF2Gzi8eAIpKeFWIcHAwor/view?usp=sharing", "UAS Operator A1/A3", bi("Categoría abierta", "Open category")),
    ("https://drive.google.com/file/d/11gkk-Hz2d89LR2u34WU5KJRTSysKMffi/view?usp=sharing", "UAS Operator A2", bi("Categoría abierta", "Open category")),
    ("https://drive.google.com/file/d/1nao1qCuDCGzmBpmkB_LGRmAiKm2W80VR/view?usp=sharing", "ISTQB® Certified Tester Foundation Level (CTFL)", "ISTQB"),
    ("https://www.udemy.com/certificate/UC-96b02628-12c7-4cc8-be2a-9de23f17b158/", "Go Professional Course", "Udemy"),
]

def about():
    pre = "../"
    jobs = "".join(
        f'<li class="job"><div class="when">{when}</div><div><h3>{role}</h3><p class="org">{org}</p><ul>'
        + "".join(f'<li class="lang-es">{es}</li><li class="lang-en" hidden>{en}</li>' for es, en in items)
        + "</ul></div></li>" for when, role, org, items in JOBS)
    certs = "".join(f"<li>{ext(h, t)}<span>{who}</span></li>" for h, t, who in CERTS)
    edu = [
        (bi("Máster en Automática y Robótica", "Master's in Automation and Robotics"), "Universidad de Alicante"),
        (bi("Grado en Ingeniería Robótica", "Bachelor's in Robotics Engineering"), "Universidad de Alicante"),
        (bi("Programa Avanzado en Cloud Computing: Arquitecturas y Soluciones", "Advanced Programme in Cloud Computing: Architectures and Solutions"), "UNIR"),
        (bi("Educación Secundaria y Bachillerato", "Secondary and Upper Secondary Education"), "IES Enric Valor, El Campello"),
    ]
    edu_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in edu)
    skills = [
        (bi("Lenguajes", "Languages"), "C, C++, Python, Go, Java, Kotlin, MATLAB, PHP, HTML5, Arduino; PLC: LD, ST, FBD"),
        (bi("Robótica y percepción", "Robotics and perception"), "ROS, ROS 2, OpenCV, Point Cloud Library, Open3D, TensorFlow, NumPy, Pandas, PyMavlink, MAVSDK"),
        (bi("Herramientas", "Tools"), "Git, GitHub, Bitbucket, Jira, TPT, Eclipse, Visual Studio Code, Qt Creator, Android Studio, RobotStudio, TIA Portal, QGroundControl, AutoCAD, SourceTree, Anaconda, GIMP"),
        (bi("Sistemas operativos", "Operating systems"), "Linux, Windows"),
    ]
    skills_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in skills)
    langs = [
        (bi("Castellano", "Spanish"), bi("Nativo", "Native")),
        (bi("Valenciano", "Valencian"), bi("Nativo", "Native")),
        (bi("Inglés", "English"), "B2 · " + ext("https://drive.google.com/file/d/109XWKiWWEUBet9yOD2ruJCTEFm4vUyUy/view", bi("ver certificado", "view certificate"))),
        (bi("Alemán", "German"), bi("Nociones", "Basic")),
    ]
    langs_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in langs)
    body = f"""<section class="page-head">
  <div class="wrap profile">
    <div>
      <h1>{bi("Trayectoria", "Background")}</h1>
      <div class="prose">
        {bi("Soy Gonzalo Ferrando, de El Campello (Alicante). Vivo en Leganés y trabajo como ingeniero de software senior en Indra. He participado en proyectos de aviación con drones y VTOL, automoción y defensa.", "I'm Gonzalo Ferrando, from El Campello (Alicante). I live in Leganés and work as a senior software engineer at Indra. I have contributed to projects in drone and VTOL aviation, automotive and defence.", "p")}
        {bi("Soy graduado en Ingeniería Robótica y tengo un Máster en Automática y Robótica por la Universidad de Alicante. Me interesan especialmente la inteligencia artificial, la visión por computador y la programación de robots.", "I hold a degree in Robotics Engineering and a Master's degree in Automation and Robotics from the University of Alicante. My main interests are artificial intelligence, computer vision and robot programming.", "p")}
        {bi("Me gusta abordar un problema desde varios enfoques, trabajar en equipo y aprender herramientas nuevas. Fuera del trabajo juego al bádminton, salgo a correr y escucho música de todo tipo.", "I like tackling a problem from several angles, working in a team and learning new tools. Outside work I play badminton, go running and listen to all kinds of music.", "p")}
      </div>
      <div class="actions">{cv_button(pre)}<a class="button button-secondary" href="contactos.html">{bi("Contactar", "Get in touch")}</a></div>
    </div>
    <figure>
      <img src="../imgs/8x8.jpg" alt="{'Gonzalo Ferrando junto a un vehículo blindado 8x8'}" width="976" height="733">
    </figure>
  </div>
</section>
<section class="section" aria-labelledby="exp-title">
  <div class="wrap section-grid">
    <header><h2 id="exp-title">{bi("Experiencia", "Experience")}</h2></header>
    <ol class="experience">{jobs}</ol>
  </div>
</section>
<section class="section" aria-labelledby="edu-title">
  <div class="wrap section-grid">
    <header><h2 id="edu-title">{bi("Formación", "Education")}</h2></header>
    <dl class="facts">{edu_html}</dl>
  </div>
</section>
<section class="section" aria-labelledby="skills-title">
  <div class="wrap section-grid">
    <header><h2 id="skills-title">{bi("Competencias técnicas", "Technical skills")}</h2></header>
    <dl class="facts">{skills_html}</dl>
  </div>
</section>
<section class="section" aria-labelledby="cert-title">
  <div class="wrap section-grid">
    <header><h2 id="cert-title">{bi("Cursos y certificaciones", "Courses and certifications")}</h2></header>
    <ul class="cert-list">{certs}</ul>
  </div>
</section>
<section class="section" aria-labelledby="lang-title">
  <div class="wrap section-grid">
    <header><h2 id="lang-title">{bi("Idiomas", "Languages")}</h2></header>
    <dl class="facts">{langs_html}</dl>
  </div>
</section>"""
    return page("about", "Trayectoria | Gonzalo Ferrando",
                "Experiencia profesional, formación, competencias y certificaciones de Gonzalo Ferrando, ingeniero de software senior.", body)

# ---------------------------------------------------------------- contact
def contact():
    body = f"""<section class="page-head">
  <div class="wrap">
    <h1>{bi("Contacto", "Contact")}</h1>
    <p class="lead">{bi("Para ofertas de trabajo, colaboraciones o preguntas sobre algún proyecto. Suelo responder en un par de días.", "For job opportunities, collaborations or questions about a project. I usually reply within a couple of days.")}</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    <div>
      <h2>{bi("Escríbeme", "Write to me")}</h2>
      <a class="email-link" href="mailto:{EMAIL}">{EMAIL}</a>
      <ul class="contact-list">
        <li><span>LinkedIn</span>{ext(LI, "gonzalo-ferrando-alonso")}</li>
        <li><span>GitHub</span>{ext(GH, "gonfa1999")}</li>
        <li><span>{bi("Ubicación", "Location")}</span><span>Leganés, Madrid</span></li>
        <li><span>CV</span><a href="../{CV}" download>{bi("Descargar PDF", "Download PDF (Spanish)")}</a></li>
      </ul>
    </div>
    <div>
      <h2 class="mb-s">{bi("O deja un mensaje", "Or leave a message")}</h2>
      <form action="https://formspree.io/f/mdkejoeq" method="POST" data-contact-form>
        <label for="nombre">{bi("Nombre", "Name")}</label>
        <input id="nombre" type="text" name="nombre" autocomplete="name" required>
        <label for="email">{bi("Correo electrónico", "Email address")}</label>
        <input id="email" type="email" name="email" autocomplete="email" required>
        <label for="mensaje">{bi("Mensaje", "Message")}</label>
        <textarea id="mensaje" name="mensaje" required></textarea>
        <div class="hp" aria-hidden="true"><label for="gotcha">No rellenar</label><input id="gotcha" type="text" name="_gotcha" tabindex="-1" autocomplete="off"></div>
        <button class="button button-primary" type="submit">{bi("Enviar mensaje", "Send message")}</button>
        <p class="form-status" role="status" aria-live="polite" data-form-status></p>
      </form>
    </div>
  </div>
</section>"""
    return page("contact", "Contacto | Gonzalo Ferrando",
                "Contacta con Gonzalo Ferrando para ofertas de trabajo, colaboraciones o preguntas sobre software y robótica.", body)

for key, fn in [("index.html", home), ("htmls/planes.html", projects), ("htmls/sobre-mi.html", about), ("htmls/contactos.html", contact)]:
    (ROOT / key).write_text(fn(), encoding="utf-8")
print("built")

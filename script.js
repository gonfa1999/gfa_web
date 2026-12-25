(() => {
  "use strict";

  /* ---------------------------------------------------------------- language */
  const storageKey = "portfolio-language";
  const supported = ["es", "en"];
  const labels = {
    es: { switch: "EN", switchLabel: "Switch to English", pause: "Pausar animación", play: "Reanudar animación",
          sending: "Enviando…", sent: "Mensaje enviado. Te responderé en cuanto pueda.",
          failed: "No se ha podido enviar. Escríbeme directamente a gonfa1999@gmail.com.", points: "puntos" },
    en: { switch: "ES", switchLabel: "Cambiar a español", pause: "Pause animation", play: "Resume animation",
          sending: "Sending…", sent: "Message sent. I'll get back to you soon.",
          failed: "The message couldn't be sent. Email me directly at gonfa1999@gmail.com.", points: "points" }
  };
  const store = {
    get() { try { return localStorage.getItem(storageKey); } catch (e) { return null; } },
    set(v) { try { localStorage.setItem(storageKey, v); } catch (e) { /* storage unavailable */ } }
  };
  let lang = supported.includes(store.get()) ? store.get() : "es";

  const applyLanguage = (next) => {
    lang = supported.includes(next) ? next : "es";
    const root = document.documentElement;
    root.lang = lang;
    root.dataset.language = lang;
    document.querySelectorAll("[data-es][data-en]").forEach((el) => { el.textContent = el.dataset[lang]; });
    document.querySelectorAll(".lang-es, .lang-en").forEach((el) => { el.hidden = !el.classList.contains("lang-" + lang); });
    document.querySelectorAll("[data-language-toggle]").forEach((button) => {
      button.textContent = labels[lang].switch;
      button.setAttribute("aria-label", labels[lang].switch + ", " + labels[lang].switchLabel);
      button.setAttribute("title", labels[lang].switchLabel);
    });
    root.classList.remove("pre-en");
    store.set(lang);
    document.dispatchEvent(new CustomEvent("languagechange"));
  };

  /* ---------------------------------------------------------------- contact form */
  const initForm = () => {
    const form = document.querySelector("[data-contact-form]");
    if (!form || !window.fetch) return;
    const status = form.querySelector("[data-form-status]");
    const button = form.querySelector("button[type=submit]");
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      status.className = "form-status";
      status.textContent = labels[lang].sending;
      button.disabled = true;
      try {
        const response = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
        if (!response.ok) throw new Error(String(response.status));
        form.reset();
        status.classList.add("is-ok");
        status.textContent = labels[lang].sent;
      } catch (error) {
        status.classList.add("is-error");
        status.textContent = labels[lang].failed;
      } finally {
        button.disabled = false;
      }
    });
  };

  /* ---------------------------------------------------------------- point cloud */
  const initPointCloud = () => {
    const canvas = document.getElementById("pointcloud");
    if (!canvas || !canvas.getContext) return;
    const ctx = canvas.getContext("2d");
    const toggle = document.querySelector("[data-viewport-toggle]");
    const counter = document.querySelector("[data-fps]");
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

    // Deterministic pseudo-random numbers so the scene is identical on every visit.
    let seed = 7;
    const rand = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    const noise = (s) => (rand() - 0.5) * s;

    // Scene in metres, z up. Table top at z = 0, objects on it, floor grid below.
    const pts = [];       // [x, y, z, kind]  kind 0 = scene, 1 = detected object
    const add = (x, y, z, k = 0) => pts.push([x + noise(0.004), y + noise(0.004), z + noise(0.004), k]);

    for (let i = 0; i < 2600; i++) {                        // table surface
      const x = (rand() - 0.5) * 1.3, y = (rand() - 0.5) * 0.85;
      add(x, y, 0);
    }
    const box = (cx, cy, sx, sy, sz, n, k) => {             // points on the visible faces of a box
      for (let i = 0; i < n; i++) {
        const f = Math.floor(rand() * 5), u = rand() - 0.5, v = rand();
        if (f === 0) add(cx + u * sx, cy + (rand() - 0.5) * sy, sz, k);
        else if (f === 1) add(cx + u * sx, cy - sy / 2, v * sz, k);
        else if (f === 2) add(cx + u * sx, cy + sy / 2, v * sz, k);
        else if (f === 3) add(cx - sx / 2, cy + u * sy, v * sz, k);
        else add(cx + sx / 2, cy + u * sy, v * sz, k);
      }
    };
    box(-0.33, 0.12, 0.2, 0.13, 0.15, 520, 0);
    box(0.36, 0.18, 0.16, 0.16, 0.07, 300, 0);
    const obj = { x: 0.04, y: -0.13, r: 0.065, h: 0.17 };   // the "detected" object: a mug-like cylinder
    for (let i = 0; i < 620; i++) {
      const a = rand() * Math.PI * 2;
      if (rand() < 0.82) add(obj.x + Math.cos(a) * obj.r, obj.y + Math.sin(a) * obj.r, rand() * obj.h, 1);
      else { const rr = Math.sqrt(rand()) * obj.r; add(obj.x + Math.cos(a) * rr, obj.y + Math.sin(a) * rr, obj.h, 1); }
    }
    if (counter) counter.dataset.count = String(pts.length);

    const updateCounter = () => { if (counter) counter.textContent = "PointCloud2: " + pts.length + " " + labels[lang].points; };
    updateCounter();
    document.addEventListener("languagechange", () => {
      updateCounter();
      if (toggle) toggle.setAttribute("aria-label", playing ? labels[lang].pause : labels[lang].play);
    });

    let w = 0, h = 0, dpr = 1;
    const resize = () => {
      const rect = canvas.getBoundingClientRect();
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = rect.width; h = rect.height;
      canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };

    let yaw = -0.6, pitch = 0.62;
    const dist = 2.05;
    const project = (x, y, z) => {
      const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
      const x1 = x * cy - y * sy, y1 = x * sy + y * cy;       // rotate around z
      const z0 = z - 0.05;
      const yc = y1 * cp + z0 * sp, zc = -y1 * sp + z0 * cp;  // tilt camera
      const depth = dist + yc;
      const f = Math.min(w, h * 1.25) * 1.24;
      return [w / 2 + (x1 * f) / depth, h * 0.5 - (zc * f) / depth, depth];
    };
    const line = (a, b, color, width = 1) => {
      const p = project(...a), q = project(...b);
      ctx.strokeStyle = color; ctx.lineWidth = width;
      ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke();
    };
    const frame = (o, len, label) => {
      line(o, [o[0] + len, o[1], o[2]], "#e0353f", 2.4);
      line(o, [o[0], o[1] + len, o[2]], "#2e9e4f", 2.4);
      line(o, [o[0], o[1], o[2] + len], "#2f6ae0", 2.4);
      const p = project(o[0], o[1], o[2] + len);
      ctx.fillStyle = "#e8e8e8";
      ctx.font = "12px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace";
      ctx.fillText(label, p[0] + 6, p[1] - 4);
    };

    const draw = () => {
      ctx.fillStyle = "#303030";
      ctx.fillRect(0, 0, w, h);

      // RViz-style floor grid
      const gz = -0.42, step = 0.25, ext = 1.25;
      for (let g = -ext; g <= ext + 1e-6; g += step) {
        line([g, -ext, gz], [g, ext, gz], "rgba(160,160,160,.22)");
        line([-ext, g, gz], [ext, g, gz], "rgba(160,160,160,.22)");
      }

      // Points: far points dimmer, the detected object in blue
      for (let i = 0; i < pts.length; i++) {
        const p = pts[i], q = project(p[0], p[1], p[2]);
        const shade = Math.max(0.35, Math.min(1, 2.6 - q[2] * 0.85));
        ctx.fillStyle = p[3] ? "rgba(120,165,255," + shade + ")" : "rgba(222,222,222," + shade * 0.72 + ")";
        const s = p[3] ? 2.2 : 1.5;
        ctx.fillRect(q[0] - s / 2, q[1] - s / 2, s, s);
      }

      // Bounding box of the detected object
      const x0 = obj.x - obj.r - 0.01, x1 = obj.x + obj.r + 0.01, y0 = obj.y - obj.r - 0.01, y1 = obj.y + obj.r + 0.01, z1 = obj.h + 0.01;
      const c = [[x0, y0, 0], [x1, y0, 0], [x1, y1, 0], [x0, y1, 0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]];
      ctx.setLineDash([4, 3]);
      [[0, 1], [1, 2], [2, 3], [3, 0], [4, 5], [5, 6], [6, 7], [7, 4], [0, 4], [1, 5], [2, 6], [3, 7]]
        .forEach(([a, b]) => line(c[a], c[b], "rgba(255,214,102,.85)", 1.2));
      ctx.setLineDash([]);

      frame([-0.65, -0.425, 0], 0.16, "base_link");
      frame([obj.x, obj.y, obj.h + 0.01], 0.13, "objeto_1");
    };

    let playing = !reduceMotion.matches, visible = true, last = 0, raf = 0;
    const loop = (t) => {
      raf = 0;
      if (!playing || !visible) return;
      const dt = last ? Math.min(t - last, 64) : 16;
      last = t;
      if (!dragging) yaw += dt * 0.00012;
      draw();
      raf = requestAnimationFrame(loop);
    };
    const start = () => { if (!raf && playing && visible) { last = 0; raf = requestAnimationFrame(loop); } };

    const setPlaying = (value) => {
      playing = value;
      if (toggle) {
        toggle.setAttribute("aria-pressed", String(!playing));
        toggle.setAttribute("aria-label", playing ? labels[lang].pause : labels[lang].play);
        toggle.innerHTML = playing
          ? '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M4 2.5v9M10 2.5v9" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
          : '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M4 2.2v9.6l8-4.8z" fill="currentColor"/></svg>';
      }
      if (playing) start(); else draw();
    };

    // Drag to orbit the scene, like in RViz.
    let dragging = false, px = 0, py = 0;
    canvas.addEventListener("pointerdown", (e) => { dragging = true; px = e.clientX; py = e.clientY; canvas.setPointerCapture(e.pointerId); canvas.style.cursor = "grabbing"; });
    canvas.addEventListener("pointermove", (e) => {
      if (!dragging) return;
      yaw += (e.clientX - px) * 0.008;
      pitch = Math.max(0.15, Math.min(1.3, pitch + (e.clientY - py) * 0.006));
      px = e.clientX; py = e.clientY;
      if (!playing || !visible) draw();
    });
    const stopDrag = () => { dragging = false; canvas.style.cursor = "grab"; };
    canvas.addEventListener("pointerup", stopDrag);
    canvas.addEventListener("pointercancel", stopDrag);
    canvas.style.cursor = "grab";
    canvas.style.touchAction = "pan-y";

    if (toggle) {
      toggle.hidden = false;
      toggle.addEventListener("click", () => setPlaying(!playing));
    }
    if ("IntersectionObserver" in window) {
      new IntersectionObserver((entries) => { visible = entries[0].isIntersecting; start(); }).observe(canvas);
    }
    document.addEventListener("visibilitychange", () => { visible = !document.hidden; start(); });
    window.addEventListener("resize", () => { resize(); draw(); });
    reduceMotion.addEventListener?.("change", (e) => setPlaying(!e.matches));

    resize();
    setPlaying(playing);
    draw();
  };

  /* ---------------------------------------------------------------- init */
  const init = () => {
    document.querySelectorAll("[data-language-toggle]").forEach((button) => {
      button.addEventListener("click", () => applyLanguage(lang === "es" ? "en" : "es"));
    });
    applyLanguage(lang);
    const year = document.querySelector("[data-current-year]");
    if (year) year.textContent = String(new Date().getFullYear());
    initForm();
    initPointCloud();
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();

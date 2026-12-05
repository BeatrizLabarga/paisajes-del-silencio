/* Paisajes del Silencio · ficha de núcleo
   La página lee data/fichas/<id>.json y monta la ficha con la plantilla común.
   Añadir un núcleo nuevo solo exige crear su JSON y su página HTML. */
(function () {
  "use strict";

  const id = document.body.dataset.ficha;
  const raiz = document.getElementById("ficha");

  fetch("/data/fichas/" + id + ".json")
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) { montar(d); activar(d); })
    .catch(function () {
      raiz.innerHTML = '<div class="contenedor"><p class="mt-5">No se ha podido cargar la ficha. Inténtalo de nuevo más tarde.</p></div>';
    });

  /* ---------- Plantillas ---------- */

  function img(base, alt, tamanos, extra) {
    return '<img src="/' + esc(src(base)) + '" srcset="' + esc(srcset("/" + base).replace(/^\/\//, "/")) + '" sizes="' + (tamanos || "100vw") + '" alt="' + esc(alt) + '"' + (extra || "") + ">";
  }

  function pie(titulo, meta, url) {
    return '<figcaption class="pie-foto"><p class="titulo-pie">' + esc(titulo) + "</p>" +
      '<p class="meta">' + esc(meta) + (url ? ' · <a href="' + esc(url) + '" rel="noopener">fuente</a>' : "") + "</p></figcaption>";
  }

  function metaArchivo(a, i, total) {
    const partes = ["Imagen " + (i + 1) + " / " + total, a.titulo + ", " + a.fecha];
    partes.push(a.cat ? "Cat. " + a.cat + " · " + a.autor : a.autor + ", " + a.repositorio);
    let html = partes.map(esc).join(" · ");
    html += ' · <a href="' + esc(a.licenciaUrl) + '" rel="license noopener">' + esc(a.licencia) + "</a>";
    if (a.url) html += ' · <a href="' + esc(a.url) + '" rel="noopener">original</a>';
    return html;
  }

  function montar(d) {
    const F = function (t) { return enlazarFuentes(t, d.enlacesFuentes); };
    document.title = d.nombre + " · Paisajes del Silencio";
    const h = [];

    // Cabecera
    h.push('<header class="cabecera-ficha contenedor">' +
      '<div class="folio-editorial"><span>Ficha de núcleo / Archivo documental</span><span>' + esc(d.folio) + " / Paisajes del Silencio</span></div>" +
      '<h1 class="titular titular-xl">' + esc(d.nombre) + "</h1>" +
      '<p class="bajada">' + esc(d.bajada) + "</p></header>");

    // Slider de archivo
    h.push('<section class="slider-archivo" aria-roledescription="carrusel" aria-label="Imágenes de archivo de ' + esc(d.nombre) + '">' +
      '<div class="pista">' + d.archivo.map(function (a, i) {
        return '<figure class="' + (i === 0 ? "activa" : "") + '" aria-hidden="' + (i === 0 ? "false" : "true") + '" data-meta="' + esc(metaArchivo(a, i, d.archivo.length)) + '">' +
          img(a.imagen, a.alt, "100vw", i === 0 ? ' fetchpriority="high"' : ' loading="lazy"') + "</figure>";
      }).join("") +
      '<div class="degradado"></div>' +
      '<button class="flecha izq" type="button" aria-label="Imagen anterior">‹</button>' +
      '<button class="flecha der" type="button" aria-label="Imagen siguiente">›</button>' +
      '<div class="datos"><div class="contenedor"><p class="meta mb-0" aria-live="polite">' + metaArchivo(d.archivo[0], 0, d.archivo.length) + "</p>" +
      '<div class="indicador" role="group" aria-label="Elegir imagen">' + d.archivo.map(function (a, i) {
        return '<button type="button" aria-label="Imagen ' + (i + 1) + '"' + (i === 0 ? ' aria-current="true"' : "") + "></button>";
      }).join("") + "</div></div></div></div></section>");

    // Identificación + historia + patrimonio
    h.push('<div class="contenedor"><div class="bloque-identificacion"><p class="etiqueta">Identificación</p><ul>' +
      d.identificacion.map(function (l) { return "<li>" + esc(l) + "</li>"; }).join("") + "</ul></div></div>");

    h.push('<section class="seccion" aria-labelledby="s-historia"><div class="contenedor"><div class="row g-5">' +
      '<div class="col-lg-7 texto-lectura"><h2 id="s-historia" class="titular titular-m">01 / Historia y evolución</h2>' +
      d.historia.parrafos.map(function (p) { return "<p>" + esc(p) + "</p>"; }).join("") +
      '<p class="fuentes">Fuentes: ' + F(d.historia.fuentes) + "</p></div>" +
      '<div class="col-lg-4 offset-lg-1"><aside class="bloque-patrimonio" aria-labelledby="s-patrimonio"><p id="s-patrimonio" class="etiqueta">02 / Patrimonio</p>' +
      d.patrimonio.bloques.map(function (b) { return "<h3>" + esc(b.titulo) + "</h3><p>" + esc(b.texto) + "</p>"; }).join("") +
      '<p class="fuentes">Fuente: ' + F(d.patrimonio.fuentes) + "</p></aside></div></div></div></section>");

    // Origen del nombre
    h.push('<section class="seccion" aria-labelledby="s-nombre"><div class="contenedor"><div class="filete"></div>' +
      '<h2 id="s-nombre" class="titular titular-m">03 / ' + esc(d.toponimo.titulo) + "</h2>" +
      '<p class="subtitulo-seccion">' + esc(d.toponimo.subtitulo) + '</p><div class="row g-5">' +
      d.toponimo.columnas.map(function (c) {
        let dest = "";
        if (c.imagen) {
          dest = '<figure class="m-0">' + img(c.imagen.imagen, c.imagen.alt, "(min-width: 992px) 628px, 100vw", ' loading="lazy"') +
            pie(c.imagen.pieTitulo, c.imagen.pieMeta, c.imagen.url) + "</figure>";
        } else if (c.estiloDestacado === "recuadro") {
          dest = '<div class="destacado-recuadro"><strong>' + esc(c.destacado) + "</strong><span>" + esc(c.destacadoNota || "") + "</span></div>";
        } else {
          dest = '<p class="destacado-cita" aria-hidden="true">' + esc(c.destacado) + "</p>";
        }
        return '<div class="col-lg-6 columna-nombre">' + dest +
          '<h3 class="etiqueta">' + esc(c.etiqueta) + "</h3><p>" + esc(c.texto) + "</p>" +
          etiquetaEstado(c.estado) + '<p class="fuentes">Fuentes: ' + F(c.fuentes) + "</p></div>";
      }).join("") + "</div></div></section>");

    // Cronología
    h.push('<section class="seccion" aria-labelledby="s-crono"><div class="contenedor"><div class="filete"></div>' +
      '<h2 id="s-crono" class="titular titular-m">04 / Cronología</h2>' +
      '<p class="subtitulo-seccion">Hitos documentados · cada dato lleva su fuente y su estado de verificación</p>' +
      '<ol class="cronologia">' + d.cronologia.map(function (c) {
        return '<li class="hito ' + esc(c.estado) + '"><span class="anio">' + esc(c.anio) + "</span><p>" + esc(c.texto) + "</p>" +
          '<p class="fuentes">' + F(c.fuente) + "</p>" + etiquetaEstado(c.estado) + "</li>";
      }).join("") + "</ol></div></section>");

    // Archivo fotográfico vertical
    const n = d.fotos.length;
    h.push('<section class="banda-fotos" aria-labelledby="s-fotos"><div class="contenedor cabecera-banda"><div>' +
      '<h2 id="s-fotos" class="titular titular-m">05 / Archivo fotográfico</h2>' +
      '<p class="meta mb-0">Fotografías: Beatriz Labarga Fernández · archivo propio · 2026 · ' + n + ' imágenes · CC BY 4.0</p></div>' +
      '<div class="controles"><span class="contador-carrusel" aria-live="polite">01 / ' + String(n).padStart(2, "0") + '</span>' +
      '<button type="button" class="ant" aria-label="Fotografías anteriores">‹</button><button type="button" class="sig" aria-label="Fotografías siguientes">›</button></div></div>' +
      '<div class="carrusel" tabindex="0" aria-label="Fotografías de ' + esc(d.nombre) + '">' + d.fotos.map(function (f, i) {
        const num = String(i + 1).padStart(2, "0") + " / " + String(n).padStart(2, "0");
        return '<button type="button" class="slide" data-i="' + i + '" aria-label="Ver a pantalla completa: ' + esc(f.titulo) + '">' +
          img("img/fotos/" + f.cat, "", "(min-width: 576px) 405px, 78vw", ' loading="lazy" style="object-position:' + esc(f.foco || "50% 50%") + '"') +
          '<span class="contador">' + num + '</span><span class="info"><span class="etiqueta d-block">' + esc(d.nombre) + ' · 05 / Archivo fotográfico</span>' +
          "<h3>" + esc(f.titulo) + "</h3><p>" + esc(f.pie) + '</p><span class="meta d-block">Cat. ' + esc(f.cat) + " · B. Labarga Fernández · 2026 · CC BY 4.0</span></span></button>";
      }).join("") + "</div>" +
      '<p class="ayuda-carrusel contenedor">Desliza, usa las flechas o el teclado (← →) · Pulsa una imagen para verla a pantalla completa con su ficha técnica</p></section>');

    // Documento / patrimonio recuperado
    const doc = d.documento;
    h.push('<section class="seccion" aria-labelledby="s-doc"><div class="contenedor"><div class="row g-5 align-items-start">' +
      '<figure class="col-lg-7 m-0"><div class="documento-img">' + img(doc.imagen, doc.alt, "(min-width: 992px) 760px, 100vw", ' loading="lazy"') + "</div>" +
      pie(doc.pieTitulo, doc.pieMeta, doc.url) + "</figure>" +
      '<div class="col-lg-5"><p class="etiqueta">' + esc(doc.etiqueta) + '</p><h2 id="s-doc" class="titular titular-m">' + esc(doc.encabezado) + "</h2>" +
      "<p>" + esc(doc.texto) + '</p><p class="fuentes">' + F(doc.fuentes) + "</p></div></div></div></section>");

    // Territorio y demografía
    const max = 340;
    h.push('<section class="seccion" aria-labelledby="s-territorio"><div class="contenedor"><div class="filete"></div>' +
      '<h2 id="s-territorio" class="titular titular-m">06 / Vida cotidiana y territorio</h2><div class="row g-5 mt-0">' +
      '<div class="col-lg-6"><p class="etiqueta">' + esc(d.territorio.subtitulo) + "</p><p>" + esc(d.territorio.texto) + "</p></div>" +
      '<div class="col-lg-6"><p class="etiqueta">Cronología demográfica · INE</p>' +
      '<ul class="demografia" aria-label="Población de derecho por año">' + d.demografia.serie.map(function (s) {
        return '<li><span class="hab">' + s.hab + '</span><span class="barra-cont"><span class="barra" style="height:' + (s.hab / max * 100).toFixed(1) + '%"></span></span>' +
          '<span class="anio">' + s.anio + '</span><span class="visually-hidden">: ' + s.hab + " habitantes</span></li>";
      }).join("") + "</ul>" +
      '<p class="fuentes" style="text-transform:none;font-family:var(--f-texto);font-size:.85rem">' + esc(d.demografia.nota) + "</p></div></div>");
    if (d.imagenTerritorio) {
      const t = d.imagenTerritorio;
      h.push('<figure class="mt-5 mb-0">' + img(t.imagen, t.alt, "(min-width: 1440px) 1280px, 100vw", ' loading="lazy"') + pie(t.pieTitulo, t.pieMeta, t.url) + "</figure>");
    }
    h.push("</div></section>");

    // Llamada a aportar
    h.push('<section class="seccion pb-5"><div class="contenedor"><div class="llamada-aportar tarjeta-clicable">' +
      '<p><strong>¿Tienes fotografías, documentos o recuerdos de ' + esc(d.nombre) + "?</strong> Ayúdanos a completar esta ficha. Todas las aportaciones se comprueban antes de publicarse.</p>" +
      '<a class="boton enlace-principal" href="/aportar/pueblo-con-ficha.html?pueblo=' + encodeURIComponent(d.nombre) + '">Aportar a esta ficha →</a></div></div></section>');

    // Nota metodológica + navegación
    h.push('<section class="seccion pb-0" aria-labelledby="s-nota"><div class="contenedor"><div class="nota-metodologica">' +
      '<h2 id="s-nota" class="titular">07 / Nota metodológica</h2><div class="row g-4">' +
      '<div class="col-md-6 col-lg-3"><h3>Fuentes</h3><p>' + F(d.nota.fuentes) + "</p></div>" +
      '<div class="col-md-6 col-lg-3"><h3>Escala de los datos</h3><p>' + esc(d.nota.escala) + "</p></div>" +
      '<div class="col-md-6 col-lg-3"><h3>Estado de verificación</h3><div class="d-flex flex-column gap-2">' +
      etiquetaEstado("confirmado") + etiquetaEstado("por-verificar") + etiquetaEstado("relato") + "</div></div>" +
      '<div class="col-md-6 col-lg-3"><h3>Última revisión</h3><p>' + esc(d.nota.revision) + "</p></div></div></div>" +
      '<nav class="nav-fichas" aria-label="Navegación entre fichas"><a class="meta" href="/">← Volver al mapa</a>' +
      '<a class="siguiente" href="' + esc(d.navegacion.url) + '"><span class="meta">' + esc(d.navegacion.etiqueta) + "</span><strong>" + esc(d.navegacion.nombre) + "</strong></a></nav></div></section>");

    // Visor
    h.push('<div class="modal fade visor" id="visor" tabindex="-1" aria-labelledby="visor-titulo" aria-hidden="true"><div class="modal-dialog modal-fullscreen-lg-down modal-xl modal-dialog-centered"><div class="modal-content">' +
      '<button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Cerrar"></button><div class="modal-body">' +
      '<img id="visor-img" alt=""><div class="ficha-tecnica"><p class="etiqueta">Ficha técnica</p><h2 id="visor-titulo" class="titular"></h2><p id="visor-pie"></p>' +
      '<dl><dt>Código de catálogo</dt><dd id="visor-cat"></dd><dt>Núcleo</dt><dd>' + esc(d.nombre) + '</dd><dt>Autoría</dt><dd>Beatriz Labarga Fernández</dd>' +
      '<dt>Fecha</dt><dd>2026</dd><dt>Licencia</dt><dd><a href="https://creativecommons.org/licenses/by/4.0/" rel="license noopener" style="color:var(--oxido-claro)">CC BY 4.0</a></dd>' +
      '<dt>Edición</dt><dd>Ajustes técnicos de exposición y color, sin alterar el contenido documental.</dd></dl></div></div></div></div></div>');

    raiz.innerHTML = h.join("");
  }

  /* ---------- Comportamiento ---------- */

  function activar(d) {
    // Slider de archivo
    const s = raiz.querySelector(".slider-archivo");
    const figs = s.querySelectorAll("figure");
    const puntos = s.querySelectorAll(".indicador button");
    const meta = s.querySelector(".datos .meta");
    let actual = 0;
    function ir(i) {
      actual = (i + figs.length) % figs.length;
      figs.forEach(function (f, k) { f.classList.toggle("activa", k === actual); f.setAttribute("aria-hidden", k === actual ? "false" : "true"); });
      puntos.forEach(function (p, k) { if (k === actual) p.setAttribute("aria-current", "true"); else p.removeAttribute("aria-current"); });
      meta.innerHTML = figs[actual].dataset.meta;
    }
    s.querySelector(".izq").addEventListener("click", function () { ir(actual - 1); });
    s.querySelector(".der").addEventListener("click", function () { ir(actual + 1); });
    puntos.forEach(function (p, k) { p.addEventListener("click", function () { ir(k); }); });
    s.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft") ir(actual - 1); if (e.key === "ArrowRight") ir(actual + 1); });
    let x0 = null;
    s.addEventListener("pointerdown", function (e) { x0 = e.clientX; });
    s.addEventListener("pointerup", function (e) { if (x0 === null) return; const dx = e.clientX - x0; if (Math.abs(dx) > 50) ir(actual + (dx < 0 ? 1 : -1)); x0 = null; });

    // Carrusel vertical
    const c = raiz.querySelector(".carrusel");
    const slides = c.querySelectorAll(".slide");
    const cont = raiz.querySelector(".contador-carrusel");
    function paso() { return slides[0].getBoundingClientRect().width + 24; }
    raiz.querySelector(".banda-fotos .ant").addEventListener("click", function () { c.scrollBy({ left: -paso(), behavior: "smooth" }); });
    raiz.querySelector(".banda-fotos .sig").addEventListener("click", function () { c.scrollBy({ left: paso(), behavior: "smooth" }); });
    c.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); c.scrollBy({ left: paso(), behavior: "smooth" }); }
      if (e.key === "ArrowLeft") { e.preventDefault(); c.scrollBy({ left: -paso(), behavior: "smooth" }); }
    });
    c.addEventListener("scroll", function () {
      const centro = c.scrollLeft + c.clientWidth / 2;
      let mejor = 0, dist = Infinity;
      slides.forEach(function (sl, k) { const m = sl.offsetLeft + sl.offsetWidth / 2; const dd = Math.abs(m - centro); if (dd < dist) { dist = dd; mejor = k; } });
      cont.textContent = String(mejor + 1).padStart(2, "0") + " / " + String(slides.length).padStart(2, "0");
    }, { passive: true });

    // Visor a pantalla completa
    const visorEl = document.getElementById("visor");
    const visor = window.bootstrap ? new bootstrap.Modal(visorEl) : null;
    slides.forEach(function (sl) {
      sl.addEventListener("click", function () {
        const f = d.fotos[+sl.dataset.i];
        const im = document.getElementById("visor-img");
        im.src = "/" + src("img/fotos/" + f.cat, 1600);
        im.alt = f.titulo + ". " + f.pie;
        document.getElementById("visor-titulo").textContent = f.titulo;
        document.getElementById("visor-pie").textContent = f.pie;
        document.getElementById("visor-cat").textContent = f.cat;
        if (visor) visor.show(); else window.open(im.src, "_blank");
      });
    });
  }
})();

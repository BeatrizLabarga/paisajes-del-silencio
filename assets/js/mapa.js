/* Paisajes del Silencio · inicio: intro animada y mapa a pantalla completa (Leaflet) */
(function () {
  "use strict";

  /* ---------- Intro ---------- */
  const intro = document.getElementById("intro");
  const reducido = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function cerrarIntro() {
    if (!intro || intro.classList.contains("oculta")) return;
    intro.classList.add("oculta");
    intro.setAttribute("aria-hidden", "true");
    almacen.guardar("introVista", "1");
    const destino = document.getElementById("titulo-panel");
    if (destino) destino.focus({ preventScroll: true });
  }

  if (intro) {
    if (almacen.leer("introVista") || reducido) {
      intro.classList.add("oculta");
      intro.setAttribute("aria-hidden", "true");
    } else {
      // Título letra a letra. La animación empieza cuando ya está cargada la
      // tipografía de titulares, para que las letras no cambien de forma a mitad.
      intro.querySelector(".saltar").addEventListener("click", cerrarIntro);
      (window.fuentesListas || Promise.resolve()).then(function () {
        const h = intro.querySelector("h1");
        const lineas = h.dataset.texto.split("|");
        let i = 0;
        // Accesibilidad: el lector de pantalla lee el título completo, no letra a letra.
        h.setAttribute("aria-label", lineas.join(" "));
        h.innerHTML = lineas.map(function (l) {
          return l.split("").map(function (c) {
            const d = (0.3 + i++ * 0.07).toFixed(2);
            return c === " " ? " " : '<span aria-hidden="true" style="animation-delay:' + d + 's">' + esc(c) + "</span>";
          }).join("");
        }).join('<br aria-hidden="true">');
        intro.classList.add("lista");
        setTimeout(cerrarIntro, 6500);
      });
      document.addEventListener("keydown", function (e) { if (e.key === "Escape") cerrarIntro(); });
    }
  }

  /* ---------- Panel en móvil (hoja inferior) ---------- */
  const panel = document.getElementById("panel-nucleos");
  const asa = panel && panel.querySelector(".asa");
  if (asa) {
    asa.addEventListener("click", function () {
      const plegado = panel.classList.toggle("plegado");
      asa.setAttribute("aria-expanded", plegado ? "false" : "true");
    });
  }

  /* ---------- Mapa ---------- */
  fetch("/data/nucleos.json")
    .then(function (r) { return r.json(); })
    .then(iniciar)
    .catch(function () {
      document.getElementById("mapa").innerHTML = '<p class="mapa-sin-leaflet">No se han podido cargar los datos del mapa.</p>';
    });

  function popup(n) {
    if (n.estado === "ficha") {
      return '<div class="popup-nucleo tarjeta-clicable">' +
        '<img src="/' + esc(n.foto) + '" alt="" width="280" height="140">' +
        '<div class="cuerpo"><p class="meta">' + esc(n.municipio) + ' · ficha documental</p>' +
        '<h2>' + esc(n.nombre) + '</h2><p>' + esc(n.resumen) + '</p>' +
        '<p class="meta">' + n.lat.toFixed(4).replace(".", ",") + '° N · ' + Math.abs(n.lng).toFixed(4).replace(".", ",") + '° O</p>' +
        '<a class="enlace enlace-principal" href="' + esc(n.url) + '">Abrir la ficha →</a></div></div>';
    }
    return '<div class="popup-nucleo tarjeta-clicable"><div class="cuerpo">' +
      '<p class="meta">' + esc(n.municipio) + ' · por documentar</p>' +
      '<h2>' + esc(n.nombre) + '</h2><p>' + esc(n.resumen) + '</p>' +
      '<p class="meta">Posición aproximada · ' + esc(n.fuenteCoordenadas) + '</p>' +
      '<a class="enlace enlace-principal" href="/aportar/pueblo-nuevo.html?nucleo=' + encodeURIComponent(n.nombre) + '">¿Lo conoces? Aportar →</a>' +
      '</div></div>';
  }

  function iniciar(datos) {
    const nucleos = datos.nucleos;
    pintarLista(nucleos);

    if (!window.L) {
      document.getElementById("mapa").innerHTML = '<p class="mapa-sin-leaflet">El mapa interactivo no se ha podido cargar. Puedes acceder a las fichas desde el listado.</p>';
      return;
    }

    const mapa = L.map("mapa", { zoomControl: false, minZoom: 8, maxZoom: 17 });
    const atribucion = '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>';
    const CLAVE_CARTO = "cb1_5lfg_1_1b297aa820a74086d730f869"; // clave pública de CARTO Basemaps (restringida al dominio de la web)
    const oscuro = L.tileLayer("https://basemaps.cartocdn.com/dark_all/{z}/{x}/{y}.png?key=" + CLAVE_CARTO, { attribution: atribucion, maxZoom: 19 }).addTo(mapa);
    const claro = L.tileLayer("https://basemaps.cartocdn.com/light_all/{z}/{x}/{y}.png?key=" + CLAVE_CARTO, { attribution: atribucion, maxZoom: 19 });
    const orto = L.tileLayer.wms("https://www.ign.es/wms-inspire/pnoa-ma", {
      layers: "OI.OrthoimageCoverage", format: "image/jpeg", transparent: false,
      attribution: 'Ortofoto PNOA &copy; <a href="https://www.ign.es">Instituto Geográfico Nacional</a>'
    });
    L.control.zoom({ position: "topright", zoomInTitle: "Acercar", zoomOutTitle: "Alejar" }).addTo(mapa);
    L.control.layers({ "Mapa oscuro (CARTO)": oscuro, "Mapa claro (CARTO)": claro, "Ortofoto PNOA (IGN)": orto }, null, { position: "topright" }).addTo(mapa);
    L.control.scale({ imperial: false, position: "bottomright" }).addTo(mapa);

    const capas = {};
    nucleos.forEach(function (n) {
      const conFicha = n.estado === "ficha";
      const m = L.circleMarker([n.lat, n.lng], {
        radius: conFicha ? 9 : 7,
        color: conFicha ? "#C23B21" : "#B8B3A3",
        weight: 2,
        fillColor: "#C23B21",
        fillOpacity: conFicha ? 1 : 0
      }).addTo(mapa);
      // El nombre también se puede pulsar: abre la misma tarjeta que el punto
      m.bindTooltip(n.nombre, { permanent: true, interactive: true, direction: "right", offset: [2, 0], className: "marcador-etiqueta " + n.estado });
      m.bindPopup(popup(n), {
        maxWidth: 280, minWidth: 280,
        // El mapa se desplaza para que la tarjeta no quede bajo la cabecera, el panel lateral ni la barra inferior
        autoPanPaddingTopLeft: L.point(window.innerWidth >= 992 ? 440 : 16, 100),
        autoPanPaddingBottomRight: L.point(16, window.innerWidth >= 992 ? 110 : 90)
      });
      // Zona pulsable invisible y más grande que el punto (44 px de diámetro, tamaño mínimo recomendado para el dedo)
      const zona = L.circleMarker([n.lat, n.lng], {
        radius: 22, stroke: false, fill: true, fillColor: "#000", fillOpacity: 0, className: "marcador-zona"
      }).addTo(mapa);
      zona.on("click", function () { m.openPopup(); });
      // Al pasar por el punto, la zona o el nombre, el punto crece y el nombre se subraya
      function resaltar(si) {
        m.setRadius((conFicha ? 9 : 7) + (si ? 3 : 0));
        const t = m.getTooltip() && m.getTooltip().getElement();
        if (t) t.classList.toggle("activo", si);
      }
      [m, zona].forEach(function (capa) {
        capa.on("mouseover", function () { resaltar(true); });
        capa.on("mouseout", function () { resaltar(false); });
      });
      function conectarNombre() {
        const t = m.getTooltip() && m.getTooltip().getElement();
        if (!t || t.dataset.conectado) return;
        t.dataset.conectado = "1";
        L.DomEvent.on(t, "click", function (e) { L.DomEvent.stop(e); m.openPopup(); });
        t.addEventListener("mouseenter", function () { resaltar(true); });
        t.addEventListener("mouseleave", function () { resaltar(false); });
      }
      conectarNombre();
      m.on("tooltipopen", conectarNombre);
      capas[n.id] = m;
    });

    const limites = L.latLngBounds(nucleos.map(function (n) { return [n.lat, n.lng]; }));
    function encuadrar() {
      const ancho = window.innerWidth;
      if (ancho >= 992) {
        mapa.fitBounds(limites, { paddingTopLeft: [460, 130], paddingBottomRight: [120, 150] });
      } else {
        mapa.fitBounds(limites, { paddingTopLeft: [30, 90], paddingBottomRight: [60, 200] });
      }
    }
    encuadrar();

    // Con poco zoom, los nombres de los núcleos por documentar se solapan: se muestran a partir del nivel 11
    function etiquetas() { mapa.getContainer().classList.toggle("zoom-lejos", mapa.getZoom() < 11); }
    mapa.on("zoomend", etiquetas);
    etiquetas();

    // Del listado al mapa
    document.querySelectorAll("[data-nucleo]").forEach(function (b) {
      b.addEventListener("click", function () {
        const m = capas[b.dataset.nucleo];
        if (!m) return;
        mapa.flyTo(m.getLatLng(), 13, { duration: reducido ? 0 : 0.8 });
        m.openPopup();
        if (panel && window.innerWidth < 992) panel.classList.add("plegado");
      });
    });
  }

  function pintarLista(nucleos) {
    const con = nucleos.filter(function (n) { return n.estado === "ficha"; });
    const sin = nucleos.filter(function (n) { return n.estado !== "ficha"; });
    document.getElementById("lista-nucleos").innerHTML = con.map(function (n, i) {
      // aria-label: sin él, el lector leería «01 · ArnedoTurruncún» de corrido.
      return '<li><a class="tarjeta-nucleo" href="' + esc(n.url) + '" aria-label="' + esc(n.nombre + ", ficha documental. " + n.municipio) + '">' +
        '<img src="/' + esc(n.foto) + '" alt="" width="64" height="48" loading="lazy">' +
        '<span><small>0' + (i + 1) + ' · ' + esc(n.municipio) + '</small><strong>' + esc(n.nombre) + '</strong></span></a></li>';
    }).join("");
    document.getElementById("lista-por-documentar").innerHTML = sin.map(function (n) {
      return '<li><button type="button" data-nucleo="' + esc(n.id) + '"><span class="punto-hueco" aria-hidden="true"></span>' +
        '<span>' + esc(n.nombre) + ' <span class="mun">· ' + esc(n.municipio) + '</span></span></button></li>';
    }).join("");
  }
})();

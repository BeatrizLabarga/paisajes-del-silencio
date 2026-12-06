/* Paisajes del Silencio · utilidades comunes */
(function () {
  "use strict";

  // Tipografía de titulares: mientras Fraunces no ha llegado, los titulares se
  // ocultan (ver «Carga de la tipografía» en estilos.css) para que no aparezcan
  // primero en Georgia y luego cambien. Si tarda más de 1,5 s, se muestran igual.
  window.fuentesListas = new Promise(function (resolver) {
    const html = document.documentElement;
    function listo() { html.classList.add("fuentes-listas"); resolver(); }
    if (!document.fonts || !document.fonts.load) { listo(); return; }
    Promise.race([
      Promise.all([document.fonts.load('700 1em "Fraunces"'), document.fonts.load('300 1em "Fraunces"')]),
      new Promise(function (r) { setTimeout(r, 1500); })
    ]).then(listo, listo);
  });

  // Insignia «Powered by Netlify»: en las cuentas gratuitas Netlify añade un
  // botón fijo abajo a la derecha (iframe #nl-badge-frame) que tapaba controles
  // de la web. No se oculta (es la atribución del alojamiento): cuando aparece,
  // se marca <html class="con-insignia"> y el CSS aparta de esa esquina lo nuestro.
  (function () {
    const html = document.documentElement;
    let estado = false;
    function comprobar() {
      const hay = !!document.getElementById("nl-badge-frame");
      if (hay === estado) return;
      estado = hay;
      html.classList.toggle("con-insignia", hay);
      window.dispatchEvent(new Event("resize"));   // la galería recalcula su recorrido
    }
    function vigilar() {
      comprobar();
      new MutationObserver(comprobar).observe(document.body, { childList: true });
    }
    if (document.body) vigilar(); else document.addEventListener("DOMContentLoaded", vigilar);
  })();

  // Menú en móvil
  document.addEventListener("click", function (e) {
    const boton = e.target.closest(".boton-menu");
    if (!boton) return;
    const nav = document.getElementById(boton.getAttribute("aria-controls"));
    const abierto = nav.classList.toggle("abierto");
    boton.setAttribute("aria-expanded", abierto ? "true" : "false");
  });

  // Escapa texto antes de insertarlo como HTML
  window.esc = function (s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  };

  // srcset para las imágenes preparadas con tools/preparar_fotos.py
  window.srcset = function (base) {
    return base + "-800.webp 800w, " + base + "-1600.webp 1600w";
  };
  window.src = function (base, lado) {
    return base + "-" + (lado || 1600) + ".webp";
  };

  // Etiqueta de estado de verificación
  // Convierte en enlaces las fuentes que tienen página web. «mapa» es { "texto de la fuente": "url" }.
  window.enlazarFuentes = function (texto, mapa) {
    const seguro = esc(texto);
    const claves = Object.keys(mapa || {}).sort(function (a, b) { return b.length - a.length; });
    if (!claves.length) return seguro;
    const patron = new RegExp(claves.map(function (k) { return esc(k).replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }).join("|"), "g");
    const porTexto = {};
    claves.forEach(function (k) { porTexto[esc(k)] = mapa[k]; });
    return seguro.replace(patron, function (m) {
      return '<a class="enlace-fuente" href="' + esc(porTexto[m]) + '" target="_blank" rel="noopener">' + m + '<span class="visually-hidden"> (se abre en una pestaña nueva)</span></a>';
    });
  };

  window.etiquetaEstado = function (estado) {
    const textos = {
      "confirmado": "Dato confirmado",
      "por-verificar": "Por verificar",
      "relato": "Relato tradicional · no verificable"
    };
    return '<span class="estado ' + esc(estado) + '">' + esc(textos[estado] || estado) + "</span>";
  };

  // Lectura segura de sessionStorage (puede fallar en algunos navegadores)
  window.almacen = {
    leer: function (k) { try { return window.sessionStorage.getItem(k); } catch (e) { return null; } },
    guardar: function (k, v) { try { window.sessionStorage.setItem(k, v); } catch (e) { /* sin almacenamiento */ } }
  };
})();

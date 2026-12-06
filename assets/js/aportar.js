/* Paisajes del Silencio · formularios de aportación (Netlify Forms) */
(function () {
  "use strict";
  const params = new URLSearchParams(window.location.search);
  const LIMITE = 8 * 1024 * 1024; // Netlify Forms acepta envíos de hasta 8 MB

  // Rellenar desde el mapa o desde una ficha
  const nombre = document.getElementById("nombre-pueblo");
  if (nombre && params.get("nucleo")) nombre.value = params.get("nucleo");
  const pueblo = document.getElementById("pueblo");
  if (pueblo && params.get("pueblo")) {
    const v = params.get("pueblo");
    Array.from(pueblo.options).forEach(function (o) { if (o.value === v) pueblo.value = v; });
  }

  // Control del tamaño de los archivos
  document.querySelectorAll('input[type="file"]').forEach(function (inp) {
    const aviso = document.getElementById(inp.id + "-aviso");
    inp.addEventListener("change", function () {
      let total = 0;
      Array.from(inp.files).forEach(function (f) { total += f.size; });
      const mb = (total / 1048576).toFixed(1).replace(".", ",");
      if (total > LIMITE) {
        inp.setCustomValidity("Los archivos suman " + mb + " MB. El máximo es 8 MB por envío.");
        aviso.textContent = "Los archivos suman " + mb + " MB y superan el máximo de 8 MB. Reduce su tamaño o envíalos en varias aportaciones.";
        aviso.classList.add("text-danger");
      } else {
        inp.setCustomValidity("");
        aviso.textContent = inp.files.length ? inp.files.length + " archivo(s) seleccionados · " + mb + " MB" : "";
        aviso.classList.remove("text-danger");
      }
    });
  });

  // Validación accesible con los mensajes del navegador
  document.querySelectorAll("form.formulario").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      if (!f.checkValidity()) {
        e.preventDefault();
        f.classList.add("was-validated");
        const primero = f.querySelector(":invalid");
        if (primero) primero.focus();
      }
    });
  });

  // Minimapa para marcar la ubicación del pueblo propuesto
  const mm = document.getElementById("minimapa");
  if (mm && window.L) {
    const lat = document.getElementById("latitud");
    const lng = document.getElementById("longitud");
    const mapa = L.map(mm, { scrollWheelZoom: false }).setView([42.27, -2.45], 9);
    L.tileLayer("https://basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}.png?key=cb1_5lfg_1_1b297aa820a74086d730f869", {
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>',
      subdomains: "abcd", maxZoom: 18
    }).addTo(mapa);
    let marca = null;
    function poner(ll) {
      if (marca) marca.setLatLng(ll); else marca = L.circleMarker(ll, { radius: 8, color: "#C23B21", fillColor: "#C23B21", fillOpacity: 1 }).addTo(mapa);
      lat.value = ll.lat.toFixed(5);
      lng.value = ll.lng.toFixed(5);
    }
    mapa.on("click", function (e) { poner(e.latlng); });
    [lat, lng].forEach(function (i) {
      i.addEventListener("change", function () {
        const a = parseFloat(lat.value.replace(",", ".")), b = parseFloat(lng.value.replace(",", "."));
        if (!isNaN(a) && !isNaN(b)) { poner(L.latLng(a, b)); mapa.setView([a, b], 12); }
      });
    });
  } else if (mm) {
    mm.innerHTML = '<p class="p-3 text-white small">El mapa no se ha podido cargar. Escribe las coordenadas o describe la ubicación.</p>';
  }
})();

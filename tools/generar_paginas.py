#!/usr/bin/env python3
"""
Genera las páginas HTML del sitio con una cabecera y un pie comunes.

Uso:  python3 tools/generar_paginas.py

Los contenidos de las fichas no están aquí: se leen en el navegador desde
data/fichas/*.json. Este script solo compone la estructura de cada página.
"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

FUENTES = ("https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,700;1,9..40,400"
           "&family=Fraunces:opsz,wght@9..144,700&family=IBM+Plex+Mono:wght@400;700&display=swap")
BOOTSTRAP_CSS = "https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
BOOTSTRAP_JS = "https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"
LEAFLET_CSS = "https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
LEAFLET_JS = "https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"

NAV = [("/", "Inicio"), ("/#mapa", "Mapa"), ("/proyecto.html", "El proyecto"), ("/fuentes.html", "Fuentes y créditos")]


def cabecera(actual, oscuro=False):
    enlaces = "".join(
        f'<li><a href="{u}"{" aria-current=\"page\"" if u == actual else ""}>{t}</a></li>' for u, t in NAV
    )
    enlaces += f'<li><a class="boton-aportar" href="/aportar/"{" aria-current=\"page\"" if actual == "/aportar/" else ""}>+ Aportar</a></li>'
    return f"""<header class="cabecera{' oscuro' if oscuro else ''}">
  <div class="contenedor">
    <a class="marca" href="/">Paisajes del Silencio</a>
    <button class="boton-menu" type="button" aria-controls="nav-principal" aria-expanded="false">Menú</button>
    <nav aria-label="Principal"><ul id="nav-principal" class="nav-principal">{enlaces}</ul></nav>
  </div>
</header>"""


PIE = """<footer class="pie">
  <div class="contenedor">
    <span>Paisajes del Silencio · Archivo documental digital · La Rioja</span>
    <span>TFM · Máster en Diseño y Producción Multimedia (UNIR) · Beatriz Labarga Fernández · 2026</span>
    <span><a href="/fuentes.html">Fuentes y créditos</a> · <a href="/privacidad.html">Privacidad</a></span>
  </div>
</footer>"""


def pagina(ruta, titulo, descripcion, cuerpo, actual="", clase_body="", atributos_body="",
           leaflet=False, scripts=(), oscuro=False, con_pie=True):
    css_leaflet = f'\n  <link rel="stylesheet" href="{LEAFLET_CSS}" crossorigin="">' if leaflet else ""
    js_leaflet = f'\n  <script src="{LEAFLET_JS}" crossorigin=""></script>' if leaflet else ""
    js = "".join(f'\n  <script src="{s}"></script>' for s in scripts)
    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titulo}</title>
  <meta name="description" content="{descripcion}">
  <meta name="theme-color" content="#121416">
  <meta property="og:title" content="{titulo}">
  <meta property="og:description" content="{descripcion}">
  <meta property="og:image" content="/img/archivo/turruncun-2005-pigmentoazul-1600.webp">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FUENTES}">
  <link rel="stylesheet" href="{BOOTSTRAP_CSS}">{css_leaflet}
  <link rel="stylesheet" href="/assets/css/estilos.css">
</head>
<body class="{clase_body}"{atributos_body}>
  <a class="saltar-contenido" href="#contenido">Saltar al contenido</a>
  {cabecera(actual, oscuro)}
{cuerpo}
  {PIE if con_pie else ""}
  <script src="{BOOTSTRAP_JS}"></script>{js_leaflet}
  <script src="/assets/js/comun.js"></script>{js}
</body>
</html>
"""
    destino = RAIZ / ruta
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")
    print("  ✓", ruta)


# ------------------------------------------------------------------ Inicio
INICIO = """  <div id="intro" class="intro" role="dialog" aria-label="Presentación">
    <div>
      <p class="etiqueta">Archivo territorial / La Rioja</p>
      <h1 class="titular" data-texto="Paisajes|del Silencio">Paisajes<br>del Silencio</h1>
      <p class="subtitulo">Turruncún · Luezas · y otros lugares por documentar</p>
    </div>
    <div class="progreso" aria-hidden="true"></div>
    <button class="saltar" type="button">Saltar intro →</button>
  </div>

  <main id="contenido">
    <div id="mapa" role="region" aria-label="Mapa de los núcleos documentados y por documentar"></div>

    <section id="panel-nucleos" class="panel-nucleos plegado" aria-labelledby="titulo-panel">
      <button class="asa" type="button" aria-expanded="false" aria-controls="panel-nucleos"><span class="visually-hidden">Desplegar el listado</span></button>
      <p class="etiqueta">Archivo territorial / La Rioja / 2026</p>
      <h1 id="titulo-panel" class="titular" tabindex="-1">Paisajes del Silencio</h1>
      <p class="intro-panel">Un archivo documental para explorar núcleos rurales de La Rioja a través de sus paisajes, su memoria y las huellas materiales de su transformación. Pulsa un punto del mapa para abrir su ficha.</p>
      <p class="etiqueta mt-3">Con ficha documental</p>
      <ul id="lista-nucleos" class="lista-nucleos"></ul>
      <p class="etiqueta">Por documentar</p>
      <ul id="lista-por-documentar" class="lista-por-documentar"></ul>
      <p class="small mb-2">Las fichas nuevas se publican cuando la información está contrastada. ¿Conoces alguno de estos lugares?</p>
      <a class="boton claro" href="/aportar/">Aportar información →</a>
      <div class="leyenda" aria-hidden="true"><span><i class="con"></i>Con ficha documental</span><span><i class="sin"></i>Localizado · por documentar</span></div>
    </section>

    <nav class="barra-inferior" aria-label="Accesos rápidos">
      <div class="grupo">
        <a class="boton claro" href="/turruncun.html">01 Turruncún →</a>
        <a class="boton claro" href="/luezas.html">02 Luezas →</a>
        <a class="boton secundario" style="color:var(--papel);border-color:var(--polvo)" href="/proyecto.html">El proyecto</a>
      </div>
      <a class="boton" style="background:var(--oxido);border-color:var(--oxido)" href="/aportar/pueblo-nuevo.html">+ Aportar un pueblo</a>
    </nav>
  </main>"""

# ------------------------------------------------------------------ Ficha
def ficha(id_, nombre):
    pagina(f"{id_}.html", f"{nombre} · Paisajes del Silencio",
           f"Ficha documental de {nombre} (La Rioja): historia, origen del nombre, cronología, patrimonio, fotografías y fuentes.",
           f"""  <main id="contenido">
    <div id="ficha" aria-live="polite"><div class="contenedor"><p class="mt-5 meta">Cargando la ficha de {nombre}…</p></div></div>
    <noscript><div class="contenedor"><p>Esta ficha necesita JavaScript para mostrarse.</p></div></noscript>
  </main>""", atributos_body=f' data-ficha="{id_}"', scripts=("/assets/js/ficha.js",))


# ------------------------------------------------------------------ Aportar
APORTAR = """  <main id="contenido">
    <header class="cabecera-pagina contenedor">
      <div class="folio-editorial"><span>Aportaciones / Archivo abierto</span><span>07 / Paisajes del Silencio</span></div>
      <h1 class="titular titular-xl">Aporta a la memoria<br>del territorio</h1>
      <p class="bajada">Este archivo crece con lo que saben quienes conocen estos lugares. Puedes proponer un pueblo que todavía no aparece o completar la ficha de uno que ya está documentado.</p>
    </header>
    <div class="contenedor">
      <div class="row g-4 mb-5">
        <div class="col-md-6"><article class="opcion-aportar tarjeta-clicable">
          <p class="etiqueta">01 / Un pueblo nuevo</p>
          <h2 class="titular">Quiero aportar un pueblo abandonado</h2>
          <p>¿Conoces un núcleo despoblado de La Rioja que no tiene ficha? Indícanos dónde está y comparte lo que sepas: su historia, cuándo se dejó de habitar, fotografías o documentos.</p>
          <a class="boton enlace-principal" href="/aportar/pueblo-nuevo.html">Empezar →</a>
        </article></div>
        <div class="col-md-6"><article class="opcion-aportar tarjeta-clicable">
          <p class="etiqueta">02 / Un pueblo con ficha</p>
          <h2 class="titular">Quiero aportar información a un pueblo con ficha</h2>
          <p>Fotografías, documentos, recuerdos o correcciones sobre Turruncún o Luezas. Todo suma para completar su historia.</p>
          <a class="boton enlace-principal" href="/aportar/pueblo-con-ficha.html">Elegir pueblo →</a>
        </article></div>
      </div>
      <h2 class="etiqueta mt-5 mb-4" style="color:var(--tinta)">Cómo tratamos tu aportación</h2>
      <ol class="pasos-verificacion">
        <li><h3 class="titular">Recibimos</h3><p>Tu aportación llega al equipo del archivo. No se publica de forma automática.</p></li>
        <li><h3 class="titular">Comprobamos</h3><p>Contrastamos la información con fuentes documentales (censos del INE, PARES, IDERioja, bibliografía) y revisamos los permisos de las imágenes.</p></li>
        <li><h3 class="titular">Te contactamos y publicamos</h3><p>Nos ponemos en contacto contigo si necesitamos ampliar algo. Si se publica, aparece con su procedencia y, si quieres, con tu nombre en los créditos.</p></li>
      </ol>
    </div>
  </main>"""

AVISO = """<div class="aviso-verificacion"><strong>Antes de publicar</strong>La información que envíes se comprobará antes de incorporarse al archivo. Nos pondremos en contacto contigo si necesitamos aclarar algún dato. Gracias por tu aportación.</div>"""

PROCEDENCIA = """<div class="col-md-6"><label for="procedencia">Procedencia de la información *</label>
            <select id="procedencia" name="procedencia" class="form-select" required>
              <option value="">Selecciona…</option><option>Recuerdo propio</option><option>Recuerdo familiar</option>
              <option>Documento o fotografía de archivo familiar</option><option>Libro, artículo o web</option><option>Archivo o institución</option><option>Otra</option>
            </select></div>
          <div class="col-md-6"><label for="referencia">Referencia</label>
            <input id="referencia" name="referencia" class="form-control" placeholder="Libro, enlace, archivo o persona (opcional)"></div>"""

ARCHIVOS = """<div class="zona-archivos">
            <label for="archivos" class="mb-2">Fotografías o documentos</label>
            <input id="archivos" name="archivos" type="file" class="form-control" accept="image/jpeg,image/png,application/pdf" multiple aria-describedby="archivos-ayuda archivos-aviso">
            <p id="archivos-ayuda" class="form-text mb-0 mt-2">JPG, PNG o PDF · máximo 8 MB en total por envío. Si tienes más, haz varias aportaciones.</p>
            <p id="archivos-aviso" class="form-text mb-0" aria-live="polite"></p>
          </div>"""

DATOS = """<div class="row g-3">
            <div class="col-md-6"><label for="nombre">Nombre *</label><input id="nombre" name="nombre" class="form-control" autocomplete="name" required></div>
            <div class="col-md-6"><label for="correo">Correo electrónico *</label><input id="correo" name="correo" type="email" class="form-control" autocomplete="email" required aria-describedby="correo-ayuda">
              <p id="correo-ayuda" class="form-text">Solo lo usaremos para contactarte sobre esta aportación.</p></div>
          </div>
          <div class="form-check mt-3"><input class="form-check-input" type="checkbox" id="creditos" name="creditos" value="si"><label class="form-check-label" for="creditos">Quiero que mi nombre aparezca en los créditos si se publica la aportación.</label></div>
          <div class="form-check mt-2"><input class="form-check-input" type="checkbox" id="privacidad" name="privacidad" value="acepto" required><label class="form-check-label" for="privacidad">He leído y acepto la <a href="/privacidad.html" target="_blank" rel="noopener">política de privacidad</a>. *</label></div>"""


def formulario(ruta, nombre_form, titulo, intro, pasos, campos, leaflet=False):
    indice = "".join(f"<li><span>0{i+1}</span>{p}</li>" for i, p in enumerate(pasos))
    pagina(ruta, f"{titulo} · Paisajes del Silencio", intro, f"""  <main id="contenido">
    <header class="cabecera-pagina contenedor">
      <p class="meta"><a href="/aportar/">← Volver a aportaciones</a></p>
      <div class="folio-editorial"><span>Aportación / {nombre_form.replace('-', ' ')}</span><span>Paisajes del Silencio</span></div>
      <h1 class="titular titular-l mt-3">{titulo}</h1>
      <p class="bajada">{intro}</p>
    </header>
    <div class="contenedor">
      <div class="row g-5">
        <div class="col-lg-3 order-lg-1"><div class="columna-pegajosa"><ol class="indice-pasos">{indice}</ol>{AVISO}</div></div>
        <div class="col-lg-8 offset-lg-1 order-lg-2">
          <form class="formulario" name="{nombre_form}" method="POST" action="/aportar/gracias.html" enctype="multipart/form-data"
                data-netlify="true" netlify-honeypot="campo-bot" novalidate>
            <input type="hidden" name="form-name" value="{nombre_form}">
            <p class="campo-oculto"><label>No rellenes este campo: <input name="campo-bot" tabindex="-1" autocomplete="off"></label></p>
{campos}
            <div class="d-flex flex-wrap gap-3 align-items-center">
              <button class="boton" type="submit">Enviar aportación →</button>
              <span class="form-text">Los campos con * son obligatorios.</span>
            </div>
          </form>
        </div>
      </div>
    </div>
  </main>""", actual="/aportar/", leaflet=leaflet, scripts=("/assets/js/aportar.js",))


CAMPOS_NUEVO = f"""            <fieldset>
              <legend><span>01</span>El lugar</legend>
              <div class="row g-3">
                <div class="col-md-6"><label for="nombre-pueblo">Nombre del pueblo *</label><input id="nombre-pueblo" name="pueblo" class="form-control" placeholder="Ej.: Treguajantes" required></div>
                <div class="col-md-6"><label for="municipio">Municipio al que pertenece hoy *</label><input id="municipio" name="municipio" class="form-control" placeholder="Ej.: Soto en Cameros" required></div>
                <div class="col-12"><span class="rotulo" id="ubicacion-rotulo">Ubicación</span>
                  <div id="minimapa" class="minimapa" role="application" aria-labelledby="ubicacion-rotulo" aria-describedby="ubicacion-ayuda"></div>
                  <p id="ubicacion-ayuda" class="form-text">Pulsa en el mapa para marcar el punto o escribe las coordenadas. Si no sabes el punto exacto, marca una posición aproximada: la verificaremos con la cartografía de IDERioja.</p></div>
                <div class="col-md-6"><label for="latitud">Latitud</label><input id="latitud" name="latitud" class="form-control" inputmode="decimal" placeholder="42,2650"></div>
                <div class="col-md-6"><label for="longitud">Longitud</label><input id="longitud" name="longitud" class="form-control" inputmode="decimal" placeholder="−2,4350"></div>
              </div>
            </fieldset>
            <fieldset>
              <legend><span>02</span>Lo que sabes</legend>
              <div class="row g-3">
                <div class="col-12"><label for="abandono">¿Cuándo dejó de estar habitado?</label>
                  <select id="abandono" name="abandono" class="form-select"><option value="">Selecciona…</option><option>Antes de 1900</option><option>1900–1950</option><option>1950–1980</option><option>Después de 1980</option><option>Sigue habitado de forma estacional</option><option>No lo sé</option></select></div>
                <div class="col-12"><label for="historia">Historia y memoria *</label>
                  <textarea id="historia" name="historia" class="form-control" rows="6" required aria-describedby="historia-ayuda" placeholder="Qué recuerdas o sabes del lugar: cómo se vivía, a qué se dedicaban, por qué se marchó la gente, qué queda en pie…"></textarea>
                  <p id="historia-ayuda" class="form-text">Puedes escribir en primera persona. Indica si es un recuerdo propio, familiar o algo que has leído.</p></div>
                {PROCEDENCIA}
              </div>
            </fieldset>
            <fieldset>
              <legend><span>03</span>Imágenes y documentos</legend>
              {ARCHIVOS}
              <div class="row g-3 mt-1">
                <div class="col-md-6"><label for="autoria">Autoría de las imágenes</label><input id="autoria" name="autoria" class="form-control" placeholder="Nombre de quien hizo la foto"></div>
                <div class="col-md-6"><label for="fecha-aprox">Fecha aproximada</label><input id="fecha-aprox" name="fecha-aproximada" class="form-control" placeholder="Ej.: década de 1960"></div>
                <div class="col-12"><label for="licencia">Condiciones de uso</label>
                  <select id="licencia" name="licencia" class="form-select"><option>Permito su uso en el archivo con mención de autoría (CC BY 4.0)</option><option>Permito su uso solo en este archivo, sin cederla a terceros</option><option>Solo para consulta del equipo; no publicar</option></select></div>
              </div>
              <div class="form-check mt-3"><input class="form-check-input" type="checkbox" id="permiso" name="permiso-imagenes" value="si"><label class="form-check-label" for="permiso">Soy autor/a de las imágenes o tengo permiso de su autor/a para compartirlas.</label></div>
            </fieldset>
            <fieldset>
              <legend><span>04</span>Tus datos</legend>
              {DATOS}
            </fieldset>"""

CAMPOS_FICHA = f"""            <fieldset>
              <legend><span>01</span>El pueblo</legend>
              <div class="row g-3">
                <div class="col-md-6"><label for="pueblo">Pueblo *</label>
                  <select id="pueblo" name="pueblo" class="form-select" required><option value="">Selecciona…</option><option>Turruncún</option><option>Luezas</option></select></div>
                <div class="col-md-6"><label for="parte">Parte de la ficha</label>
                  <select id="parte" name="parte-de-la-ficha" class="form-select"><option>Historia y evolución</option><option>Patrimonio</option><option>Origen del nombre</option><option>Cronología</option><option>Archivo fotográfico</option><option>Vida cotidiana y territorio</option><option>Otra</option></select></div>
                <div class="col-12"><span class="rotulo" id="tipo-rotulo">Tipo de aportación *</span>
                  <div class="chips" role="radiogroup" aria-labelledby="tipo-rotulo">
                    <input type="radio" id="t1" name="tipo" value="Fotografía" required><label for="t1">Fotografía</label>
                    <input type="radio" id="t2" name="tipo" value="Documento"><label for="t2">Documento</label>
                    <input type="radio" id="t3" name="tipo" value="Recuerdo o testimonio"><label for="t3">Recuerdo o testimonio</label>
                    <input type="radio" id="t4" name="tipo" value="Corrección de un dato"><label for="t4">Corrección de un dato</label>
                  </div></div>
              </div>
            </fieldset>
            <fieldset>
              <legend><span>02</span>Tu aportación</legend>
              <div class="row g-3">
                <div class="col-12"><label for="descripcion">Descripción *</label>
                  <textarea id="descripcion" name="descripcion" class="form-control" rows="6" required aria-describedby="descripcion-ayuda" placeholder="Ej.: Mi abuela nació en Turruncún en 1931. Recuerdo que contaba que la escuela…"></textarea>
                  <p id="descripcion-ayuda" class="form-text">Si corriges un dato, indica cuál y de dónde procede la información correcta.</p></div>
                {PROCEDENCIA}
                <div class="col-12">{ARCHIVOS}</div>
              </div>
              <div class="form-check mt-3"><input class="form-check-input" type="checkbox" id="permiso" name="permiso-imagenes" value="si"><label class="form-check-label" for="permiso">Soy autor/a de las imágenes o tengo permiso de su autor/a para compartirlas.</label></div>
            </fieldset>
            <fieldset>
              <legend><span>03</span>Tus datos</legend>
              {DATOS}
            </fieldset>"""

GRACIAS = """  <main id="contenido" class="contenedor confirmacion">
    <div class="check" aria-hidden="true">✓</div>
    <p class="etiqueta">Aportación recibida</p>
    <h1 class="titular titular-l">Gracias por tu aportación</h1>
    <p class="bajada mx-auto" style="max-width:760px">Hemos recibido tu información. Antes de publicarla, la comprobaremos y la contrastaremos con fuentes documentales. Nos pondremos en contacto contigo en el correo que nos has indicado cuando la hayamos revisado.</p>
    <div class="d-flex flex-wrap justify-content-center gap-3 mt-4">
      <a class="boton" href="/">Volver al mapa →</a>
      <a class="boton secundario" href="/aportar/">Hacer otra aportación</a>
    </div>
  </main>"""

PROYECTO = """  <main id="contenido">
    <header class="cabecera-pagina contenedor">
      <div class="folio-editorial"><span>El proyecto</span><span>05 / Paisajes del Silencio</span></div>
      <h1 class="titular titular-xl">El proyecto</h1>
      <p class="bajada">Un archivo documental digital que registra y contextualiza núcleos rurales despoblados de La Rioja mediante cartografía, fotografía y fuentes identificables.</p>
    </header>
    <div class="contenedor">
      <div class="row g-5">
        <div class="col-lg-7 texto-lectura">
          <section class="mb-5"><div class="filete"></div><h2 class="titular titular-m">01 / Propósito</h2>
            <p>Organizar materiales dispersos (censos, documentos de archivo, bibliografía, cartografía y fotografía) en fichas comparables que permitan consultar la localización, la evolución histórica, el patrimonio y el registro fotográfico de cada lugar sin separar ninguna imagen de su contexto.</p></section>
          <section class="mb-5"><div class="filete"></div><h2 class="titular titular-m">02 / Metodología</h2>
            <ol><li>Selección y delimitación de los casos.</li><li>Consulta de fuentes históricas, estadísticas y cartográficas.</li><li>Trabajo de campo, registro y catalogación fotográfica.</li><li>Arquitectura de información y diseño de la interfaz en dos iteraciones.</li><li>Desarrollo web y evaluación con usuarios.</li></ol></section>
          <section class="mb-5"><div class="filete"></div><h2 class="titular titular-m">03 / Alcance y límites</h2>
            <p>El archivo documenta en profundidad dos núcleos, Turruncún (Arnedo) y Luezas (Soto en Cameros), que muestran dos trayectorias distintas de la despoblación. El mapa sitúa otros lugares despoblados como «por documentar»: son la vía de ampliación del archivo.</p>
            <p>No pretende ser un inventario exhaustivo de La Rioja ni sustituir a los archivos institucionales. Cada dato indica su fuente y su estado: <em>dato confirmado</em>, <em>por verificar</em> o <em>relato tradicional</em>. Las cifras de población corresponden a los antiguos municipios y a los años indicados.</p></section>
          <section class="mb-5"><div class="filete"></div><h2 class="titular titular-m">04 / Autoría</h2>
            <p>Trabajo Fin de Máster de Beatriz Labarga Fernández en el Máster Universitario en Diseño y Producción Multimedia de la Universidad Internacional de La Rioja (UNIR), 2026. Dirección: Nicolas Andres Gualtieri.</p>
            <p>Diseño en Figma. Web estática con HTML, CSS, JavaScript, Bootstrap 5 y Leaflet. Tipografías Fraunces, DM Sans e IBM Plex Mono (SIL Open Font License).</p></section>
        </div>
        <div class="col-lg-4 offset-lg-1">
          <figure class="m-0"><img src="/img/archivo/luezas-2005-vista-800.webp" alt="Vista de Luezas de Cameros en 2005." loading="lazy">
            <figcaption class="pie-foto"><p class="meta">Luezas, 2005 · Luezas, Wikimedia Commons · CC BY-SA 4.0</p></figcaption></figure>
          <div class="llamada-aportar tarjeta-clicable mt-4"><p>¿Conoces alguno de estos lugares?</p><a class="boton enlace-principal" href="/aportar/">Aportar →</a></div>
        </div>
      </div>
    </div>
  </main>"""

FUENTES_HTML = """  <main id="contenido">
    <header class="cabecera-pagina contenedor">
      <div class="folio-editorial"><span>Transparencia / Trazabilidad</span><span>06 / Paisajes del Silencio</span></div>
      <h1 class="titular titular-xl">Fuentes y créditos</h1>
      <p class="bajada">La documentación debe poder consultarse, rastrearse y contextualizarse.</p>
    </header>
    <div class="contenedor">
      <section class="mb-5"><div class="filete"></div><h2 class="titular titular-m">01 / Criterios de documentación</h2>
        <p class="texto-lectura">Cada registro indica procedencia, autoría, fecha, escala territorial, localización, licencia, estado de verificación y fecha de consulta. Los campos no disponibles se señalan como «no consta» o «pendiente». La plataforma distingue datos confirmados, cuestiones por verificar y relatos tradicionales, y no publica testimonios, imágenes ni datos personales sin revisar su procedencia y sus condiciones de uso.</p>
        <div class="d-flex flex-wrap gap-2 mt-3"><span class="estado confirmado">Dato confirmado</span><span class="estado por-verificar">Por verificar</span><span class="estado relato">Relato tradicional · no verificable</span></div>
      </section>

      <section class="mb-5"><div class="filete"></div><h2 class="titular titular-m">02 / Créditos de las imágenes</h2>
        <div class="table-responsive"><table class="tabla-creditos">
          <thead><tr><th><span class="visually-hidden">Miniatura</span></th><th>Imagen</th><th>Autoría</th><th class="ocultar-movil">Fecha</th><th>Licencia</th><th class="ocultar-movil">Fuente</th></tr></thead>
          <tbody>
            <tr><td><img src="/img/archivo/turruncun-2005-pigmentoazul-800.webp" alt=""></td><td>Turruncún, vista del núcleo</td><td>Pigmentoazul</td><td class="ocultar-movil">2005</td><td><a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="license noopener">CC BY-SA 4.0</a></td><td class="ocultar-movil"><a href="https://commons.wikimedia.org/wiki/File:02-DSCN6204-2005.jpg" rel="noopener">Wikimedia Commons</a></td></tr>
            <tr><td><img src="/img/archivo/turruncun-2015-garcia-800.webp" alt=""></td><td>Turruncún. La Rioja</td><td>Miguel Ángel García</td><td class="ocultar-movil">2015</td><td><a href="https://creativecommons.org/licenses/by/2.0/" rel="license noopener">CC BY 2.0</a></td><td class="ocultar-movil"><a href="https://commons.wikimedia.org/wiki/File:Turrunc%C3%BAn._La_Rioja._(17871810285).jpg" rel="noopener">Wikimedia Commons</a></td></tr>
            <tr><td><img src="/img/archivo/patac-1923-cortes-geologicos-800.webp" alt=""></td><td>Préjano y Turruncún: cortes geológicos</td><td>Ignacio Patac</td><td class="ocultar-movil">1923</td><td><a href="https://creativecommons.org/publicdomain/mark/1.0/" rel="license noopener">Dominio público (PDM 1.0)</a></td><td class="ocultar-movil"><a href="http://hdl.handle.net/10651/47995" rel="noopener">RUO, Universidad de Oviedo</a></td></tr>
            <tr><td><img src="/img/archivo/luezas-2005-vista-800.webp" alt=""></td><td>Vista de Luezas de Cameros</td><td>Luezas</td><td class="ocultar-movil">2005</td><td><a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="license noopener">CC BY-SA 4.0</a></td><td class="ocultar-movil"><a href="https://commons.wikimedia.org/wiki/File:Vista_luezas.JPG" rel="noopener">Wikimedia Commons</a></td></tr>
            <tr><td><img src="/img/archivo/luezas-iglesia-lacalle-800.webp" alt=""></td><td>Iglesia de Nuestra Señora de la Asunción de Luezas</td><td>Miguel Lacalle Labado</td><td class="ocultar-movil">s. f.</td><td><a href="https://creativecommons.org/licenses/by/4.0/" rel="license noopener">CC BY 4.0</a></td><td class="ocultar-movil"><a href="https://commons.wikimedia.org/wiki/File:Iglesia_de_Nuestra_Se%C3%B1ora_de_la_Asunci%C3%B3n_de_Luezas_(La_Rioja,_Espa%C3%B1a).jpg" rel="noopener">Wikimedia Commons</a></td></tr>
            <tr><td><img src="/img/archivo/luezas-ermita-royuela-juanma232-800.webp" alt=""></td><td>Ermita de Royuela</td><td>Juanma232</td><td class="ocultar-movil">s. f.</td><td><a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="license noopener">CC BY-SA 4.0</a></td><td class="ocultar-movil"><a href="https://commons.wikimedia.org/wiki/File:Ermita_de_Royuela-Luezas-20086.jpg" rel="noopener">Wikimedia Commons</a></td></tr>
            <tr><td></td><td>Fotografías de Turruncún y Luezas (código de catálogo en cada pie)</td><td>Beatriz Labarga Fernández</td><td class="ocultar-movil">2026</td><td><a href="https://creativecommons.org/licenses/by/4.0/" rel="license noopener">CC BY 4.0</a></td><td class="ocultar-movil">Archivo propio</td></tr>
          </tbody></table></div>
        <p class="small mt-3">Las imágenes de Wikimedia Commons con licencia CC BY-SA se reproducen sin modificaciones, salvo el reescalado y el recorte de encuadre para la web.</p>
      </section>

      <section class="mb-5"><div class="filete"></div><h2 class="titular titular-m">03 / Fuentes consultadas</h2>
        <div class="row g-5">
          <div class="col-lg-6"><p class="etiqueta">Estadística, archivo y legislación</p><ul class="lista-fuentes">
            <li>Instituto Nacional de Estadística (INE). <em>Alteraciones de los municipios en los Censos de Población desde 1842</em>: población de derecho de los antiguos municipios de Turruncún y Luezas.</li>
            <li>Portal de Archivos Españoles (PARES). Autoridad de lugar «Turruncún»: coordenadas e incorporación a Arnedo.</li>
            <li>Decreto 1423/1975, de 30 de mayo, por el que se aprueba la incorporación del Municipio de Turruncún al de Arnedo (Logroño). <em>BOE</em>, 28 de junio de 1975.</li>
            <li>Goicolea Julián, F. J. (2007). Arnedo a fines del Medievo e inicios de la Edad Moderna. <em>Historia. Instituciones. Documentos</em>, 34, 117–146.</li>
            <li>Calvo Torre, R. (2019). <em>Luezas y Trevijano</em>. Instituto de Estudios Riojanos.</li>
            <li>Ayuntamiento de Soto en Cameros. <em>Historia: Soto y sus pedanías</em>.</li>
          </ul></div>
          <div class="col-lg-6"><p class="etiqueta">Patrimonio, cartografía y prensa</p><ul class="lista-fuentes">
            <li>Hispania Nostra. Lista Roja del Patrimonio: Iglesia de Santa María de Turruncún; Iglesia de la Asunción de Luezas. Campaña de micromecenazgo para la iglesia de Luezas.</li>
            <li>Asociación de Amigos de Luezas de Cameros. luezas.es (historia, proyecto y asociación).</li>
            <li>IDERioja, Infraestructura de Datos Espaciales del Gobierno de La Rioja: contraste cartográfico.</li>
            <li>Cartografía base: © OpenStreetMap contributors © CARTO. Ortofoto PNOA © Instituto Geográfico Nacional.</li>
            <li>Pueblos del Olvido (2020); Noticias de Navarra (2024); Nuevecuatrouno (2025, 2026); Wikipedia. Fuentes divulgativas: sus datos se marcan como «por verificar».</li>
          </ul></div>
        </div>
      </section>
    </div>
  </main>"""

PRIVACIDAD = """  <main id="contenido" class="contenedor">
    <header class="cabecera-pagina"><h1 class="titular titular-l">Política de privacidad</h1>
      <p class="bajada">Cómo se tratan los datos que envías en los formularios de aportación.</p></header>
    <div class="texto-lectura">
      <h2 class="titular titular-s mt-4">Responsable</h2><p>Beatriz Labarga Fernández, autora del proyecto académico Paisajes del Silencio. Contacto: <a href="mailto:info@paisajesdelsilencio.com">info@paisajesdelsilencio.com</a>.</p>
      <h2 class="titular titular-s mt-4">Qué datos y para qué</h2><p>Nombre, correo electrónico y el contenido de la aportación (textos, imágenes y documentos). Se usan solo para revisar la aportación, contactar contigo si hace falta aclarar algo y, si se publica, mencionar tu nombre en los créditos cuando lo hayas autorizado.</p>
      <h2 class="titular titular-s mt-4">Base legal</h2><p>Tu consentimiento, que das al marcar la casilla del formulario. Puedes retirarlo en cualquier momento.</p>
      <h2 class="titular titular-s mt-4">Dónde se guardan</h2><p>Los envíos se almacenan en el servicio de formularios de Netlify, el proveedor de alojamiento de la web. No se ceden a terceros ni se usan con fines comerciales.</p>
      <h2 class="titular titular-s mt-4">Cuánto tiempo</h2><p>Mientras dure el proyecto académico o hasta que pidas su supresión.</p>
      <h2 class="titular titular-s mt-4">Tus derechos</h2><p>Puedes pedir el acceso, la rectificación o la supresión de tus datos escribiendo a <a href="mailto:info@paisajesdelsilencio.com">info@paisajesdelsilencio.com</a>. También puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>
    </div>
  </main>"""

NO_ENCONTRADA = """  <main id="contenido" class="contenedor confirmacion">
    <p class="etiqueta">Error 404</p>
    <h1 class="titular titular-l">Esta página no existe</h1>
    <p class="bajada mx-auto">Quizá se ha movido o la dirección no es correcta.</p>
    <a class="boton mt-4" href="/">Volver al mapa →</a>
  </main>"""


def main():
    pagina("index.html", "Paisajes del Silencio · Archivo documental de pueblos despoblados de La Rioja",
           "Archivo documental digital sobre núcleos despoblados de La Rioja: mapa interactivo, fichas de Turruncún y Luezas, fotografías y fuentes.",
           INICIO, actual="/", clase_body="pagina-mapa", leaflet=True, scripts=("/assets/js/mapa.js",), oscuro=True, con_pie=False)
    ficha("turruncun", "Turruncún")
    ficha("luezas", "Luezas")
    pagina("aportar/index.html", "Aportar · Paisajes del Silencio",
           "Propón un pueblo abandonado de La Rioja o aporta fotografías, documentos y recuerdos a una ficha.", APORTAR, actual="/aportar/")
    formulario("aportar/pueblo-nuevo.html", "pueblo-nuevo", "Aportar un pueblo abandonado",
               "Ayúdanos a localizar y documentar un núcleo despoblado de La Rioja que todavía no tiene ficha en el archivo.",
               ["El lugar", "Lo que sabes", "Imágenes y documentos", "Tus datos"], CAMPOS_NUEVO, leaflet=True)
    formulario("aportar/pueblo-con-ficha.html", "aportacion-ficha", "Aportar información a un pueblo",
               "Completa o corrige la ficha de un lugar ya documentado con fotografías, documentos o recuerdos.",
               ["El pueblo", "Tu aportación", "Tus datos"], CAMPOS_FICHA)
    pagina("aportar/gracias.html", "Gracias · Paisajes del Silencio", "Aportación recibida.", GRACIAS, actual="/aportar/")
    pagina("proyecto.html", "El proyecto · Paisajes del Silencio",
           "Propósito, metodología, alcance y autoría del archivo documental Paisajes del Silencio.", PROYECTO, actual="/proyecto.html")
    pagina("fuentes.html", "Fuentes y créditos · Paisajes del Silencio",
           "Fuentes documentales, criterios de verificación y créditos de las imágenes.", FUENTES_HTML, actual="/fuentes.html")
    pagina("privacidad.html", "Privacidad · Paisajes del Silencio", "Política de privacidad de los formularios de aportación.", PRIVACIDAD)
    pagina("404.html", "Página no encontrada · Paisajes del Silencio", "Página no encontrada.", NO_ENCONTRADA)


if __name__ == "__main__":
    main()

# Paisajes del Silencio · web

Archivo documental digital de pueblos despoblados de La Rioja.
Trabajo Fin de Máster · Máster Universitario en Diseño y Producción Multimedia (UNIR) · Beatriz Labarga Fernández · 2026.

Web estática: HTML5, CSS3, JavaScript, Bootstrap 5 y Leaflet. Se publica en Netlify desde este repositorio de GitHub.

## Estructura

```
index.html              Inicio: intro animada y mapa a pantalla completa (Leaflet)
turruncun.html          Ficha de Turruncún  ┐ misma plantilla: la página lee
luezas.html             Ficha de Luezas     ┘ data/fichas/<núcleo>.json
aportar/                Aportaciones: elegir tipo, dos formularios (Netlify Forms) y confirmación
proyecto.html           El proyecto
fuentes.html            Fuentes y créditos
privacidad.html         Política de privacidad de los formularios
data/nucleos.json       Núcleos del mapa (con ficha y por documentar) y sus coordenadas
data/fichas/*.json      Contenido de cada ficha: textos, cronología, fuentes, estados, fotos
assets/css/estilos.css  Sistema visual (colores, tipografías, retícula)
assets/js/              comun.js · mapa.js · ficha.js · aportar.js
img/archivo/            Imágenes externas (Wikimedia Commons, RUO) en WebP
img/fotos/              Fotografías propias en WebP, con su código de catálogo como nombre
tools/                  Scripts de mantenimiento (no se usan en la web publicada)
```

## Cambiar o añadir contenido

- **Textos y datos de una ficha:** editar `data/fichas/turruncun.json` o `luezas.json`.
  Cada hito de la cronología lleva `estado`: `confirmado`, `por-verificar` o `relato`.
- **Un núcleo nuevo con ficha:** crear su JSON en `data/fichas/`, añadirlo a `data/nucleos.json`
  con `"estado": "ficha"` y crear su página copiando `luezas.html` (cambiar `data-ficha`).
- **Estructura de las páginas** (cabecera, pie, formularios): se genera con
  `python3 tools/generar_paginas.py`.

## Fotografías

Las fotografías propias se nombran con su código de catálogo (p. ej. `IMG_9731`).
Para sustituirlas por las versiones editadas en Lightroom:

```
python3 tools/preparar_fotos.py CARPETA_CON_LAS_FOTOS_EXPORTADAS
```

El script genera `NOMBRE-800.webp` y `NOMBRE-1600.webp` en `img/fotos/` (sin datos GPS).
No hace falta tocar el código ni los JSON.

## Publicación

Netlify publica la carpeta raíz tal cual (ver `netlify.toml`); no hay compilación.
Los formularios de `aportar/` usan Netlify Forms: hay que activar
«Form detection» en el panel de Netlify (Forms) la primera vez.

## Créditos

Cartografía base © OpenStreetMap contributors © CARTO · Ortofoto PNOA © IGN.
Imágenes externas: ver `fuentes.html`. Fotografías propias: CC BY 4.0.
Tipografías Fraunces, DM Sans e IBM Plex Mono (SIL Open Font License).
Bootstrap (MIT) · Leaflet (BSD-2-Clause).

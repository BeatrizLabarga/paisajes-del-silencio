#!/usr/bin/env python3
"""
Prepara las fotografías para la web.

Uso:
    python3 tools/preparar_fotos.py CARPETA_ORIGEN [--destino img/fotos]

Para cada imagen de CARPETA_ORIGEN (JPG, PNG o TIFF) genera dos versiones WebP
con el mismo nombre de archivo (el código de catálogo):
    NOMBRE-800.webp   (miniaturas y móvil)
    NOMBRE-1600.webp  (escritorio y pantalla completa)

Así, cuando lleguen las fotografías editadas en Lightroom, basta con volver a
ejecutar el script sobre la nueva carpeta: los archivos se sustituyen sin tocar
el código ni los datos de las fichas.

Requisitos: Python 3 y Pillow (pip install pillow).
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageOps

TAMANOS = (800, 1600)
CALIDAD = 78
EXTENSIONES = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"}


def procesar(origen: Path, destino: Path) -> int:
    destino.mkdir(parents=True, exist_ok=True)
    total = 0
    for archivo in sorted(origen.iterdir()):
        if archivo.suffix.lower() not in EXTENSIONES:
            continue
        nombre = archivo.stem.replace(" 1", "").strip()
        with Image.open(archivo) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            for lado in TAMANOS:
                copia = im.copy()
                copia.thumbnail((lado, lado), Image.LANCZOS)
                salida = destino / f"{nombre}-{lado}.webp"
                # Sin metadatos: se eliminan los datos GPS de las cámaras.
                copia.save(salida, "WEBP", quality=CALIDAD, method=6)
        total += 1
        print(f"  ✓ {nombre}")
    return total


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("origen", type=Path)
    p.add_argument("--destino", type=Path, default=Path(__file__).resolve().parent.parent / "img" / "fotos")
    a = p.parse_args()
    if not a.origen.is_dir():
        sys.exit(f"No existe la carpeta {a.origen}")
    n = procesar(a.origen, a.destino)
    print(f"{n} imágenes preparadas en {a.destino}")


if __name__ == "__main__":
    main()

"""Crea dist/<asistente>.zip con la carpeta del asistente y su SKILL.md dentro,
el formato que pide Claude en Personalizar > Skills > Subir una skill.

Uso: python3 empaquetar.py
"""
import pathlib
import zipfile

raiz = pathlib.Path(__file__).resolve().parent
dist = raiz / "dist"
dist.mkdir(exist_ok=True)
for viejo in dist.glob("*.zip"):
    viejo.unlink()

for skill in sorted(raiz.glob("*/SKILL.md")):
    nombre = skill.parent.name
    destino = dist / f"{nombre}.zip"
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(skill, f"{nombre}/SKILL.md")
    print(destino.relative_to(raiz))

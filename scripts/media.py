#!/usr/bin/env python3
"""Inyecta reproductores de audio en el post de teoria de cada modulo (formato course-in-a-box).

Uso: python scripts/media.py
Busca modules/*/_posts/2000-01-02-teoria.md y actualiza el bloque
<!-- media-start --> / <!-- media-end --> con los mp3 de modules/*/audio/.
Las rutas usan site.baseurl (project pages de GitHub).
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARCA_INICIO = "<!-- media-start -->"
MARCA_FIN = "<!-- media-end -->"

def main():
    cambios = 0
    for carpeta in sorted((ROOT / "modules").glob("modulo-*")):
        post = carpeta / "_posts" / "2000-01-02-teoria.md"
        audios = sorted((carpeta / "audio").glob("pista-*.mp3"))
        if not post.exists() or not audios:
            continue
        bloque = ["\n", MARCA_INICIO, "\n", "## Audio de la leccion\n"]
        bloque += [f'<audio controls src="{{{{ site.baseurl }}}}/modules/{carpeta.name}/audio/{a.name}"></audio>\n'
                   for a in audios]
        bloque.append(MARCA_FIN + "\n")
        texto = post.read_text(encoding="utf-8")
        if MARCA_INICIO in texto:
            nuevo = re.sub(re.escape(MARCA_INICIO) + ".*?" + re.escape(MARCA_FIN),
                           "".join(bloque), texto, flags=re.DOTALL)
        else:
            nuevo = texto.rstrip() + "\n" + "".join(bloque)
        if nuevo != texto:
            post.write_text(nuevo, encoding="utf-8")
            cambios += 1
            print("OK " + str(carpeta.name))
    print("Total posts de teoria actualizados:", cambios)

if __name__ == "__main__":
    main()

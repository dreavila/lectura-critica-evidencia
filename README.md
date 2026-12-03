# Lectura crítica de la evidencia científica — Curso autogestionado

Curso publicado en **https://dreavila.github.io/lectura-critica-evidencia/**

Busca y evalúa evidencia en MEDLINE/PubMed: desde la pregunta PICO y la
estrategia de búsqueda documentada hasta la lectura crítica de un artículo.

## Formato

Curso en un repositorio, construido con **[Course-in-a-Box](https://github.com/p2pu/course-in-a-box)** (P2PU, MIT):
Jekyll + GitHub Pages. Cada módulo es una carpeta en `modules/` y cada lección
un post en `modules/<modulo>/_posts/` (el orden se controla por la fecha del
nombre de archivo). El orden de los módulos y los títulos están en
`_data/course.yml`.

## Estructura

```
_data/course.yml        # título, descripción, orden de módulos, nombres
index.md                # portada (jumbotron + bienvenida)
modules/
  modulo-01/            # un módulo por carpeta
    _posts/             # lecciones: 2000-01-00-acerca ... 2000-01-05-evaluacion
    audio/              # pistas mp3 generadas (edge-tts) + guion
scripts/
  tts.py                # guiones -> mp3 (edge-tts)
  media.py              # inyecta reproductores <audio> en el post de teoría
```

## Editar y publicar

1. Edita el markdown de `modules/` (o regenera audios: `python scripts/tts.py modulo-NN`).
2. `python scripts/media.py` para refrescar los reproductores.
3. `git push` → GitHub Pages reconstruye el sitio (Jekyll) automáticamente.

*Curso producido con sub-agentes paralelos y pipelines automatizados.
Formato original de P2PU bajo licencia MIT; contenido del curso CC BY-SA 4.0.*

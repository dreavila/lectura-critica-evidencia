---
modulo: 2
leccion: 1
titulo: "De la pregunta clínica a la estrategia: PICO y sintaxis de PubMed"
duracion_min: 45
nivel: 1
palabras_clave: [PICO, PEO, PICOT, operadores booleanos, MeSH, texto libre, truncamiento, sensibilidad, especificidad, PRISMA-S]
referencias:
  - "PubMed User Guide (National Library of Medicine). Búsqueda por campos, booleanos, frases, truncamiento y mapeo automático. https://pubmed.ncbi.nlm.nih.gov/help/"
  - "Centre for Evidence-Based Medicine, University of Oxford. Asking focused questions (PICO). https://www.cebm.ox.ac.uk/resources/ebm-tools/asking-focused-questions"
  - "Rethlefsen ML, et al. PRISMA-S: an extension to the PRISMA statement for reporting literature searches in systematic reviews. Syst Rev. 2021;10(1):39. https://doi.org/10.1186/s13643-020-01542-z"
  - "Lefebvre C, et al. Chapter 4: Searching for and selecting studies. En: Cochrane Handbook for Systematic Reviews of Interventions, v6.5 (2024). https://training.cochrane.org/handbook/current/chapter-04"
  - "National Library of Medicine. Introduction to MeSH: use of MeSH in online retrieval. https://www.nlm.nih.gov/mesh/intro_retrieval.html"
  - "Oxford LibGuides (Bodleian). Step 1: Develop your research question - question frameworks PICO/PEO. https://libguides.bodleian.ox.ac.uk/mastersSLR/question"
---

# Lección 1 — De la pregunta clínica a la estrategia: PICO y sintaxis de PubMed

## Objetivo de la lección

Al terminar podrás formular una pregunta con PICO, traducirla a términos MeSH y de texto libre, combinarlos con la sintaxis de PubMed y documentar la búsqueda de forma que otra persona pueda reproducirla.

## Desarrollo

## 1. La pregunta clínica: PICO y sus variantes

El marco PICO estructura la pregunta clínica en cuatro elementos (CEBM Oxford):

- **P** — Paciente, población o problema.
- **I** — Intervención (o exposición).
- **C** — Comparación.
- **O** — Resultados (outcomes).

Ejemplo: *«En adultos con diabetes tipo 2 (P), la metformina (I) comparada con placebo o atención habitual (C) reduce los eventos cardiovasculares (O)?»*

Variantes: **PEO** (población, exposición, resultado) para etiología, riesgo y estudios cualitativos; **PICOT** añade tiempo o tipo de estudio. Cuanto más específicos sean P, I y O, más fácil traducirlos a términos.

## 2. Operadores booleanos y paréntesis

PubMed combina términos con tres operadores, siempre **en mayúsculas** (PubMed User Guide):

- **AND** — recupera registros con todos los términos (une conceptos).
- **OR** — recupera con al menos uno (une sinónimos de un concepto).
- **NOT** — excluye; úsalo con moderación pues descarta artículos relevantes.

PubMed procesa **de izquierda a derecha**, así que los **paréntesis** agrupan conceptos. Regla de oro: *OR dentro de cada concepto, AND entre conceptos*:

`(metformin*[tiab] OR "glucophage"[tiab]) AND (diabet*[tiab] OR "Diabetes Mellitus, Type 2"[mh])`

## 3. Frases exactas y truncamiento

- **Comillas dobles** para frases exactas: `"type 2 diabetes"`. Si la frase no está en el índice, las comillas se ignoran y se aplica el mapeo automático (aviso *«Quoted phrase not found in phrase index»*).
- **Truncamiento con asterisco (\*)** para variantes: `diabet*` recupera *diabetes*, *diabetic*. Requiere **al menos 4 caracteres antes del \*** (`colo*`) y desactiva el mapeo automático (PubMed User Guide).

## 4. Campos de búsqueda: [tiab], [au], [pt] y [mh]

Las etiquetas de campo van entre corchetes y **desactivan el mapeo automático**, limitando la búsqueda a ese campo:

- `[tiab]` — título y resumen (y palabras clave del autor); el estándar para texto libre.
- `[au]` — autor (`smith j[au]`); PubMed completa las iniciales.
- `[pt]` — tipo de publicación (p. ej., `randomized controlled trial[pt]`, `systematic review[pt]`).
- `[mh]` — término MeSH; incluye automáticamente los términos más específicos del árbol MeSH (con `[mh:noexp]` se limita al término exacto).

Otros útiles: `[ti]` (título), `[tw]` (texto palabra), `[dp]` (fecha de publicación), `[la]` (idioma).

## 5. MeSH frente a texto libre: el mapeo automático

**MeSH** (Medical Subject Headings) es el vocabulario controlado del NLM para indexar MEDLINE: artículos sobre el mismo tema quedan bajo el mismo término aunque los autores hayan usado palabras distintas. **El texto libre** busca las palabras tal como aparecen en título o resumen.

Sin etiqueta, PubMed aplica el **mapeo automático** (*Automatic Term Mapping*, ATM): busca sinónimos de MeSH, luego revistas y después autores (PubMed User Guide). Así, `heart attack` se traduce a `"myocardial infarction"[MeSH Terms]`. Revisa **Search Details** para ver qué tradujo realmente.

Consejo: combina el término MeSH con `[mh]` y sus sinónimos en texto libre con `[tiab]`, unidos por OR. Los artículos más recientes aún no están indexados con MeSH y solo se recuperan por texto libre.

## 6. Sensibilidad, especificidad y filtros por tipo de estudio

La **sensibilidad** mide la proporción de artículos relevantes recuperados (evita perder estudios); la **especificidad**, la de irrelevantes excluidos (evita ruido). Subir una baja la otra: sensibilidad alta da mucho ruido; especificidad alta puede perder estudios.

PubMed ofrece **filtros de tipo de artículo** (columna lateral) y **Clinical Queries**, con sensibilidad y especificidad conocidas; en terapia, el filtro sensible/broad alcanza 99 %/70 % y el específico/narrow 93 %/97 % (PubMed User Guide). Para revisiones sistemáticas usa el filtro *Systematic Review* o `AND systematic[sb]`. El Cochrane Handbook (cap. 4) recomienda filtros validados, citarlos y justificar todo límite.

## 7. Documentar la búsqueda: requisito PRISMA-S

PRISMA-S (2021) es la extensión de PRISMA para reportar búsquedas (16 ítems). Para reproducirlas bastan estos ítems clave:

- **Ítem 1**: nombre de la base de datos y plataforma.
- **Ítem 8**: la estrategia completa, copiada y pegada **exactamente como se ejecutó**.
- **Ítem 9**: los límites aplicados (fecha, idioma, diseño) y su justificación.
- **Ítem 13**: la fecha de la última búsqueda.
- **Ítem 15**: el número total de registros recuperados por base.
- **Ítem 16**: el proceso de deduplicación si se usaron varias bases.

Este hábito permite repetir y actualizar la búsqueda y justificarla ante revisores. Hay un ejemplo completo en `02-ejemplos.md`.

## Resumen

- PICO estructura la pregunta; PEO y PICOT la adaptan a otros tipos de pregunta.
- *OR* entre sinónimos, *AND* entre conceptos, paréntesis y operadores en mayúsculas.
- Comillas para frases, `*` para truncar (mínimo 4 caracteres); los campos `[tiab]`, `[au]`, `[pt]`, `[mh]` fijan el campo y desactivan el mapeo automático.
- MeSH + texto libre mejora la recuperación; los filtros equilibran sensibilidad/especificidad.
- Documenta fecha, base, estrategia y resultados (PRISMA-S) para que tu búsqueda sea reproducible.

## Glosario

| Término | Definición |
|---|---|
| PICO | Marco para formular preguntas clínicas: Población, Intervención, Comparación y Resultados. |
| PEO | Variante para preguntas de exposición/riesgo: Población, Exposición, Outcome. |
| MeSH | Vocabulario controlado del NLM usado para indexar MEDLINE. |
| Mapeo automático (ATM) | Traducción automática de términos sin etiqueta a MeSH, revistas o autores. |
| `[tiab]` | Etiqueta de campo: busca en título y resumen (y palabras clave del autor). |
| Sensibilidad (búsqueda) | Capacidad de recuperar los artículos relevantes; evita perder estudios. |
| Especificidad (búsqueda) | Capacidad de excluir los irrelevantes; evita ruido. |
| PRISMA-S | Guía de 16 ítems para reportar búsquedas de literatura en revisiones sistemáticas. |

## Referencias

1. PubMed User Guide (NLM). Sintaxis, campos, frases, truncamiento y mapeo automático. https://pubmed.ncbi.nlm.nih.gov/help/
2. CEBM Oxford. Asking focused questions (PICO). https://www.cebm.ox.ac.uk/resources/ebm-tools/asking-focused-questions
3. Rethlefsen ML, et al. PRISMA-S: an extension to the PRISMA statement for reporting literature searches in systematic reviews. Syst Rev. 2021;10(1):39. https://doi.org/10.1186/s13643-020-01542-z
4. Lefebvre C, et al. Capítulo 4: Searching for and selecting studies. Cochrane Handbook for Systematic Reviews of Interventions v6.5 (2024). https://training.cochrane.org/handbook/current/chapter-04
5. NLM. Introduction to MeSH - use of MeSH in online retrieval. https://www.nlm.nih.gov/mesh/intro_retrieval.html
6. Oxford LibGuides (Bodleian). Question frameworks PICO/PEO. https://libguides.bodleian.ox.ac.uk/mastersSLR/question

# Ejemplos — Módulo 2

## Ejemplo 1 — Pregunta PICO documentada paso a paso (requisito PRISMA-S)

**Pregunta clínica:** *«En adultos con diabetes mellitus tipo 2 (P), la metformina (I) comparada con placebo o atención habitual (C) reduce los eventos cardiovasculares y la mortalidad (O)?»*

**Paso 1. Desglosa la pregunta en conceptos PICO y genera términos.**

| Concepto | Término MeSH (verificar en el MeSH database) | Texto libre con `[tiab]` |
|---|---|---|
| P — Diabetes tipo 2 | `"Diabetes Mellitus, Type 2"[mh]` | `diabet*[tiab] OR "type 2 diabetes"[tiab] OR "diabetes mellitus"[tiab]` |
| I — Metformina | `"Metformin"[mh]` | `metformin*[tiab] OR glucophage[tiab]` |
| C — Comparación | *(opcional en el plano de búsqueda; suele quedar implícita)* | `placebo[tiab] OR "usual care"[tiab] OR "standard care"[tiab]` |
| O — Eventos cardiovasculares y mortalidad | `"Cardiovascular Diseases"[mh]` | `"cardiovascular event*"[tiab] OR "major adverse cardiovascular events"[tiab] OR mortalit*[tiab]` |

Nota: el comparador (C) a menudo se omite de la estrategia para no perder estudios cuyo grupo control está implícito (p. ej., «metformina sola»). Se conserva como criterio de inclusión en la lectura de resultados.

**Paso 2. Construye una línea por concepto y une los sinónimos con OR.**

```text
#1 "Diabetes Mellitus, Type 2"[mh] OR diabet*[tiab] OR "type 2 diabetes"[tiab] OR "diabetes mellitus"[tiab]
#2 "Metformin"[mh] OR metformin*[tiab] OR glucophage[tiab]
#3 "Cardiovascular Diseases"[mh] OR "cardiovascular event*"[tiab] OR "major adverse cardiovascular events"[tiab] OR mortalit*[tiab]
```

**Paso 3. Combina los conceptos con AND y decide los filtros.**

```text
#4 #1 AND #2 AND #3
#5 #4 AND (randomized controlled trial[pt] OR systematic[sb])
```

La línea `#5` limita a ensayos controlados aleatorizados y revisiones sistemáticas (el mejor diseño para una pregunta de terapia). Límites adicionales opcionales y siempre justificados: idioma (`english[la]`) o rango de fechas (`2014:2026[dp]`).

**Paso 4. Ejecuta y revisa Search Details.** Comprueba las traducciones que hizo el mapeo automático; si una frase no se encontró («Quoted phrase not found»), ajusta el término.

**Paso 5. Documenta la búsqueda.** Mínimo reproducible (PRISMA-S, ítems 1, 8, 9, 13 y 15):

| Elemento | Registro |
|---|---|
| Base de datos y plataforma | MEDLINE/PubMed (https://pubmed.ncbi.nlm.nih.gov) |
| Fecha de la última búsqueda | [PENDIENTE: fecha en que ejecutes la búsqueda] |
| Estrategia literal (copiada y pegada) | Líneas #1-#5 del paso 2-3, tal como se ejecutaron |
| Límites usados | Filtro de tipo de artículo: ensayos y revisiones sistemáticas; sin límites de idioma/fecha |
| Número de resultados | [PENDIENTE: registrar el total mostrado por PubMed] |

Con ese registro, cualquier persona puede repetir la búsqueda en el futuro y comparar resultados — ese es el objetivo de documentar.

## Ejemplo 2 — Pregunta etiológica con PEO

**Pregunta:** *«En trabajadores de oficina (P), la jornada prolongada frente a pantalla (E) se asocia con dolor cervical (O)?»*

Líneas de la estrategia:

```text
#1 office workers[tiab] OR sedentary[tiab] OR "computer work"[tiab]
#2 "screen time"[tiab] OR "prolonged sitting"[tiab] OR "sedentary behavior"[mh] OR posture[mh]
#3 neck pain[mh] OR "neck pain"[tiab] OR "cervical pain"[tiab]
#4 #1 AND #2 AND #3
#5 #4 AND (cohort studies[mh] OR "cohort stud*"[tiab])
```

Aquí el marco PEO sustituye la intervención por la **exposición** y el filtro apunta a estudios de cohortes, el diseño adecuado para una pregunta de riesgo.

## Errores comunes

- **Usar OR para unir conceptos:** `diabetes OR metformin` devuelve todo lo de uno u otro -> lo correcto es `diabetes AND metformin` (y OR solo para sinónimos).
- **Olvidar los paréntesis:** sin ellos, PubMed evalúa de izquierda a derecha y el resultado cambia; agrupa siempre cada concepto.
- **Abusar de NOT:** `... AND NOT diabetes` elimina también estudios donde la diabetes aparece como comorbilidad.
- **Truncar con menos de 4 caracteres:** `te*` no se ejecuta como truncamiento; el mínimo es 4 letras antes del `*`.
- **Ignorar el aviso «Quoted phrase not found»:** si la frase no está en el índice, las comillas se ignoran y se aplica el mapeo automático.
- **No revisar Search Details:** sin revisar la traducción no sabes qué buscó PubMed realmente.
- **No documentar:** búsqueda sin fecha, base y estrategia literal es irreproducible (PRISMA-S, ítems 8, 13 y 15).

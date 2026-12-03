# Ejemplos — Módulo 05

## Ejemplo 1 — Proyecto guiado: antihipertensivos en adultos mayores

**Contexto:** «Tengo un paciente de 72 años con hipertensión esencial y quiero saber si iniciar tratamiento farmacológico reduce su riesgo de morir o de sufrir eventos cardiovasculares; también me preocupa si el beneficio existe en los más ancianos.»

### Paso 1. Pregunta PICO
| Componente | Definición |
|---|---|
| P (paciente) | Adultos de 65 años o más con hipertensión esencial |
| I (intervención) | Tratamiento antihipertensivo farmacológico |
| C (comparación) | Placebo o ausencia de tratamiento |
| O (desenlaces) | Mortalidad por todas las causas; eventos cardiovasculares mayores (ictus, infarto, insuficiencia cardíaca) |

Pregunta: «En adultos de 65 años o más con hipertensión, ¿el tratamiento antihipertensivo farmacológico, comparado con placebo, reduce la mortalidad y los eventos cardiovasculares mayores?» (factible: hay ensayos y metaanálisis; relevante por el envejecimiento poblacional).

### Paso 2. Estrategia diseñada (líneas numeradas)
- #1 "hypertension"[MeSH]
- #2 "antihypertensive agents"[MeSH]
- #3 "aged"[MeSH] OR "aged, 80 and over"[MeSH]
- #4 #1 AND #2 AND #3
- #5 #4 AND (randomized controlled trial[pt] OR meta-analysis[pt])

### Paso 3. Ejecución y registro (estilo PRISMA-S)
Ejemplo completado con **datos reales** de una consulta ejecutada el **2026-12-02** vía NCBI E-utilities (esearch). Al reproducirla en la interfaz web de PubMed la cifra puede variar en unos pocos registros según la indización del día; en su proyecto anote la fecha exacta y el número que obtenga usted.

| Campo | Valor |
|---|---|
| Base de datos | MEDLINE (PubMed) |
| Interfaz | NCBI E-utilities (esearch) / pubmed.ncbi.nlm.nih.gov |
| Fecha | 2026-12-02 |
| Filtros | randomized controlled trial[pt] OR meta-analysis[pt] |
| Idioma / años | Sin filtros (decisión explícita: no restringir para no perder ensayos clásicos) |

| # | Estrategia literal | Resultados |
|---|---|---|
| 1 | "hypertension"[MeSH] | 342806 |
| 2 | "antihypertensive agents"[MeSH] | 77150 |
| 3 | "aged"[MeSH] OR "aged, 80 and over"[MeSH] | 3974683 |
| 4 | #1 AND #2 AND #3 | 15638 |
| 5 | #4 AND (randomized controlled trial[pt] OR meta-analysis[pt]) | 3806 |

### Paso 4. Cribado y selección de 3 artículos
Criterios de inclusión: personas de 65 años o más; hipertensión; tratamiento farmacológico frente a comparador; desenlaces de mortalidad o eventos cardiovasculares. Criterios de exclusión: hipertensión secundaria; diabetes o enfermedad renal que cambien el manejo; estudios solo de una clase farmacológica sin comparador adecuado. Tamice primero por título/resumen y luego por texto completo (anote cuántos descartó y por qué: esa cuenta forma parte del registro).

De los 3806 registros (tras aplicar los criterios al leer) se seleccionaron estos 3, priorizando el diseño más alto disponible:

| Artículo | Diseño | Por qué se incluyó |
|---|---|---|
| Beckett NS et al. (HYVET), N Engl J Med 2008;358:1887-98. PMID 18378519 | Ensayo aleatorizado doble ciego (fármaco vs placebo) | Único ensayo de fármaco frente a placebo centrado en personas de 80 años o más; desenlaces de mortalidad y ictus. Máxima jerarquía para terapia. |
| Williamson JD et al. (SPRINT en mayores de 75), JAMA 2016;315:2673-82. PMID 27195814 | Ensayo aleatorizado (subgrupo de 75 años o más) | Estudia la intensidad del control (intensivo vs estándar) en mayores; complementa la diana terapéutica. |
| Tharmaratnam D et al. (BP-VEPS), J Am Heart Assoc 2021;10:e022240. PMID 34913363 | Metaanálisis | Cubre la seguridad del descenso de presión en mayores muy ancianos con ictus previo; matiza la aplicabilidad (población restringida). |

### Paso 5. Evaluación crítica (checklist del módulo 04 / CEBM)
Resumen orientado (el checklist completo es el ejercicio):
- **HYVET:** aleatorización centralizada, doble ciego, análisis por intención de tratar, pérdidas bajas; alta validez. [PENDIENTE: completar los ítems del checklist CEBM de ensayos con el texto completo del artículo.]
- **SPRINT 75+:** ensayo multicéntrico; la asignación a dianas no justifica cegamiento de la meta de presión; análisis por intención de tratar; generaliza a pacientes sin diabetes. [PENDIENTE: revisar ítems de cegamiento y pérdidas en el texto completo.]
- **BP-VEPS:** metaanálisis de ensayos individuales; evalúe con el checklist de revisión sistemática (CEBM). Población con ictus previo: aplicable solo a ese subgrupo.

### Paso 6. Síntesis (ejemplo de respuesta)
«En adultos mayores con hipertensión, el tratamiento farmacológico reduce mortalidad y eventos cardiovasculares. En personas de 80 años o más, indapamida con o sin perindopril frente a placebo se asoció con reducción del 21 % de la mortalidad por cualquier causa (IC 95 % 4-35, p=0,02) y del 64 % de la insuficiencia cardíaca (IC 95 % 42-78, p<0,001) (HYVET, PMID 18378519). En personas de 75 años o más, el control intensivo mostró menores tasas de eventos cardiovasculares y mortalidad que el control estándar [PENDIENTE: cuantificar con el resumen de PMID 27195814]. La evidencia es consistente en la dirección del beneficio, con matices de seguridad en mayores muy ancianos con ictus previo (PMID 34913363). Implicación práctica: no postergar el inicio del tratamiento por la edad; individualizar la intensidad según fragilidad y comorbilidad.»

> Nota: las cifras del 21 %, 64 % y sus intervalos provienen del resumen verificado de HYVET (PMID 18378519). Cualquier magnitud que cites debe salir del resumen o del texto completo del artículo, nunca de memoria.

## Ejemplo 2 — Rellenar la plantilla de registro con otra pregunta
Pregunta: «En mujeres posmenopáusicas con osteoporosis (P), ¿los bifosfonatos (I) frente a placebo (C) reducen fracturas vertebrales (O)?»
Estrategia en 3 líneas:
- #1 "osteoporosis"[MeSH]
- #2 "diphosphonates"[MeSH]
- #3 #1 AND #2 AND "female"[MeSH] AND (randomized controlled trial[pt] OR meta-analysis[pt])
Registro: copie las líneas, ejecútelas y anote fecha y resultados. Si el resultado final es muy grande (más de 2000) o nulo (0), revise la estrategia: ¿faltan sinónimos o componentes? ¿sobran filtros? Deje constancia de la revisión en el campo «Observaciones».

## Errores comunes
- Copiar la estrategia sin etiquetas de campo → PubMed omite términos no reconocidos; copie siempre el texto literal desde el historial de búsqueda.
- Documentar solo la última línea → el registro debe guardar cada línea y su fecha para ser reproducible.
- Elegir artículos «porque sí» o solo por ser clásicos → toda selección debe derivar de criterios explícitos (PICO) y justificarse.
- Aplicar el checklist sin comentarios → responda cada ítem (sí/no/no claro) con evidencia del texto.
- Síntesis que enumera artículos sin responder la pregunta → la síntesis concluye: consistencia, limitaciones y aplicación práctica.
- No anotar la fecha de la búsqueda → la cifra de resultados pierde validez; use el formato AAAA-MM-DD.

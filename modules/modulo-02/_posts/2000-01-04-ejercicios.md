---
title: "Ejercicios"
---

# Ejercicios — Módulo 02

## [basico] Ejercicio 1 — Línea de sinónimos con OR

Escribe una línea de búsqueda para el concepto «hipertensión» que combine el término MeSH con al menos **tres** sinónimos o variantes en texto libre con `[tiab]`, incluyendo un truncamiento correcto y una frase entre comillas. Indica qué recuperarían las comillas y qué el truncamiento.

*Pista: piensa en «high blood pressure», «hypertension» y sus variantes de flexión.*

## [intermedio] Ejercicio 2 — Estrategia PICO completa

Construye la estrategia completa para esta pregunta:

*«En adultos mayores con insomnio (P), el ejercicio aeróbico (I) comparado con la atención habitual (C) mejora la calidad del sueño (O)?»*

Debes entregar:

1. Los cuatro conceptos PICO identificados.
2. Una línea por concepto (MeSH + texto libre con `[tiab]`, unidos con OR).
3. La combinación final con AND, con paréntesis.
4. Un filtro por tipo de estudio justificado en una frase.

*Pista: empieza por los términos MeSH `"Exercise"[mh]`, `"Sleep Initiation and Maintenance Disorders"[mh]` y `"Aged"[mh]`; verifica cada término en el MeSH database de PubMed antes de usarlo.*

## [avanzado] Ejercicio 3 — Documentación completa según PRISMA-S

Para la pregunta del Ejercicio 2 (o una pregunta clínica de tu práctica):

1. Ejecuta la estrategia en PubMed y captura la traducción de **Search Details**.
2. Documenta la búsqueda con la tabla mínima: base de datos y plataforma, fecha de la última búsqueda, estrategia literal copiada y pegada, límites usados y número de resultados (PRISMA-S, ítems 1, 8, 9, 13 y 15).
3. Añade una línea que indique qué cambiarías para aumentar la sensibilidad y qué para aumentar la especificidad, y justifica tu decisión final.

<!-- soluciones

## Soluciones

1. **Ejercicio 1 (básico).** Ejemplo de línea válida:

```text
"Hypertension"[mh] OR hypertens*[tiab] OR "high blood pressure"[tiab] OR "elevated blood pressure"[tiab]
```

Las comillas fuerzan la frase exacta «high blood pressure»; el truncamiento `hypertens*` recupera *hypertension*, *hypertensive*, *hypertensives*. Nota: verifica el término MeSH actualizado en el MeSH database antes de usar la línea.

2. **Ejercicio 2 (intermedio).** Conceptos: P = adultos mayores con insomnio; I = ejercicio aeróbico; C = atención habitual; O = calidad del sueño. Estrategia de referencia:

```text
#1 "Aged"[mh] OR older adult*[tiab] OR elder*[tiab]
#2 "Exercise"[mh] OR "aerobic exercise*"[tiab] OR physical activity[tiab]
#3 "Sleep Initiation and Maintenance Disorders"[mh] OR insomnia*[tiab] OR "sleep quality"[tiab]
#4 #1 AND #2 AND #3
#5 #4 AND (randomized controlled trial[pt] OR systematic[sb])
```

Filtro justificado: para una pregunta de terapia, los ensayos controlados aleatorizados y las revisiones sistemáticas son el diseño con mayor jerarquía. Comparador (C) omitido en el plano de búsqueda porque queda implícito (atención habitual); se aplica al leer los resultados.

3. **Ejercicio 3 (avanzado).** Criterios de corrección: la estrategia documentada es literal (copiada y pegada), incluye fecha real de ejecución y número de resultados real; los límites están justificados; la respuesta sobre sensibilidad/especificidad explica que sumar sinónimos y eliminar filtros aumenta la sensibilidad (más ruido), mientras que añadir filtros y términos MeSH específicos aumenta la especificidad (riesgo de perder estudios). La elección final debe razonarse según el propósito: exhaustividad (revisión sistemática) o rapidez (pregunta clínica puntual).

-->

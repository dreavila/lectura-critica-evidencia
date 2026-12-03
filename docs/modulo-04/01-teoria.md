---
modulo: 4
leccion: 1
titulo: "Lectura crítica de un artículo: validez, resultados y aplicabilidad"
duracion_min: 60
nivel: 2
palabras_clave: [lectura crítica, validez interna, riesgo relativo, reducción absoluta del riesgo, NNT, intervalo de confianza, valor p, aplicabilidad]
referencias:
  - "Oxman AD, et al. Users' Guides I: How to get started. JAMA. 1993;270:2093-2095. doi:10.1001/jama.1993.03510170083036"
  - "CEBM. Critical appraisal tools (hojas de trabajo, incluye versión en español para ECA). https://www.cebm.ox.ac.uk/resources/ebm-tools/critical-appraisal-tools"
  - "Guyatt GH, et al. Users' Guides II.A: Are the results of the study valid? JAMA. 1993;270(21):2598-2601. PMID 8230645."
  - "Schulz KF, et al. Empirical evidence of bias. JAMA. 1995;273(5):408-412. doi:10.1001/jama.1995.03520290060030"
  - "Hollis S, Campbell F. Intention to treat analysis. BMJ. 1999;319:670-674. doi:10.1136/bmj.319.7211.670"
  - "Schulz KF, et al. CONSORT 2010 Statement. BMJ. 2010;340:c332. doi:10.1136/bmj.c332"
  - "Laupacis A, et al. Measures of the consequences of treatment. N Engl J Med. 1988;318:1728-1733. doi:10.1056/NEJM198806303182605"
  - "Cook RJ, Sackett DL. The number needed to treat. BMJ. 1995;310:452-454. doi:10.1136/bmj.310.6977.452"
  - "Gardner MJ, Altman DG. Confidence intervals rather than P values. Br Med J. 1986;292:746-750. doi:10.1136/bmj.292.6522.746"
  - "Altman DG, Bland JM. Absence of evidence is not evidence of absence. BMJ. 1995;311:485. doi:10.1136/bmj.311.7003.485"
  - "Jones SR, et al. Power and sample size estimation. Emerg Med J. 2003;20:453-458. doi:10.1136/emj.20.5.453"
  - "Guyatt GH, et al. Users' Guides II.B: Results and caring for patients. JAMA. 1994;271(1):59-63. PMID 8258890."
---

# Lección 1 — Lectura crítica de un artículo

## Objetivo de la lección
Al terminar podrás aplicar el marco de las tres preguntas para evaluar un artículo de terapia: decidir si sus resultados son válidos, cuantificar el efecto (RR, RRR, ARR, NNT, NNH) e interpretar su precisión (IC 95 %, valor p) antes de aplicarlo.

## ¿Qué es la lectura crítica?
Leer críticamente no es buscar defectos: es evaluar de forma sistemática si un estudio responde una pregunta clínica con métodos confiables y si sus resultados merecen cambiar tu práctica. Los marcos más difundidos —los Users' Guides de JAMA [1] y las hojas del CEBM [2]— comparten el mismo esqueleto: tres preguntas en orden.

## El marco de las tres preguntas
1. **¿Son válidos los resultados?** (validez interna) ¿Pudo el diseño sesgar la estimación? Si la respuesta es "no", los resultados no merecen atención [3].
2. **¿Cuáles son los resultados?** ¿Qué tan grande es el efecto y con qué precisión se conoce (medidas de efecto, IC 95 %, valor p).
3. **¿Me ayudarán a cuidar a mis pacientes?** (aplicabilidad) ¿Puedo trasladar los resultados a mi contexto? [12]

El orden importa: primero validez, después magnitud, al final aplicabilidad. En 02-ejemplos tienes la checklist de 10 ítems.

## Validez interna: ¿puedo confiar en los resultados?
Cinco puntos protegen la validez de un ensayo clínico aleatorizado (ECA) [3][6]:
- **Aleatorización**: asigna el tratamiento al azar y reparte los factores pronósticos conocidos y desconocidos de forma equilibrada.
- **Ocultamiento de la asignación** (allocation concealment): impide que quien recluta pacientes sepa el grupo del siguiente participante. No es lo mismo que el cegamiento; cuando falla, los efectos se exageran —en Schulz et al., los ensayos con ocultamiento inadecuado mostraban OR exagerados ~41 % [4].
- **Cegamiento**: pacientes, clínicos o evaluadores de desenlaces ignoran el tratamiento, para que las expectativas no contaminen desenlaces ni su medición [4].
- **Seguimiento completo**: pérdidas pocas, explicadas y similares entre grupos; CONSORT exige reportar el flujo de participantes para juzgarlo [6].
- **Análisis por intención de tratar** (ITT): analiza a cada paciente en el grupo asignado, cumpla o no el tratamiento, preservando el equilibrio de la aleatorización [5].

Regla práctica: ocultamiento dudoso, pérdidas desiguales o análisis sin ITT implican validez cuestionable; sus estimaciones deben tratarse con cautela.

## Magnitud del efecto: medidas de riesgo y NNT
Para desenlaces dicotómicos (el evento ocurre o no), los resultados se resumen con medidas relativas y absolutas [7][8].

**Ejemplo numérico ILUSTRATIVO (datos ficticios):** 2 000 pacientes, 1 000 por grupo, seguimiento de 5 años.

| | Muerte | Sin evento |
|---|---|---|
| Tratamiento | 80 (8 %) | 920 |
| Control | 120 (12 %) | 880 |

- **Riesgo absoluto (RA)**: control 12 %; tratado 8 %.
- **Riesgo relativo (RR)** = 8/12 = 0,67 → el tratado tiene un 33 % menos de riesgo.
- **Reducción absoluta del riesgo (ARR)** = 12 % − 8 % = 4 puntos porcentuales.
- **Número necesario a tratar (NNT)** = 1/ARR = 1/0,04 = 25: tratar a 25 pacientes durante 5 años evita 1 muerte [8].
- **Reducción relativa del riesgo (RRR)** = (12 % − 8 %)/12 % = 33 %, equivalente a 1 − RR.
- **Odds ratio (OR)** = (80/920)/(120/880) = 0,64; se interpreta como el RR si el evento es poco frecuente.
- **NNH**: si el fármaco causara una hemorragia grave en el 5 % frente al 2 % del control, el aumento absoluto sería 3 % y el número necesario a dañar (NNH) = 1/0,03 ≈ 33.

Por qué importa la distinción: una RRR del 33 % suena enorme, pero con riesgo basal del 0,3 % la ARR es de 0,1 punto y el NNT, de 1 000. Las medidas relativas describen la asociación; las absolutas (ARR, NNT) describen el beneficio clínico [8]. El NNT depende del riesgo basal: a mayor riesgo del paciente, menor NNT.

## Precisión: IC 95 % y valor p
El efecto estimado es una aproximación. El **intervalo de confianza del 95 % (IC 95 %)** indica el rango de valores compatibles con los datos; cuanto más estrecho, más precisa la estimación [9]. Para el RR, el valor nulo (sin efecto) es 1: un IC que excluye el 1 es estadísticamente significativo; uno que lo incluye no descarta el "sin efecto".

El **valor p** es la probabilidad de obtener resultados tan extremos si el tratamiento no tuviera efecto; por convención, p < 0,05 se llama significativo. El valor p no mide la magnitud del efecto ni su importancia clínica: un efecto diminuto en una muestra enorme puede ser "significativo" [9].

## Errores tipo I y II, y poder estadístico
- **Error tipo I (falso positivo)**: concluir que hay efecto cuando no lo hay; su probabilidad es α (habitualmente 0,05).
- **Error tipo II (falso negativo)**: concluir que no hay efecto cuando sí lo hay; su probabilidad es β.
- **Poder = 1 − β**: probabilidad de detectar un efecto real si existe; depende del tamaño muestral, la frecuencia del evento y la magnitud del efecto buscado [11].

Muchos ensayos "negativos" tienen poder insuficiente: *la ausencia de evidencia no es evidencia de ausencia* [10]. En la muestra de 71 ensayos de Freiman et al., solo el 30 % tenía poder suficiente para detectar una reducción del 50 % [10]. Ante un resultado no significativo, pregunta: ¿cuál es el IC 95 %? ¿Cuál era el poder calculado?

## Aplicabilidad: ¿me sirve para mi paciente?
Los resultados válidos y precisos aún deben pasar la prueba del consultorio [12]:
- ¿Mi paciente es lo bastante similar a los incluidos (edad, comorbilidades, riesgo basal)?
- ¿La intervención es factible en mi medio (disponibilidad, costos, adherencia)?
- ¿Los beneficios esperados (NNT ajustado al riesgo del paciente) superan los daños (NNH) y costos?

Si alguna respuesta es negativa, el artículo no respalda el cambio de práctica.

## Resumen
- Tres preguntas en orden: validez, magnitud, aplicabilidad.
- Validez: aleatorización con ocultamiento, cegamiento, seguimiento completo e intención de tratar.
- Las medidas relativas (RR, RRR, OR) describen la asociación; las absolutas (ARR, NNT, NNH), el beneficio clínico.
- Lee siempre el IC 95 %; el valor p solo indica compatibilidad con "sin efecto".
- "No significativo" con poder bajo no es "no hay efecto"; y un resultado válido puede no ser aplicable.

## Glosario
| Término | Definición |
|---|---|
| Validez interna | Grado en que el diseño evita sesgos en la estimación del efecto |
| Ocultamiento de la asignación | Proteger la secuencia de aleatorización para que el reclutador no influya |
| Intención de tratar | Analizar cada paciente según el grupo asignado, cumpla o no el tratamiento |
| RRR | Reducción proporcional del riesgo con el tratamiento (1 − RR) |
| ARR | Diferencia absoluta de riesgo entre control y tratado |
| NNT | 1/ARR: pacientes a tratar para evitar un evento |
| NNH | 1/aumento absoluto del riesgo: pacientes expuestos para causar un daño adicional |
| IC 95 % | Rango de valores compatibles con los datos (confianza del 95 %) |
| Poder | Probabilidad de detectar un efecto real si existe (1 − β) |

## Referencias
1. Oxman AD, et al. Users' Guides I: How to get started. JAMA. 1993;270:2093-2095. doi:10.1001/jama.1993.03510170083036
2. CEBM. Critical appraisal tools. https://www.cebm.ox.ac.uk/resources/ebm-tools/critical-appraisal-tools
3. Guyatt GH, et al. Users' Guides II.A: Are the results of the study valid? JAMA. 1993;270(21):2598-2601. PMID 8230645.
4. Schulz KF, et al. Empirical evidence of bias. JAMA. 1995;273(5):408-412. doi:10.1001/jama.1995.03520290060030
5. Hollis S, Campbell F. Intention to treat analysis. BMJ. 1999;319:670-674. doi:10.1136/bmj.319.7211.670
6. Schulz KF, et al. CONSORT 2010 Statement. BMJ. 2010;340:c332. doi:10.1136/bmj.c332
7. Laupacis A, et al. Measures of the consequences of treatment. N Engl J Med. 1988;318:1728-1733. doi:10.1056/NEJM198806303182605
8. Cook RJ, Sackett DL. The number needed to treat. BMJ. 1995;310:452-454. doi:10.1136/bmj.310.6977.452
9. Gardner MJ, Altman DG. Confidence intervals rather than P values. Br Med J. 1986;292:746-750. doi:10.1136/bmj.292.6522.746
10. Altman DG, Bland JM. Absence of evidence is not evidence of absence. BMJ. 1995;311:485. doi:10.1136/bmj.311.7003.485
11. Jones SR, et al. Power and sample size estimation. Emerg Med J. 2003;20:453-458. doi:10.1136/emj.20.5.453
12. Guyatt GH, et al. Users' Guides II.B: Results and caring for patients. JAMA. 1994;271(1):59-63. PMID 8258890.

# Ejemplos — Módulo 04

## Ejemplo 1 — De la tabla 2×2 a la decisión, paso a paso
**Escenario ILUSTRATIVO (datos ficticios):** un ECA de 4 000 pacientes (2 000 por grupo) compara un nuevo anticoagulante con placebo para prevenir el ictus. A los 2 años hubo 180 ictus en el grupo fármaco (9 %) y 280 en el grupo placebo (14 %).

1. **Riesgo absoluto:** fármaco 9 %, placebo 14 %.
2. **RR** = 9/14 = 0,64 → el riesgo en el grupo fármaco es el 64 % del placebo.
3. **RRR** = 1 − 0,64 = 0,36 → 36 % de reducción relativa.
4. **ARR** = 14 % − 9 % = 5 puntos porcentuales.
5. **NNT** = 1/0,05 = 20 → hay que tratar 20 pacientes durante 2 años para evitar 1 ictus.
6. **OR** = (180/1820)/(280/1720) = 0,61 → cercano al RR porque el evento es poco frecuente.
7. **Interpretación clínica:** el beneficio absoluto (ARR 5 %, NNT 20) es el dato que se comunica al paciente; la RRR del 36 % es la que suele aparecer en el resumen, pero sin el riesgo basal puede engañar.

## Ejemplo 2 — Interpretar un IC 95 % y un resultado "no significativo"
Dos ensayos ilustrativos sobre el mismo fármaco:

- **Ensayo A:** RR 0,80 (IC 95 % 0,65–0,98).
- **Ensayo B:** RR 0,70 (IC 95 % 0,48–1,02).

**Lectura:** el ensayo A es estadísticamente significativo: su IC excluye el valor nulo (1), aunque el efecto puntual (20 % de reducción) sea menor. El ensayo B estima un efecto mayor (30 %), pero su IC incluye el 1: los datos no descartan la ausencia de efecto, y el intervalo es ancho, señal de poca precisión (probablemente muestra pequeña). Para decidir, no mires solo el RR puntual; mira el IC completo.

**Trampa frecuente:** si el ensayo B reporta p = 0,07, no se debe decir "el fármaco no funciona". Habría que preguntar cuál era el poder calculado y si la muestra alcanzó el tamaño necesario.

## Checklist práctica de 10 ítems (tipo worksheet CEBM)
Adaptada de las hojas de trabajo del Centre for Evidence-Based Medicine:
https://www.cebm.ox.ac.uk/resources/ebm-tools/critical-appraisal-tools

Marca **Sí / No / No está claro** y anota el comentario. Si algún ítem de validez es "No", detente: los resultados no son confiables.

**Paso 1 — Validez interna (¿los resultados son válidos?)**
- [ ] 1. ¿Hay una pregunta clínica clara (pacientes, intervención, comparador, desenlaces)?
- [ ] 2. ¿La asignación a los grupos fue aleatoria y con ocultamiento adecuado?
- [ ] 3. ¿Los grupos eran comparables al inicio del estudio?
- [ ] 4. ¿Hubo cegamiento (pacientes, clínicos y/o evaluadores de desenlaces) o desenlaces objetivos?
- [ ] 5. ¿Las pérdidas de seguimiento fueron pocas, explicadas y similares entre grupos, y se analizó por intención de tratar?

**Paso 2 — Resultados (¿qué tan grande y preciso es el efecto?)**
- [ ] 6. ¿Se reportan medidas de efecto (RR o RRR, ARR u OR) y el NNT cuando corresponde?
- [ ] 7. ¿Se reporta el IC 95 % y excluye el valor nulo (1 para RR/OR)?
- [ ] 8. Si el resultado es "no significativo": ¿el estudio tenía poder suficiente (tamaño muestral, eventos observados)?

**Paso 3 — Aplicabilidad (¿me ayudará con mi paciente?)**
- [ ] 9. ¿Mi paciente es lo bastante similar a los participantes (edad, comorbilidades, riesgo basal)?
- [ ] 10. ¿Los beneficios superan los daños (NNH) y costos, y la intervención es factible en mi contexto?

**Veredicto:** [válido y aplicable / válido pero no aplicable / validez insuficiente] + una frase de justificación por ítem negativo.

## Ejemplo 3 — Aplicar la checklist a un resumen ilustrativo
**Resumen FICTICIO (para practicar):** "Ensayo multicéntrico, 1 200 pacientes con hipertensión. Aleatorización por computadora con ocultamiento centralizado. Doble ciego. A los 5 años, el desenlace compuesto (muerte cardiovascular o ictus) ocurrió en 15 % del grupo fármaco y 20 % del placebo (RR 0,75; IC 95 % 0,61–0,92; p = 0,004). Pérdidas: 4 % en cada grupo, analizadas por intención de tratar. Hemorragias mayores: 3 % vs. 1 %."

**Checklist abreviada:**
1. Pregunta clara: sí (pacientes hipertensos, fármaco vs. placebo, desenlace compuesto).
2. Aleatorización con ocultamiento: sí (computadora, ocultamiento centralizado).
3. Grupos comparables: probable (no se menciona en el resumen; ver tabla 1) → *No está claro*.
4. Cegamiento: sí (doble ciego).
5. Pérdidas e ITT: sí (4 % iguales, análisis por intención de tratar).
6-7. Magnitud y precisión: RR 0,75, IC 0,61–0,92 que excluye el 1, p = 0,004 → precisa y significativa. NNT = 1/(0,20 − 0,15) = 20.
8. Poder: implícitamente suficiente (IC estrecho, p baja); se confirmaría en métodos.
9-10. **Aplicabilidad:** depende de tu paciente. En un paciente de 75 años con hipertensión mal controlada (riesgo basal mayor), el NNT podría ser menor de 20; en uno de 45 años con riesgo bajo, mayor. Los daños (NNH ≈ 50 por 2 puntos de aumento absoluto) deben sopesarse.

**Veredicto del caso:** validez interna aparentemente sólida; aplicar tras ajustar el NNT al riesgo basal del paciente concreto.

## Errores comunes
- Confundir RRR con ARR → la RRR del 36 % no significa 36 puntos menos de riesgo; la ARR fue 5 puntos.
- Creer que p < 0,05 = efecto grande o clínicamente importante → el valor p no mide magnitud ni importancia clínica.
- Interpretar "no significativo" como "no hay efecto" → es ausencia de evidencia, sobre todo si el poder es bajo.
- Ignorar las pérdidas o aceptar un análisis "según tratamiento recibido" como si fuera intención de tratar → distorsiona el beneficio de la aleatorización.
- Confundir ocultamiento de la asignación con cegamiento → el primero protege la aleatorización; el segundo, la medición de desenlaces.
- Aplicar el NNT publicado sin considerar el riesgo basal del paciente → el NNT cambia con el riesgo basal.

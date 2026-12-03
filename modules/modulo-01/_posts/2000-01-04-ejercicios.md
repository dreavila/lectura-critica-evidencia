---
title: "Ejercicios"
---

# Ejercicios — Módulo 01

## [basico] Ejercicio 1 — Anatomía de un registro
Abre PubMed y localiza el registro con PMID 12140307 (escríbelo en la caja: `12140307[pmid]`). Entra en la vista abstract y anota: título, autores, revista con volumen y páginas, año, DOI, presencia de resumen, MeSH principales y si aparece o no PMCID.

## [basico] Ejercicio 2 — MEDLINE, PubMed y PMC
Clasifica como verdadera (V) o falsa (F) cada afirmación y corrige las falsas:
1. MEDLINE es un buscador web gratuito.
2. PMC archiva el texto completo de los artículos.
3. Todo registro de PubMed está indexado con MeSH.
4. Un registro «Epub ahead of print» está en PubMed pero aún no es parte de MEDLINE.
5. Buscar en PubMed requiere una cuenta gratuita.

## [intermedio] Ejercicio 3 — Búsqueda documentada con filtros
Reproduce la búsqueda `solid organ transplantation AND HIV` y anota el número de resultados. Aplica el filtro de tipo de artículo Review y anota el nuevo total. Después acota a los últimos 10 años con el filtro de fechas y anota el total. Documenta la estrategia final como la verías en Advanced Search (History) y explica en una frase qué aporta cada filtro.

## [intermedio] Ejercicio 4 — Verificar una cita incompleta
Con el Single Citation Matcher, busca `N Engl J Med`, volumen 347, página 284, año 2002. ¿Qué PMID devuelve? Repite la búsqueda omitiendo el año: ¿cambia el resultado? ¿Qué harías si obtuvieras varias citas?

## [avanzado] Ejercicio 5 — Estrategia reproducible para una pregunta clínica
Diseña y ejecuta una estrategia documentada para la pregunta: «¿Mejora el trasplante renal la supervivencia de las personas con VIH?». Pasos obligatorios: (1) términos de búsqueda con booleanos y al menos una etiqueta de campo; (2) un filtro metodológico de Clinical Queries (justifica la categoría y la versión amplia/específica); (3) combinación de pasos en el historial (p. ej., #1 AND #2); (4) exportación de 3 citas relevantes a `.nbib`; (5) guardado de la estrategia en My NCBI. Entrega la secuencia completa (términos, filtros, fechas y resultados) y comenta si la cita del Ejemplo 1 (PMID 12140307) debería incluirse o excluirse como evidencia para la pregunta y por qué.

<!-- soluciones

## Soluciones
1. PMID 12140307: Halpern SD, Ubel PA, Caplan AL. Solid-organ transplantation in HIV-infected patients. N Engl J Med. 2002 Jul 25;347(4):284-7. DOI: 10.1056/NEJMsb020632. Tiene resumen, MeSH (p. ej., Ethics, Clinical; HIV Infections/transmission; Humans; Organ Transplantation/standards) y NO muestra PMCID (no está en PMC).
2. 1-F (MEDLINE es una base de datos bibliográfica; PubMed es el buscador). 2-V. 3-F (solo las citas indexadas tienen MeSH; los ahead of print y preprints no). 4-V. 5-F (es gratuito y sin registro; la cuenta My NCBI es opcional).
3. Al cierre de esta edición del curso: búsqueda base = 691; con Review = 264; con fechas 2016–2026 = 386. Los totales cambian con el tiempo: lo importante es anotar fecha, términos y filtros a la vez. El filtro de tipo de artículo acota por diseño de estudio; el de fechas acota por vigencia.
4. Devuelve el PMID 12140307 (con año y sin año la respuesta es la misma porque volumen + página son únicos). Si hubiera varias candidatas, se desambigua añadiendo autor o año, o comparando título y DOI.
5. Estrategia tipo (valores de ejemplo, no únicos): `kidney transplantation AND HIV AND survival`; Clinical Queries → Therapy → narrow; combinar en History; exportar e importar el .nbib; guardar la búsqueda o crearla como colección en My NCBI. El artículo del Ejemplo 1 (PMID 12140307) es una discusión ética/normativa (Journal Article) sobre trasplante en pacientes con VIH, no un estudio clínico de resultados: para una pregunta de supervivencia lo lógico es buscarlo entre estudios clínicos y, si se menciona, hacerlo como contexto, no como evidencia de efecto. (Decisión abierta: argumenta tu elección.)

-->

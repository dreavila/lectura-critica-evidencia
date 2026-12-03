---
modulo: 01
leccion: 1
titulo: "PubMed y MEDLINE desde cero"
duracion_min: 40
nivel: 1
palabras_clave: [MEDLINE, PubMed, PubMed Central, MeSH, PMID, DOI, filtros, Clinical Queries, Single Citation Matcher, My NCBI, ahead of print]
referencias:
  - "NLM. About MEDLINE. https://www.nlm.nih.gov/medline/medline_overview.html (revisada sep 2025)"
  - "NCBI. About PMC. https://www.ncbi.nlm.nih.gov/pmc/about/intro/"
  - "NLM. PubMed User Guide. https://pubmed.ncbi.nlm.nih.gov/help/"
  - "PubMed Clinical Queries. https://pubmed.ncbi.nlm.nih.gov/clinical/"
  - "PubMed Single Citation Matcher. https://pubmed.ncbi.nlm.nih.gov/citmatch/"
---

# Lección 1 — PubMed y MEDLINE desde cero

## Objetivo de la lección
Al terminar, podrás distinguir MEDLINE, PubMed y PubMed Central; leer correctamente los campos de un registro; hacer una búsqueda básica con filtros; y usar Clinical Queries, el Single Citation Matcher y My NCBI para localizar, verificar y guardar referencias.

## Desarrollo
Toda búsqueda de evidencia en ciencias de la salud empieza, en la práctica, en PubMed. Esta lección te da el mapa de las bases, la anatomía de un registro y las herramientas que usarás en los módulos siguientes. Todo lo que se afirma aquí proviene de la documentación oficial de la NLM/NCBI, citada al final.

## ¿Qué es MEDLINE?
MEDLINE es la base de datos bibliográfica principal de la Biblioteca Nacional de Medicina de EE. UU. (NLM). Contiene más de 31 millones de referencias de artículos de revistas de ciencias de la vida, con concentración en biomedicina; cubre literatura desde 1966 hasta la actualidad y recibe citas de más de 5.200 revistas en unos 40 idiomas. Su rasgo distintivo es la indexación: cada registro se cataloga con descriptores del tesauro MeSH (Medical Subject Headings), lo que permite buscar por concepto y no solo por palabra. MEDLINE es el equivalente en línea del sistema MEDLARS, originado en 1964, y las citas se incorporan los 7 días de la semana.

## PubMed y PubMed Central (PMC)
PubMed es el buscador gratuito desarrollado y mantenido por el NCBI, el Centro Nacional de Información Biotecnológica de la NLM. No es una base única: muestra resultados de MEDLINE, de citas enviadas por editores que aún no están indexadas, y de otros fondos como OLDMEDLINE. Buscar en PubMed es gratuito y no requiere registro. PubMed contiene referencias (título, autores, revista y a menudo resumen) y enlaces al texto completo cuando existen, pero en general no alberga el texto completo.

PubMed Central (PMC) es distinto: es un archivo gratuito de texto completo, en línea desde 2000, con más de 10 millones de artículos conservados en formato XML. Incluye artículos publicados, manuscritos de autor y preprints. No todo lo que está en PMC aparece citado en PubMed (por ejemplo, algunas revisiones de libros), y no todo lo que está en PubMed está en PMC: muchas revistas indexadas en MEDLINE no depositan su texto completo en el archivo.

Regla práctica: PubMed = referencias; MEDLINE = el subconjunto indexado con MeSH; PMC = texto completo gratuito.

## Anatomía de un registro
Un registro típico en PubMed (vista abstract) muestra:
- PMID: identificador numérico único de la cita en PubMed, asignado por NCBI.
- Título, autores y afiliaciones.
- Fuente: revista, año, volumen, número y páginas.
- Resumen, cuando el registro lo incluye.
- DOI: identificador permanente del artículo asignado por el editor.
- PMCID: identificador de la copia en PMC; solo aparece si el artículo está en el archivo.
- MeSH: términos de indexación, visibles en la vista abstract; incluyen calificadores (p. ej., *HIV Infections/transmission).

Ejemplo real, que usaremos en todo el módulo: Halpern SD, Ubel PA, Caplan AL. Solid-organ transplantation in HIV-infected patients. N Engl J Med. 2002 Jul 25;347(4):284-7. DOI: 10.1056/NEJMsb020632. PMID: 12140307. Está indexado en MEDLINE y no tiene PMCID. No memorices los identificadores: aprende a localizarlos.

## Búsqueda básica y filtros
Escribe términos en la caja de búsqueda: PubMed aplica el mapa automático de términos (Automatic Term Mapping), que traduce tus palabras a MeSH y a campos. Puedes usar operadores booleanos (AND, OR, NOT) y etiquetas de campo, por ejemplo: Halpern SD[au] AND 2002[dp] AND N Engl J Med[ta], que devuelve exactamente la cita anterior.

En la barra lateral se activan los filtros: tipo de artículo (revisión, ensayo clínico), fechas, especie, sexo, edad y texto completo gratuito, entre otros. Al aplicarlos aparece el aviso «Filters applied». Los resultados se ordenan por Best Match por defecto, 10 por página, y puedes cambiar a fecha de publicación. En Búsqueda Avanzada (Advanced Search) se guarda el historial numerado (#1, #2…) y puedes combinar estrategias; es la forma estándar de documentar una búsqueda reproducible. El filtro MEDLINE (medline[sb]) limita los resultados a citas indexadas en MEDLINE.

## Clinical Queries y Single Citation Matcher
Clinical Queries (pubmed.ncbi.nlm.nih.gov/clinical/) aplica filtros metodológicos predefinidos, desarrollados por Haynes y colaboradores, para preguntas clínicas: terapia, diagnóstico, etiología, pronóstico, predicción y guías de predicción clínica, cada uno en versión amplia (más resultados, menos específica) o específica (menos resultados, más precisa).

El Single Citation Matcher (pubmed.ncbi.nlm.nih.gov/citmatch/) localiza una cita con datos parciales: basta la revista (título completo o abreviado) y, por ejemplo, volumen y página, o año. Es la herramienta recomendada para verificar referencias incompletas antes de citarlas.

## Exportar citas y My NCBI
Para llevar referencias a un gestor (Zotero, EndNote, Mendeley): marca las citas, pulsa Send to → Citation Manager y descarga el archivo .nbib; o usa Save para texto, lista de PMID o CSV, hasta 10.000 citas. Para guardar búsquedas y referencias de forma permanente, crea una cuenta gratuita My NCBI: permite guardar colecciones, guardar estrategias de búsqueda, configurar preferencias de visualización y montar alertas (RSS o por correo). Sin cuenta solo tienes el Clipboard, que es temporal y se pierde al cerrar la sesión.

## Ahead of print frente a indexado
Los editores pueden enviar citas de artículos que aparecen en la web antes de su edición final: son registros «Epub ahead of print» u «Online ahead of print». No tienen volumen, número ni páginas definitivas y, como aún no se han indexado con MeSH, están dentro de PubMed pero no dentro de MEDLINE. Al indexarse, el registro se actualiza con MeSH y los datos editoriales. En la práctica, una cita ahead of print es válida para citar, pero puede no aparecer en búsquedas que dependen de filtros basados en MeSH (como algunos de Clinical Queries). Puedes recuperarlas con el término pubstatusaheadofprint.

## Resumen
- MEDLINE es la base indexada con MeSH; PubMed es el buscador; PMC es el archivo de texto completo.
- Un registro se identifica por PMID y DOI; el PMCID existe solo si hay copia en PMC.
- Búsqueda básica: términos + booleanos + etiquetas de campo; filtros en la barra lateral; historial para documentar.
- Clinical Queries: filtros metodológicos para preguntas clínicas. Single Citation Matcher: verificación de citas incompletas.
- My NCBI guarda búsquedas y colecciones; un registro ahead of print aún no está indexado con MeSH.

## Glosario
| Término | Definición |
|---|---|
| PMID | Identificador numérico único de una cita en PubMed. |
| DOI | Identificador permanente del artículo, asignado por el editor. |
| PMCID | Identificador de la copia del artículo en PubMed Central. |
| MeSH | Tesauro de descriptores con el que NLM indexa MEDLINE. |
| Ahead of print | Cita de un artículo publicado en línea antes de su edición final; aún sin volumen/páginas definitivos ni MeSH. |
| ATM | Automatic Term Mapping: traducción automática de la búsqueda a MeSH y campos. |
| Clinical Queries | Filtros metodológicos predefinidos para preguntas clínicas (Haynes et al.). |

## Referencias
- NLM. About MEDLINE. https://www.nlm.nih.gov/medline/medline_overview.html
- NCBI. About PMC. https://www.ncbi.nlm.nih.gov/pmc/about/intro/
- NLM. PubMed User Guide. https://pubmed.ncbi.nlm.nih.gov/help/
- PubMed Clinical Queries. https://pubmed.ncbi.nlm.nih.gov/clinical/
- PubMed Single Citation Matcher. https://pubmed.ncbi.nlm.nih.gov/citmatch/

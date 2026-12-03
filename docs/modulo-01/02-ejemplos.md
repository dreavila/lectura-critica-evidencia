# Ejemplos — Módulo 01

## Ejemplo 1 — Verificar una referencia con el Single Citation Matcher
Contexto: un colega te pasa una cita incompleta: «Halpern, NEJM, 2002, vol 347, pág. 284». Antes de usarla, la verificas.

Procedimiento:
1. Abre https://pubmed.ncbi.nlm.nih.gov/citmatch/.
2. En Journal escribe `N Engl J Med` (vale el título completo o la abreviatura).
3. Añade Volume `347`, First page `284` y el año `2002`. Puedes omitir cualquier campo.
4. Pulsa Search. PubMed devuelve 1 cita: Halpern SD, Ubel PA, Caplan AL. Solid-organ transplantation in HIV-infected patients. N Engl J Med. 2002 Jul 25;347(4):284-7.
5. Entra en el registro y comprueba en la vista Abstract: PMID 12140307, DOI 10.1056/NEJMsb020632, tipo «Journal Article» y los MeSH (p. ej., *HIV Infections/transmission, *Organ Transplantation/standards). No aparece PMCID: el artículo no está en PMC.

Resultado: referencia verificada con sus identificadores PMID y DOI. Nota: el DOI se asigna desde la llegada (puedes verlo también en la sección Cite), pero solo los registros con copia en PMC muestran PMCID.

## Ejemplo 2 — Búsqueda básica, etiquetas de campo y filtros
Contexto: te piden una revisión rápida sobre trasplante de órgano sólido en personas con VIH.

Procedimiento:
1. En https://pubmed.ncbi.nlm.nih.gov escribe: `solid organ transplantation AND HIV`. Resultado al cierre de esta edición: 691 citas (la cifra cambia con el tiempo; anota siempre tu fecha).
2. En la barra lateral pulsa el filtro Article type → Review. El aviso «Filters applied» confirma el filtro activo; resultado: 264 citas.
3. Cambia el orden a Sort by → Most recent si quieres ver lo último.
4. Alternativa exacta para localizar la cita del Ejemplo 1 con etiquetas de campo: `Halpern SD[au] AND 2002[dp] AND N Engl J Med[ta]` → 1 resultado, PMID 12140307.
5. Para documentar la estrategia: entra en Advanced Search y revisa el History (#1, #2…). Puedes combinar: `#1 AND review[pt]`.

Dato útil: para acotar a los últimos 10 años puedes usar el filtro de fechas; con el ejemplo de arriba, 2016–2026 arrojaba 386 citas. Los resultados exactos variarán según el día de la consulta.

## Ejemplo 3 — Clinical Queries con filtro de terapia
Contexto: pregunta clínica: «¿Mejora la supervivencia el trasplante renal en pacientes con VIH?» (tipo terapia).

Procedimiento:
1. Abre https://pubmed.ncbi.nlm.nih.gov/clinical/.
2. En el buscador escribe `kidney transplantation HIV survival`.
3. Elige la categoría Therapy y luego una versión: narrow (específica) si buscas pocos estudios sólidos, o broad (amplia) si prefieres más sensibilidad.
4. Revisa los resultados: los filtros aplican hedges metodológicos (términos y tipos de estudio) para acercar resultados a ensayos clínicos y estudios de intervención. Los resultados dependen de la versión elegida; compáralos con la búsqueda sin filtro del Ejemplo 2.

## Ejemplo 4 — Exportar a gestor y guardar en My NCBI
Contexto: quieres conservar 3 referencias seleccionadas y dejar la búsqueda guardada para repetirla.

Procedimiento:
1. Marca las citas con las casillas y pulsa Send to → Citation Manager.
2. Confirma «Selection (3)» y Create file: se descarga un archivo `.nbib` que importas en Zotero/EndNote/Mendeley.
3. Texto plano o lista de PMID: usa Save → Format (PubMed, PMID list, Abstract, CSV; hasta 10.000 citas).
4. Para guardar la búsqueda: inicia sesión en My NCBI (cuenta gratuita) y, en el historial de Advanced Search, guarda la estrategia (Save search → My NCBI) o añade las 3 citas a una Collection.
5. Para estar al día: genera un RSS (Create RSS) o una alerta por correo desde la búsqueda guardada.

## Errores comunes
- Confundir PMID con DOI con PMCID → el PMID identifica la cita en PubMed, el DOI el artículo en manos del editor, y el PMCID solo existe si hay copia en PMC.
- Creer que PubMed contiene el texto completo → contiene referencias y enlaces; el archivo de texto completo es PMC.
- Aplicar un filtro y olvidarlo → revisa el aviso «Filters applied» y desactiva filtros entre búsquedas de distinto objetivo.
- Usar Clinical Queries para una pregunta de terapia con el filtro de diagnóstico → cada categoría responde a un tipo de pregunta clínica.
- Citar un artículo «Epub ahead of print» como si tuviera volumen y páginas → comprueba el estado del registro antes de armar la referencia.
- Buscar sin documentar → anota fecha, términos y filtros (Advanced Search History) para que la búsqueda sea reproducible.

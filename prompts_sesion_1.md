# Prompts para OpenCode y Python · Sesión 1

**Descriptivos y visualización con ENAPRES**
MGPP PUCP 2026-2 · Noam López Villanes · 26 de noviembre de 2026

Copia a OpenCode un prompt a la vez. Pídele que muestre el código y las salidas antes de pasar al siguiente. Trabaja desde Laboratorio, con el entorno preparado. No autorices instalaciones ni cambios a datos o resultados de referencia. Si el entorno falla, consulta analisis_enapres_enaho.html y sigue la ejecución en pareja.

## Tablas y primer gráfico

### 1. Abrir y revisar la base

~~~text
Lee datos/diccionario_taller.md y datos/enapres_servicios_2025.csv desde la carpeta Laboratorio. Usa pandas.read_csv y lee departamento_codigo como texto. Muestra las dimensiones, los tipos, el número de identificadores de hogar duplicados y los faltantes de las columnas que vamos a usar. Confirma qué significan 0 y 1 en electricidad, desague_red e internet. No cambies el CSV ni sustituyas faltantes por ceros. Devuélveme primero el código y un resumen de la revisión.
~~~

**Antes de avanzar.** El extracto tiene 40 810 filas y un identificador único por hogar. Comprueba qué columnas son categorías y cuál cuenta habitaciones.

### 2. Construir una tabla de acceso a servicios

~~~text
Con pandas, resume Electricidad de red (electricidad), Desagüe de red (desague_red) y Conexión a internet en el hogar (internet). Para cada indicador selecciona valores válidos 0/1 y pesos positivos y finitos. Calcula 100 × numpy.average(indicador, weights=peso_hogar) en esos casos. Reporta el número de hogares observados y el porcentaje ponderado. Usa great_tables.GT para presentar una fila por servicio, con un decimal, título y fuente. Exporta la tabla a CSV y HTML en practica_s1/. No redondees el cálculo antes de guardar el CSV.
~~~

**Antes de avanzar.** La tabla debe tener tres filas. El valor de internet en este extracto es aproximadamente 40,8 %.

### 3. Graficar la tabla con barras

~~~text
Lee la tabla de servicios recién guardada y usa matplotlib.pyplot.subplots y ax.barh para mostrar los tres porcentajes. Mantén una escala desde cero, con marcas hasta 100 y espacio para las etiquetas directas. Escribe los nombres de los servicios en español. Añade el período y una nota que diga que son porcentajes ponderados de hogares. Guarda barras_servicios.png a 180 dpi o más dentro de practica_s1/.
~~~

**Antes de avanzar.** Los tres valores del gráfico deben coincidir con la tabla. Un eje en porcentajes no debe volver a multiplicarlos por 100.

## Distribución y mapa departamental

### 4. Resumir el número de habitaciones

~~~text
Genera solo una tabla con pandas.Series.describe(percentiles=[.25, .50, .75]) para Número de habitaciones (habitaciones). Incluye casos válidos, media, mediana, desviación estándar y cuartiles 25 y 75. Separa faltantes y no los reemplaces. Presenta la salida con great_tables.GT y exporta CSV y HTML. Declara que es un resumen de registros sin ponderar y que la variable excluye baño, cocina, pasadizos y garaje.
~~~

**Antes de avanzar.** Identifica la mediana y el intervalo que abarca la mitad central. El conteo de habitaciones no mide hacinamiento por sí solo.

### 5. Mostrar la distribución de habitaciones

~~~text
Con matplotlib.pyplot.hist y numpy.arange, coloca los bordes de los intervalos a mitad de cada entero para que cada barra represente un número de habitaciones. Conserva los valores válidos y usa frecuencias de hogares observados, sin ponderar, para acompañar la tabla del paso anterior. Titula y rotula los ejes en español. Guarda histograma_habitaciones.png. Describe en una frase dónde se concentra la distribución y si hay una cola visible.
~~~

**Antes de avanzar.** Los conteos de las barras deben sumar los casos válidos de la tabla. Si prefieres comparar áreas, pide un diagrama de cajas con ax.boxplot y aclara que es sin ponderar.

### 6. Crear un mapa departamental de internet

~~~text
Con pandas y numpy.average, calcula el porcentaje ponderado de Internet en el hogar (internet) por Departamento (departamento). Lee datos/peru_departamentos.geojson con json.load y usa el atributo nom. Normaliza ambas llaves con unicodedata: quita tildes, unifica mayúsculas y trata los espacios de forma consistente. Comprueba unicidad y 25 coincidencias, incluido Callao; lista cualquier diferencia y detente si hay claves sin enlace. Reutiliza el bloque cartográfico de sesion1() en analisis_taller.py: matplotlib.patches.Polygon y PatchCollection para Polygon y MultiPolygon. Usa una escala de 0 a 100 %, no pintes faltantes como cero y guarda mapa_internet.png y la tabla territorial.
~~~

**Antes de avanzar.** Contrasta un valor territorial con la tabla. En la nota, distingue los límites del GeoJSON de los datos de ENAPRES 2025. No se necesitan shapefiles.

## Alternativas e informe

### 7. Solicitar una visualización complementaria

~~~text
A partir de las tablas verificadas, genera una sola alternativa con matplotlib. Si interesa el orden territorial, usa ax.scatter con departamentos ordenados por porcentaje de internet. Si interesa comparar varios servicios por territorio, calcula sus porcentajes ponderados y usa ax.imshow con una escala común de 0 a 100 %. Si interesa contrastar composición urbana y rural, usa barras apiladas al 100 % con ax.barh para Con internet y Sin internet. Devuelve el gráfico elegido y una frase sobre qué pregunta permite responder.
~~~

**Antes de avanzar.** Este paso es opcional. El mapa, las barras y el histograma ya permiten cumplir con tres visualizaciones distintas.

### 8. Integrar el informe en un solo prompt

~~~text
Reúne el código verificado en practica_s1/informe_s1.qmd, con motor Jupyter y rutas relativas que funcionen desde la ubicación del QMD. Incluye las tablas de servicios y habitaciones con Great Tables, y tres figuras distintas, una de ellas el mapa. Conserva la tabla territorial como comprobación. Indica fuente, período y criterio de ponderación en cada salida. Redacta dos hallazgos a partir de los resultados calculados, sin atribuir causas. Ejecuta quarto render practica_s1/informe_s1.qmd solo cuando el entorno esté listo. Si falla, muestra el error y propone un ajuste puntual.
~~~

**Antes de avanzar.** Abre el HTML y comprueba que tablas, figuras y hallazgos correspondan a la misma ejecución. Entrega un solo informe por pareja.

## Equivalencias entre Python y R

Cada equivalente de R responde a la misma tarea. Antes de comparar cifras, aplica los mismos filtros, pesos y reglas de faltantes. En clase trabajaremos solo con Python.

Documentación: [pandas](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html), [NumPy](https://numpy.org/doc/stable/reference/generated/numpy.average.html), [Matplotlib](https://matplotlib.org/stable/api/axes_api.html), [Great Tables](https://posit-dev.github.io/great-tables/reference/GT.html), [sf](https://r-spatial.github.io/sf/reference/st_read.html), [ggplot2](https://ggplot2.tidyverse.org/reference/), [gt](https://gt.rstudio.com/reference/)

| Análisis o herramienta | Python: paquete y función | R: paquete y función |
|---|---|---|
| Lectura y revisión de un CSV | pandas: read_csv(), info(), isna(), duplicated() | readr::read_csv(); dplyr::glimpse(); base::is.na(), base::duplicated() |
| Frecuencias y porcentajes | pandas: value_counts() con normalize=True para proporciones | dplyr::count() y dplyr::mutate(); base::prop.table() |
| Porcentaje ponderado de un indicador 0/1 | numpy.average(x, weights=w), multiplicado por 100 | stats::weighted.mean(x, w), multiplicado por 100 |
| Resumen de una variable numérica | pandas: Series.describe(), quantile() | base::summary(); stats::sd(), stats::quantile() |
| Barras, histograma y cajas | matplotlib: Axes.barh(), hist(), boxplot() | ggplot2::geom_col(), geom_histogram(), geom_boxplot() |
| Resumen por departamento | pandas: DataFrame.groupby(); numpy.average() | dplyr::group_by(), summarise(); stats::weighted.mean() |
| GeoJSON, unión y mapa | json.load(); pandas.merge() con validación 1:1; matplotlib: Polygon y PatchCollection | sf::st_read(); dplyr::left_join() con relación 1:1; ggplot2::geom_sf() |
| Puntos y mapa de calor | matplotlib: Axes.scatter(), imshow() | ggplot2::geom_point(), geom_tile() |
| Tabla formateada y exportación | great_tables.GT(); as_raw_html(); pandas: DataFrame.to_csv() | gt::gt(), gt::gtsave(); readr::write_csv() sobre los datos |
| Informe reproducible | Quarto con Jupyter y bloques {python} | Quarto con knitr y bloques {r} |

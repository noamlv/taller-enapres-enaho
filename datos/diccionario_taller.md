# Diccionario del taller

## ENAPRES 2025

Archivo: `enapres_servicios_2025.csv`. Unidad: hogar. 40 810 filas, enero–diciembre de 2025. Fuente: capítulo 100E de los microdatos descargados por el docente. No se fusionan registros de personas ni se repite un hogar por sus integrantes.

| Variable | Etiqueta y construcción |
|---|---|
| id_hogar | Llave de CONGLOMERADO, VIVIENDA, HOGAR, NSELV y PER. |
| conglomerado | Código original de conglomerado. |
| anio, mes | Año y mes de entrevista. |
| departamento_codigo | CCDD, código de dos posiciones. Leer como texto. |
| departamento | NOMBREDD. Incluye Callao como ámbito separado. |
| area | AREA: 1 = Urbano, 2 = Rural. |
| habitaciones | P105. Habitaciones sin baño, cocina, pasadizos ni garaje. |
| electricidad | P113: 1 se recodifica a 1; 2 a 0. Electricidad de red pública. |
| internet | P189_14: 1 = conexión a internet; 0 = opción no marcada en la batería de tenencia del hogar. |
| desague_red | P170 en 1, 2 o 9 = 1; otras conexiones válidas = 0. Incluye red pública de la casa del vecino. |
| peso_hogar | FACTOR del capítulo 100E. Factor de expansión anual de hogares. |

Los vacíos representan información no disponible, nunca una respuesta negativa automática. Los porcentajes de servicios y del mapa se ponderan con `peso_hogar`. Se informa explícitamente cuando una distribución es sin ponderar. No se generan intervalos de precisión territoriales en la primera sesión.

El GeoJSON tiene 25 polígonos o geometrías departamentales y se enlaza por nombre normalizado. La validación debe comprobar que todos los ámbitos coincidan exactamente una vez. No separar Lima Metropolitana de Lima con esta geometría. No pintar faltantes como cero. La procedencia de la geometría es el archivo del proyecto docente, sin atribución adicional de autoridad cartográfica.

## ENAHO abril–junio de 2026

Archivo: `enaho_economia_2026.csv`. Unidad: hogar. 7 801 filas. Fuente: módulo 601 y base de hogares previamente preparada con el cuestionario 01B2. No es una base anual completa.

| Variable | Etiqueta y construcción |
|---|---|
| id_hogar | Llave original: ANIO, MES, CONGLOME, VIVIENDA, HOGAR. |
| conglomerado | CONGLOME, conservado como texto. |
| anio, mes | 2026 y meses 4, 5, 6. |
| area | ESTRATO 1 a 6 = Urbano; 7 y 8 = Rural. |
| compras_alimentos_15d | Suma de P601C entre productos detallados comprados (P601B=1 y P601A1=1). Excluye códigos terminados en 00 y alimentos para animales (49xx). Incluye bebidas y alimentos preparados del módulo. Soles corrientes, últimos 15 días. |
| minimo_mensual | P38 del 01B2: monto mínimo mensual que el hogar declara necesitar para vivir. Soles mensuales. Es una valoración del informante, no ingreso observado. |
| productos_alimentos | Número de productos detallados obtenidos o consumidos (P601B=1), excluyendo agregados y 49xx. No mide calidad de dieta. |
| peso_hogar | FACTOR_HOGAR de la base preparada. Factor del universo de hogares. |

En compras, un hogar con respuesta al módulo y sin compras registradas toma 0. Si carece de respuestas o tiene una compra con monto faltante, se conserva el vacío. Las compras registradas no representan consumo valorizado, gasto total ni el agregado oficial utilizado para medir pobreza. No se imputan montos ni se excluyen extremos por conveniencia.

Se utilizan casos disponibles por análisis y casos completos para la regresión. Pearson, Spearman y Welch son ejercicios clásicos sin corrección del diseño. La regresión usa OLS con errores estándar HC3, sin ajuste por diseño. Se revisan la forma funcional, la varianza de los errores, la colinealidad y la influencia. El archivo no tiene un orden temporal individual para contrastar autocorrelación. Los resultados se interpretan como asociaciones, sin atribución causal.

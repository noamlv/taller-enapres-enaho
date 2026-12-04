# Prompts para OpenCode y Python · Sesión 2

**Inferencia y regresión con ENAHO**
MGPP PUCP 2026-2 · Noam López Villanes · 3 de diciembre de 2026

Copia a OpenCode un prompt a la vez. Pídele que muestre el código y las salidas antes de pasar al siguiente. Trabaja desde Laboratorio, con el entorno preparado. No autorices instalaciones ni cambios a datos o resultados de referencia. Si el entorno falla, consulta analisis_enapres_enaho.html y sigue la ejecución en pareja.

## Exploración y correlación

### 1. Abrir la base y verificar unidades

~~~text
Lee datos/diccionario_taller.md y datos/enaho_economia_2026.csv con pandas.read_csv. Revisa duplicados por id_hogar, meses, categorías de area y faltantes en compras_alimentos_15d y minimo_mensual. En las salidas usa las etiquetas Compras alimentarias en 15 días y Monto mínimo mensual declarado. No reemplaces faltantes por cero ni elimines montos válidos. Reporta cuántos hogares hay y qué variables se necesitan para cada análisis.
~~~

**Antes de avanzar.** Son 7 801 hogares de abril a junio de 2026. Ambos montos están en soles, pero el mínimo declarado no es ingreso observado.

### 2. Dibujar la relación entre los montos

~~~text
Usa pandas.DataFrame.dropna sobre las dos variables monetarias. Con matplotlib.pyplot y ax.scatter, coloca el Monto mínimo mensual declarado en X y las Compras alimentarias en 15 días en Y. Usa puntos pequeños y transparencia para ver la concentración. Puedes distinguir áreas por color, sin separar el cálculo principal. No recortes extremos para mejorar la apariencia. Guarda dispersion.png en practica_s2/ y anota los casos incluidos.
~~~

**Antes de avanzar.** Verifica unidades y períodos en los ejes. Describe el sentido y la forma de la nube antes de mirar los coeficientes.

### 3. Calcular Pearson y Spearman

~~~text
Usa los mismos pares válidos que en la dispersión. Calcula scipy.stats.pearsonr(x, y) para asociación lineal y scipy.stats.spearmanr(x, y) para asociación monótona por rangos. Presenta con great_tables.GT el método, el coeficiente, el número de pares y el valor p clásico, en notación científica cuando sea pequeño. Exporta CSV y HTML. Interpreta signo y magnitud junto con el gráfico. Aclara que no hay ajuste por el diseño muestral.
~~~

**Antes de avanzar.** De referencia, Pearson es cercano a 0,356 y Spearman a 0,399. Es una asociación, no un efecto causal.

## Diferencias de medias y regresión

### 4. Comparar medias urbanas y rurales con Welch

~~~text
Selecciona casos con compras alimentarias y área válidas, sin exigir mínimo mensual. Con pandas, forma los vectores urbano y rural y resume n, media, mediana y desviación estándar por grupo. Ejecuta scipy.stats.ttest_ind(urbano, rural, equal_var=False, alternative="two-sided"). Reporta urbano menos rural en soles por 15 días, grados de libertad, valor p y el intervalo del 95 % de la diferencia con resultado.confidence_interval(confidence_level=.95). Presenta una tabla con great_tables.GT, sin ajuste por diseño muestral.
~~~

**Antes de avanzar.** La diferencia de referencia es aproximadamente S/ 69,8. El intervalo de esa diferencia no se calcula comparando si se superponen los intervalos de cada media.

### 5. Graficar las medias y sus intervalos

~~~text
Con los casos del contraste anterior, calcula el intervalo t del 95 % para cada media con scipy.stats.t.interval, grados de libertad n−1 y error estándar s/√n. Usa matplotlib Axes.errorbar para poner un punto por área y su intervalo horizontal, con etiquetas en soles por 15 días. Guarda medias_por_area.png. Mantén separado el intervalo de la diferencia que calculaste con Welch.
~~~

**Antes de avanzar.** Los puntos deben coincidir con las medias de la tabla. Los intervalos son clásicos y no incorporan el diseño de la encuesta.

### 6. Ajustar la regresión lineal múltiple

~~~text
Con pandas, conserva casos completos en compras_alimentos_15d, minimo_mensual, area y mes. Crea minimo_miles = minimo_mensual / 1000 y urbano = 1 para Urbano y 0 para Rural. Con statsmodels.formula.api.ols, ajusta compras_alimentos_15d ~ minimo_miles + urbano + C(mes, Treatment(reference=4)). Usa fit(cov_type="HC3", use_t=False). Reporta n, R², coeficientes e IC 95 % con etiquetas en español en una tabla de Great Tables. Grafica con matplotlib Axes.errorbar los coeficientes del mínimo mensual y del área con sus intervalos y una línea en cero.
~~~

**Antes de avanzar.** Verifica que las referencias sean rural y abril. El modelo usa 6 782 casos completos; S/ 1 000 más de mínimo mensual se asocian con cerca de S/ 42,2 más en compras, a igual área y mes.

## Diagnósticos e informe

### 7. Revisar supuestos e influencia

~~~text
Usa fit.resid y fit.fittedvalues para graficar residuos frente al ajuste con ax.hexbin y una línea en cero. Describe curvatura y cambios de dispersión. Usa statsmodels.api.qqplot para mirar las colas. Con statsmodels.stats.outliers_influence.variance_inflation_factor calcula VIF sobre fit.model.exog por columna, sin reportar la constante. Con fit.get_influence().cooks_distance[0] identifica el caso más influyente y comenta por qué no se elimina automáticamente. Si se solicita, complementa con linear_reset y het_breuschpagan de statsmodels.stats.diagnostic. No apliques Durbin–Watson al orden del CSV: los hogares no forman una serie temporal.
~~~

**Antes de avanzar.** Registra un indicio y su implicación. HC3 modifica errores estándar ante varianza desigual; no corrige forma funcional ni dependencia entre hogares.

### 8. Integrar y verificar el informe

~~~text
Reúne en practica_s2/informe_s2.qmd el análisis ya comprobado, con motor Jupyter y rutas relativas correctas. Incluye tablas de correlación, Welch y regresión con Great Tables. Agrega tres figuras: dispersión, medias con intervalos y coeficientes con intervalos. Añade una observación del diagnóstico, la cantidad de casos por análisis y el prompt usado. Distingue montos mensuales de compras de 15 días y evita conclusiones causales o poblacionales. Ejecuta quarto render practica_s2/informe_s2.qmd con el entorno activo y revisa la salida.
~~~

**Antes de avanzar.** El diagnóstico apoya la interpretación del modelo. No exige estimar un modelo ponderado ni entregar un cuarto gráfico.

## Equivalencias entre Python y R

Usa la misma muestra, grupos de referencia y método de inferencia. En R, car::vif() puede agrupar factores y devolver GVIF; no es idéntico al VIF por columna. Los contrastes de diagnóstico pueden usar configuraciones distintas.

Documentación: [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html), [statsmodels](https://www.statsmodels.org/stable/diagnostic.html), [R stats](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/00Index.html), [lmtest](https://cran.r-project.org/package=lmtest), [sandwich](https://cran.r-project.org/package=sandwich), [car](https://cran.r-project.org/package=car)

| Análisis o herramienta | Python: paquete y función | R: paquete y función |
|---|---|---|
| Pares completos y dispersión | pandas: DataFrame.dropna(); matplotlib: Axes.scatter() | stats::complete.cases(); ggplot2::geom_point() |
| Correlación lineal de Pearson | scipy.stats.pearsonr(x, y) | stats::cor.test(x, y, method="pearson") |
| Correlación de Spearman | scipy.stats.spearmanr(x, y) | stats::cor.test(x, y, method="spearman", exact=FALSE) |
| Welch e IC de la diferencia | scipy.stats.ttest_ind(u, r, equal_var=False); confidence_interval() | stats::t.test(u, r, var.equal=FALSE) |
| Intervalos por grupo y gráficos | scipy.stats.t.interval(); matplotlib: Axes.errorbar() | stats::qt(); ggplot2::geom_point(), geom_errorbar() |
| Regresión lineal múltiple | statsmodels.formula.api.ols().fit(); C() para un predictor categórico | stats::lm(); base::factor() y stats::relevel() |
| Errores robustos HC3 | statsmodels: fit(cov_type="HC3", use_t=False) | sandwich::vcovHC(type="HC3"); lmtest::coeftest(df=Inf) |
| Residuos, linealidad y varianza | statsmodels: resid, fittedvalues, qqplot(); diagnostic.linear_reset(), het_breuschpagan() | stats::residuals(), fitted(), qqnorm(); lmtest::resettest(), bptest() |
| Colinealidad y casos influyentes | statsmodels: variance_inflation_factor(); get_influence().cooks_distance | car::vif(); stats::cooks.distance() |
| Autocorrelación, solo con orden pertinente | statsmodels: stattools.durbin_watson() | lmtest::dwtest() |
| Tablas e informe | great_tables.GT(); Quarto con Jupyter | gt::gt(); Quarto con knitr |

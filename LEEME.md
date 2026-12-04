# Laboratorio de ENAPRES y ENAHO con OpenCode y Python

Abra esta carpeta completa en OpenCode. La primera sesión usa ENAPRES 2025 para descriptivos y visualización de servicios; la segunda usa ENAHO abril–junio de 2026 para correlación, diferencias de medias y regresión sobre economía del hogar. Lea `datos/diccionario_taller.md` antes de analizar.

## Preparación

Instale Python 3.12 o 3.13, Quarto y OpenCode. Antes de la sesión, abra OpenCode y confirme que puede usar un modelo con el proveedor de su elección. Consulte las [instrucciones de OpenCode](https://opencode.ai/docs/) y la [guía de Quarto para Python](https://quarto.org/docs/computations/python.html).

Desde una terminal ubicada en esta carpeta, en macOS o Linux ejecute:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export QUARTO_PYTHON="$PWD/.venv/bin/python"
quarto render analisis_enapres_enaho.qmd
```

En Windows use PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:QUARTO_PYTHON = (Resolve-Path .\.venv\Scripts\python.exe).Path
quarto render analisis_enapres_enaho.qmd
```

Abra `analisis_enapres_enaho.html` en el navegador para consultar la referencia. Si su instalación todavía no está lista, siga la ejecución del docente y haga la práctica en pareja con el HTML. Configure el entorno antes de clase: la práctica con OpenCode empieza desde el inicio, sin descargar nuevos datos.

## Trabajo de las dos sesiones

1. Siga [los prompts de la sesión 1](prompts_sesion_1.md) para generar tablas y visualizaciones de `datos/enapres_servicios_2025.csv`, incluido un mapa con `datos/peru_departamentos.geojson`. Entregue un informe con tablas, tres gráficos y dos hallazgos.
2. Siga [los prompts de la sesión 2](prompts_sesion_2.md) para dispersión, correlaciones, Welch y regresión lineal con `datos/enaho_economia_2026.csv`. Entregue un informe con los tres análisis comentados, tres gráficos y el prompt.
3. Consulte `analisis_taller.py`: contiene todos los cálculos, tablas de Great Tables y gráficos que ejecuta el QMD. Para regenerar solo las salidas ejecute `python analisis_taller.py` con el entorno activo, o `.\.venv\Scripts\python.exe analisis_taller.py` en Windows. Los archivos se guardan en `resultados`.

`preparar_extractos.py` documenta la reconstrucción desde la carpeta Encuesta original del docente. No se ejecuta durante la clase: los CSV están listos. Uso opcional: `python preparar_extractos.py --fuentes /ruta/Encuesta`.

Los porcentajes descriptivos de servicios usan el factor de hogares. Los resúmenes sin ponderar se identifican. Pearson, Spearman, Welch y la regresión son ejemplos didácticos sin ajuste por el diseño muestral. La regresión se acompaña de gráficos de residuos, VIF y diagnóstico de influencia. Evite generalización poblacional automática o atribución causal.

Abra únicamente la carpeta del laboratorio en el agente. Antes de enviar contenido al proveedor, verifique que sea público o que tenga autorización de uso. Mantenga claves y datos personales fuera del proyecto. Revise las diferencias y apruebe solamente los cambios o comandos que pueda explicar.

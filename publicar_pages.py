"""Copia los HTML renderizados a docs/ para GitHub Pages y genera un índice.
Ejecutar desde la carpeta del proyecto, después de renderizar los qmd."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / 'docs'
DOCS.mkdir(exist_ok=True)

PAGINAS = [
    ('informe_s2.html', ROOT / 'practica_s2' / 'informe_s2.html',
     'Práctica Sesión 2 · Informe final',
     'Correlación, Welch, regresión OLS con HC3 y diagnóstico, con tres figuras y tablas.'),
    ('validacion_enaho.html', ROOT / 'validacion_enaho.html',
     'Validación y análisis completo ENAHO',
     'Validación de la base, dispersión, correlograma, Welch, medias, regresión y supuestos.'),
]

for destino, origen, _, _ in PAGINAS:
    if not origen.exists():
        raise SystemExit(f'Falta {origen}; renderice primero los qmd.')
    shutil.copyfile(origen, DOCS / destino)

tarjetas = '\n'.join(
    f'<a class="card" href="{destino}"><h2>{titulo}</h2><p>{desc}</p></a>'
    for destino, _, titulo, desc in PAGINAS)

(DOCS / 'index.html').write_text(f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Taller ENAPRES / ENAHO · MGPP PUCP</title>
<style>
  body {{ font-family: Georgia, serif; color: #12345a; background: #f7f9fb;
         max-width: 860px; margin: 0 auto; padding: 2.5rem 1.2rem; }}
  h1 {{ font-size: 1.7rem; }}
  p.lead {{ color: #505b66; }}
  .card {{ display: block; background: #fff; border: 1px solid #dbe4ec;
          border-radius: 10px; padding: 1.1rem 1.3rem; margin: 1rem 0;
          text-decoration: none; color: #12345a; }}
  .card:hover {{ border-color: #187f83; }}
  .card h2 {{ margin: 0 0 .4rem; font-size: 1.15rem; color: #187f83; }}
  .card p {{ margin: 0; color: #505b66; font-size: .95rem; }}
  footer {{ margin-top: 2rem; font-size: .85rem; color: #505b66; }}
</style>
</head>
<body>
<h1>Servicios públicos y economía del hogar</h1>
<p class="lead">Taller Data Mining y uso de IA para la búsqueda y análisis de información ·
MGPP PUCP 2026-2 · Noam López Villanes. Informes reproducibles con Quarto (Python).</p>
{tarjetas}
<footer>Los ejercicios son clásicos, sin ajuste por el diseño muestral: describen asociaciones
en los extractos, no efectos causales ni estimaciones poblacionales oficiales.</footer>
</body>
</html>
""", encoding='utf-8')

print('docs/ listo:', sorted(p.name for p in DOCS.iterdir()))

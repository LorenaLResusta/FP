"""Genera tools/fp_red.json, los datos de la navegación entre asignaturas que muestra cada web de apuntes
(mapa de asignaturas en el menú, bloque «Conecta con otras asignaturas» al final de cada página
y, en las prácticas, «Conceptos que trabajas en esta práctica»). Las prácticas de cada concepto están en tools/practicas.py.

    python3 tools/red.py

Los textos en valenciano están en tools/traduccions_val.json (si falta uno, se usa el castellano).
También actualiza los conceptos de mapa.html.
Copia el fichero resultante como data/fp_red.json en cada repositorio de asignatura.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from datos import ASIGNATURAS, CONCEPTOS  # noqa: E402
from practicas import PRACTICAS  # noqa: E402

# Nivel de cada asignatura en el recorrido: 1 base (1.º curso), 2 refuerzo (2.º ASIR), 3 ampliación (especialización)
NIVEL = {"gbd": 1, "bbdd": 1, "digitalizacion": 1, "iaw": 2, "asgbd": 2, "sad": 2, "despliegue": 3, "mantenimiento": 3, "bbdd-nube": 3}
# Webs con los mismos apuntes en valenciano (content.val con la misma estructura): sus páginas en valenciano enlazan a /val/
VAL = {"gbd", "bbdd", "iaw", "bbdd-nube"}
TRAD = json.loads((Path(__file__).parent / "traduccions_val.json").read_text(encoding="utf-8"))
CORTO = {"gbd": "GBD", "bbdd": "BBDD", "digitalizacion": "Digitalización", "iaw": "IAW", "asgbd": "ASGBD", "sad": "SAD",
         "despliegue": "Despliegue", "mantenimiento": "Mantenimiento", "bbdd-nube": "BBDD nube"}

datos = {
    "portal": "https://lorenalresusta.github.io/FP/mapa.html",
    "asignaturas": [{"id": k, "corto": CORTO[k], "nombre": ASIGNATURAS[k]["nombre"], "curso": ASIGNATURAS[k]["curso"],
                     "url": ASIGNATURAS[k]["web"], "nivel": n, "val": k in VAL} for k, n in NIVEL.items()],
    "conceptos": [{"nombre": n, "desc": d, "nombre_val": TRAD.get(n, n), "desc_val": TRAD.get(d, d),
                   "enlaces": [{"a": k, "ruta": r, "texto": t, "texto_val": TRAD.get(t, t), "nivel": NIVEL[k]}
                                                      for k, r, t in enlaces if k in NIVEL],
                   "practicas": [{"a": k, "ruta": r, "texto": t, "texto_val": TRAD.get(t, t), "nivel": NIVEL[k]}
                                 for k, r, t in PRACTICAS.get(n, []) if k in NIVEL]}
                  for n, d, enlaces in CONCEPTOS],
}
# El mapa de conocimientos (mapa.html) lleva los mismos conceptos incrustados entre dos marcas
CLAVE_MAPA = {"digitalizacion": "dig", "despliegue": "des", "mantenimiento": "man", "bbdd-nube": "nub"}
mapa = Path(__file__).resolve().parent.parent / "mapa.html"
html = mapa.read_text(encoding="utf-8")
ini, fin = "const C=[\n", "/*CONCEPTOS:fin*/"
filas = ",\n".join(" " + json.dumps([n, d, [[CLAVE_MAPA.get(k, k), r, t] for k, r, t in enl if k in NIVEL],
                                      [[CLAVE_MAPA.get(k, k), r, t] for k, r, t in PRACTICAS.get(n, []) if k in NIVEL]], ensure_ascii=False)
                   for n, d, enl in CONCEPTOS)
a, b = html.index(ini) + len(ini), html.index(fin)
mapa.write_text(html[:a] + filas + "\n" + html[b:], encoding="utf-8")

salida = Path(__file__).parent / "fp_red.json"
salida.write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("Generado", salida)

"""Genera tools/fp_red.json, los datos de la navegación entre asignaturas que muestra cada web de apuntes
(mapa de asignaturas en el menú, bloque «Conecta con otras asignaturas» al final de cada página
y, en las prácticas, «Conceptos que trabajas en esta práctica»). Las prácticas de cada concepto están en tools/practicas.py.

    python3 tools/red.py

Los textos en valenciano están en tools/traduccions_val.json (si falta uno, se usa el castellano).
También actualiza los conceptos de mapa.html.
Copia el fichero resultante como data/fp_red.json en cada repositorio de asignatura.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from datos import ASIGNATURAS, CICLOS, CONCEPTOS  # noqa: E402
from practicas import PRACTICAS  # noqa: E402

# Nivel de cada asignatura en el recorrido: 1 base (1.º curso), 2 refuerzo (2.º ASIR), 3 ampliación (especialización)
NIVEL = {"gbd": 1, "redes": 1, "bbdd": 1, "digitalizacion": 2, "sostenibilidad": 2, "sri": 2, "iaw": 2, "asgbd": 2, "sad": 2, "acceso": 2, "pro": 1, "lmsgi": 1, "devops": 3, "despliegue": 3, "integracion": 3, "incidentes": 3, "hacking": 3, "normativa": 3, "mantenimiento": 3, "bbdd-nube": 3, "redes-nube": 3,
         "ia-aa": 3, "etl": 3, "depuracion": 3, "modelos-aa": 3, "componentes-aa": 3, "analitica": 3, "modelos-ia": 3, "sistemas-aa": 3, "programacion-ia": 3,
         "curso-git": 1, "curso-docker": 1, "curso-kubernetes": 2, "pildoras": 1}
# Webs con los mismos apuntes en valenciano (content.val con la misma estructura): sus páginas en valenciano enlazan a /val/
VAL = {"gbd", "bbdd", "iaw", "bbdd-nube"}
TRAD = json.loads((Path(__file__).parent / "traduccions_val.json").read_text(encoding="utf-8"))
CORTO = {"gbd": "GBD", "redes": "PAR", "bbdd": "BBDD", "digitalizacion": "Digitalización", "sostenibilidad": "Sostenibilidad", "sri": "SRI", "iaw": "IAW", "asgbd": "ASGBD", "sad": "SAD", "acceso": "AD", "pro": "PRO", "lmsgi": "LMSGI",
         "devops": "DevOps", "despliegue": "Despliegue", "integracion": "Integración continua", "incidentes": "Incidentes", "hacking": "Hacking ético", "normativa": "Normativa", "mantenimiento": "Mantenimiento", "bbdd-nube": "BBDD nube", "redes-nube": "Redes nube",
         "ia-aa": "IA y AA", "etl": "ETL", "depuracion": "Depuración", "modelos-aa": "Modelos AA", "componentes-aa": "Componentes AA", "analitica": "Analítica", "modelos-ia": "Modelos IA", "sistemas-aa": "Sistemas AA", "programacion-ia": "Programación IA",
         "curso-git": "Curso de Git", "curso-docker": "Curso de Docker", "curso-kubernetes": "Curso de Kubernetes", "pildoras": "Píldoras formativas"}


def ident(nombre):
    """Mismo identificador que usa mapa.html para cada concepto (#c-...)."""
    t = "".join(ch for ch in unicodedata.normalize("NFD", nombre) if not unicodedata.combining(ch)).lower()
    return "c-" + re.sub(r"[^a-z0-9]+", "-", t).strip("-")


# Ciclos: el camino de cada uno, en orden, y lo que viene después (la especialización continúa ASIR, DAM y DAW)
PAGINA = {"asir": "asir.html", "dam": "dam.html", "daw": "daw.html", "especializacion": "especializacion.html"}
ESP = next(c for c in CICLOS if c["id"] == "especializacion")
PASOS_ESP = [(g, k) for g, ks in ESP["grupos"] for k in ks if k in NIVEL]
PASOS_ESP.sort(key=lambda gk: (0 if gk[1].startswith("curso-") else 1))  # primero los cursos de apoyo


def camino(c):
    propios = [{"a": k, "grupo": g, "propio": True} for g, ks in c["grupos"] for k in ks if k in NIVEL]
    if c["id"] == "especializacion":
        return sorted(propios, key=lambda x: 0 if x["a"].startswith("curso-") else 1)
    orden = {"1.º curso": 0, "2.º curso": 2}
    propios.sort(key=lambda x: orden.get(x["grupo"], 3))
    return propios + [{"a": k, "grupo": "Después del ciclo · " + ESP["sigla"], "propio": False} for g, k in PASOS_ESP]


CICLOS_RED = [{"id": c["id"], "sigla": c["sigla"], "nombre": c["nombre"],
               "url": "https://lorenalresusta.github.io/FP/" + PAGINA[c["id"]], "pasos": camino(c)}
              for c in CICLOS if c["id"] in PAGINA]
for c in CICLOS_RED:
    if c["id"] == "especializacion":
        c["antes"] = [{"sigla": o["sigla"], "url": o["url"]} for o in CICLOS_RED if o["id"] != "especializacion"]


def unidades(k_r):
    return {(k, r.split("#")[0].split("/")[0]) for k, r, _ in k_r if k in NIVEL}


def relacionados(n, enl):
    """Conceptos que se trabajan en las mismas unidades o asignaturas, de más a menos cercanos."""
    mias = unidades(enl + PRACTICAS.get(n, []))
    asig = {k for k, _, _ in enl if k in NIVEL}
    pt = []
    for o, _, oe in CONCEPTOS:
        if o == n:
            continue
        u = len(mias & unidades(oe + PRACTICAS.get(o, [])))
        a = len(asig & {k for k, _, _ in oe if k in NIVEL})
        if u or a > 1:
            pt.append((u * 3 + a, o))
    return [ident(o) for _, o in sorted(pt, key=lambda x: -x[0])[:5]]


datos = {
    "portal": "https://lorenalresusta.github.io/FP/mapa.html",
    "asignaturas": [{"id": k, "corto": CORTO[k], "nombre": ASIGNATURAS[k]["nombre"], "curso": ASIGNATURAS[k]["curso"],
                     "url": ASIGNATURAS[k]["web"], "nivel": n, "val": k in VAL,
                     "ciclos": [c["id"] for c in CICLOS_RED if any(x["a"] == k and x["propio"] for x in c["pasos"])]}
                    for k, n in NIVEL.items()],
    "ciclos": CICLOS_RED,
    "conceptos": [{"id": ident(n), "rel": relacionados(n, enlaces), "nombre": n, "desc": d, "nombre_val": TRAD.get(n, n), "desc_val": TRAD.get(d, d),
                   "enlaces": [{"a": k, "ruta": r, "texto": t, "texto_val": TRAD.get(t, t), "nivel": NIVEL[k]}
                                                      for k, r, t in enlaces if k in NIVEL],
                   "practicas": [{"a": k, "ruta": r, "texto": t, "texto_val": TRAD.get(t, t), "nivel": NIVEL[k]}
                                 for k, r, t in PRACTICAS.get(n, []) if k in NIVEL]}
                  for n, d, enlaces in CONCEPTOS],
}
# El mapa de conocimientos (mapa.html) lleva los mismos conceptos incrustados entre dos marcas
CLAVE_MAPA = {"digitalizacion": "dig", "sostenibilidad": "sos", "devops": "dvo", "integracion": "ci", "incidentes": "inc", "hacking": "hac", "normativa": "nor", "despliegue": "des", "mantenimiento": "man", "bbdd-nube": "nub", "redes-nube": "rnu",
              "ia-aa": "iaa", "etl": "etl", "depuracion": "dep", "modelos-aa": "mod", "componentes-aa": "cmp", "analitica": "ana", "modelos-ia": "mia", "sistemas-aa": "saa", "programacion-ia": "pia",
              "curso-git": "git", "curso-docker": "dkr", "curso-kubernetes": "k8s", "pildoras": "pld"}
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

#!/usr/bin/env python3
"""Genera las páginas HTML del portal de FP a partir de tools/datos.py.

Uso (desde la raíz del repositorio):  python3 tools/generar.py
Las páginas generadas (index.html, <ciclo>.html, conceptos.html) se suben al repositorio tal cual:
GitHub Pages las publica sin ningún paso de construcción.
"""
from html import escape as e
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from datos import ASIGNATURAS, CICLOS, CONCEPTOS  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
URL = "https://lorenalresusta.github.io/FP/"


# Sección «Curiosidades y casos reales» de la portada (datos en js/curiosidades.js, de tools/curiosidades.py)
CURIOS_SECCION = '  <section class="curios" aria-labelledby="curios-t">\n    <h2 id="curios-t">Curiosidades y casos reales</h2>\n    <p class="curios-intro">Cada unidad de los apuntes incluye un <b>«¿Sabías que…?»</b> y un <b>caso real</b>, todos con su fuente. Aquí tienes dos al azar.</p>\n    <div class="fpc-par" id="fpc-par" aria-live="polite"></div>\n    <button type="button" class="boton boton-sec" id="fpc-otra">Ver otros dos ↻</button>\n  </section>\n'
CURIOS_SCRIPT = '<script src="js/curiosidades.js"></script>\n<script>\n(function(){var L=window.FPC||[],par=document.getElementById("fpc-par"),b=document.getElementById("fpc-otra");if(!L.length||!par)return;\nfunction esc(t){return String(t).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;"}[c]})}\nfunction una(tipo){var l=L.filter(function(x){return x.tipo===tipo});var x=l[Math.floor(Math.random()*l.length)];var s=tipo==="sabias";\nreturn \'<article class="fpc fpc-\'+tipo+\'"><p class="fpc-et"><span aria-hidden="true">\'+(s?"💡":"🌍")+\'</span>\'+(s?"¿Sabías que…?":"Caso real")+\'</p><h3>\'+esc(x.titulo)+\'</h3><p>\'+esc(x.texto)+\'</p><p class="fpc-f">Fuente: <a href="\'+esc(x.url)+\'" target="_blank" rel="noopener">\'+esc(x.fuente)+\'</a> ↗</p><p class="fpc-a"><a href="\'+esc(x.w)+\'">En los apuntes de \'+esc(x.a)+\' →</a></p></article>\'}\nfunction pinta(){par.innerHTML=una("sabias")+una("caso")}\npinta();b.addEventListener("click",pinta)})();\n</script>\n'


def secuencia():
    return [("index.html", "Inicio", "inicio")] + [(f"{c['id']}.html", c["sigla"], c["id"]) for c in CICLOS] \
        + [("conceptos.html", "Relación entre asignaturas", "conceptos"), ("mapa.html", "Mapa de conocimientos", "mapa")]


def anterior_siguiente(activo):
    """Botones Anterior / Siguiente en el orden del menú."""
    s = secuencia()
    i = [k for _, _, k in s].index(activo)
    ant = f'<a class="pn-a" rel="prev" href="{s[i-1][0]}"><small>← Anterior</small><span>{e(s[i-1][1])}</span></a>' if i > 0 else "<span></span>"
    sig = f'<a class="pn-s" rel="next" href="{s[i+1][0]}"><small>Siguiente →</small><span>{e(s[i+1][1])}</span></a>' if i < len(s) - 1 else ""
    return f'<nav class="pn" aria-label="Navegación entre páginas">{ant}{sig}</nav>'


def json_ld(titulo, activo, descripcion):
    """Datos estructurados (schema.org) de cada página del portal."""
    url = URL + ("" if activo == "inicio" else f"{activo}.html")
    d = {"@context": "https://schema.org", "@type": "WebSite" if activo == "inicio" else "CollectionPage",
         "name": "Apuntes de FP de Informática" if activo == "inicio" else titulo, "url": url,
         "description": descripcion, "inLanguage": "es-ES",
         "author": {"@type": "Person", "name": "Lorena López Resusta"}}
    if activo != "inicio":
        d["isPartOf"] = {"@type": "WebSite", "name": "Apuntes de FP de Informática", "url": URL}
    c = next((c for c in CICLOS if c["id"] == activo), None)
    if c:
        claves = [k for _, ks in c["grupos"] for k in ks]
        d["about"] = {"@type": "EducationalOccupationalProgram", "name": c["nombre"], "educationalProgramMode": c["tipo"]}
        d["hasPart"] = [{"@type": "Course", "name": ASIGNATURAS[k]["nombre"], "url": ASIGNATURAS[k]["web"],
                         "courseCode": ASIGNATURAS[k]["codigo"], "description": ASIGNATURAS[k]["resumen"]} for k in claves]
    return json.dumps(d, ensure_ascii=False).replace("</", "<\\/")


def llms():
    """llms.txt: el portal en texto plano para asistentes de IA (https://llmstxt.org)."""
    out = ["# Apuntes de FP de Informática", "",
           "> Portal de apuntes de Formación Profesional de Informática (curso 2026/27): ciclos, asignaturas y conceptos comunes. "
           "Cada web de asignatura tiene su propio llms.txt y una versión en texto plano (index.txt) de cada página.", "",
           "## Páginas del portal", ""]
    for h, t, k in secuencia():
        out.append(f"- [{t}]({URL}{'' if h == 'index.html' else h})")
    for c in CICLOS:
        out += ["", f"## {c['sigla']} · {c['nombre']} ({c['tipo']})", ""]
        for grupo, ks in c["grupos"]:
            for k in ks:
                a = ASIGNATURAS[k]
                cod = f"módulo {a['codigo']}" if a["codigo"][:1].isdigit() else a["codigo"]
                out.append(f"- [{a['nombre']}]({a['web']}) · {grupo} · {cod}: {a['resumen']} Mapa: {a['web']}llms.txt")
    out += ["", "## Conceptos comunes entre asignaturas", "",
            f"Detalle con enlaces a cada apartado: {URL}conceptos.html y {URL}mapa.html", ""]
    for nombre, desc, enl, *_ in CONCEPTOS:
        donde = sorted({ASIGNATURAS[x[0]]["nombre"] for x in enl if x[0] in ASIGNATURAS})
        out.append(f"- {nombre}: {desc} ({', '.join(donde)})")
    return "\n".join(out) + "\n"


def sitemap():
    urls = [URL + ("" if h == "index.html" else h) for h, _, _ in secuencia()]
    cuerpo = "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{cuerpo}</urlset>\n'


def pagina(titulo, activo, cuerpo, descripcion, pie=""):
    menu = "\n".join(
        f'    <a href="{h}"{" aria-current=\"page\"" if k == activo else ""}>{e(t)}</a>' for h, t, k in secuencia())
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(titulo)} · Apuntes de FP de Informática</title>
<meta name="description" content="{e(descripcion)}">
<link rel="stylesheet" href="css/style.css">
<link rel="alternate" type="text/plain" href="llms.txt" title="Mapa del portal en texto plano">
<script type="application/ld+json">{json_ld(titulo, activo, descripcion)}</script>
</head>
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
<nav class="menu" aria-label="Principal">
  <a class="marca" href="index.html">FP <b>Informática</b></a>
  <div class="enlaces">
{menu}
  </div>
</nav>
<div id="contenido">
{cuerpo}
</div>
<div class="pie-nav">{anterior_siguiente(activo)}</div>
<footer>
  <p>Lorena López Resusta · Apuntes de Formación Profesional de Informática · Curso 2026/27</p>
</footer>
{pie}</body>
</html>
"""


def tarjeta_asignatura(clave):
    a = ASIGNATURAS[clave]
    datos = " · ".join(x for x in (f"Módulo {a['codigo']}" if a["codigo"][0].isdigit() else a["codigo"], a["curso"], a["horas"]) if x)
    temas = "".join(f"<li>{e(t)}</li>" for t in a["temas"])
    return f"""      <article class="asignatura">
        <p class="datos">{e(datos)}</p>
        <h3><a href="{a['web']}">{e(a['nombre'])}</a></h3>
        <p>{e(a['resumen'])}</p>
        <ul class="etiquetas">{temas}</ul>
        <p class="acciones"><a class="boton" href="{a['web']}">Abrir los apuntes</a></p>
      </article>"""


def inicio():
    tarjetas = []
    for c in CICLOS:
        claves = {k for _, ks in c["grupos"] for k in ks}
        n = len([k for k in claves if ASIGNATURAS[k]["codigo"] != "Curso de apoyo"])
        cursos = len(claves) - n
        tarjetas.append(f"""    <a class="ciclo" href="{c['id']}.html">
      <h2>{e(c['sigla'])}</h2>
      <p class="nombre">{e(c['nombre'])}</p>
      <p class="tipo">{e(c['tipo'])} · {n} asignatura{'s' if n != 1 else ''}{f" + {cursos} curso{'s' if cursos != 1 else ''} de apoyo" if cursos else ''}</p>
    </a>""")
    cuerpo = f"""<header class="portada">
  <h1>Formación Profesional de Informática</h1>
  <p>Apuntes, prácticas y recursos organizados por <b>ciclo</b> y por <b>asignatura</b>.</p>
</header>
<main>
  <section class="rejilla" aria-label="Ciclos">
{chr(10).join(tarjetas)}
  </section>
{CURIOS_SECCION}  <section class="aviso">
    <h2>Conceptos que conectan las asignaturas</h2>
    <p>Las copias de seguridad, la monitorización o el almacenamiento aparecen en varias asignaturas desde ángulos distintos.
    La página <a href="conceptos.html">Relación entre asignaturas</a> enlaza cada concepto con el apartado donde se trabaja en cada una, y el <a href="mapa.html">mapa de conocimientos</a> muestra el recorrido de cada concepto (base, refuerzo y ampliación) e itinerarios entre asignaturas.</p>
  </section>
</main>"""
    return pagina("Inicio", "inicio", cuerpo, "Portal de apuntes de Formación Profesional de Informática por ciclos y asignaturas.", CURIOS_SCRIPT)


def camino_lineal(c):
    """El camino del ciclo, en orden y con lo que viene después (datos de tools/fp_red.json, que genera red.py)."""
    red = json.loads((RAIZ / "tools" / "fp_red.json").read_text(encoding="utf-8"))
    cr = next((x for x in red["ciclos"] if x["id"] == c["id"]), None)
    if not cr:
        return ""
    asig = {a["id"]: a for a in red["asignaturas"]}
    pasos, fuera = [], False
    for p in cr["pasos"]:
        a = asig[p["a"]]
        if not p["propio"] and not fuera:
            fuera = True
            pasos.append(f'<li class="sep">{e(p["grupo"])}</li>')
        pasos.append(f'<li class="{"fuera" if not p["propio"] else ""}"><a href="{a["url"]}" title="{e(a.get("nombre", a["corto"]))}"><small>{e(p["grupo"] if p["propio"] else a["curso"])}</small>{e(a["corto"])}</a></li>')
    antes = ""
    if cr.get("antes"):
        antes = '<p class="vienes">Vienes de ' + ", ".join(f'<a href="{x["url"].rsplit("/", 1)[1]}" title="{e(next((c["nombre"] for c in CICLOS if c["sigla"] == x["sigla"]), x["sigla"]))}">{e(x["sigla"])}</a>' for x in cr["antes"]) + "</p>"
    return f"""  <section class="camino">
    <h2>El camino del ciclo</h2>
    <p>De la primera asignatura a la especialización. En los apuntes de cada una tienes esta misma barra arriba, con la asignatura anterior y la siguiente.</p>
    {antes}<ol>{''.join(pasos)}</ol>
  </section>"""


def camino(c):
    """El camino del ciclo: los módulos de 1.º y de 2.º en dos columnas, con flechas solo de un módulo de 1.º a los de 2.º
    que dependen de él (tools/fp_ciclos.json, campo «requiere»), y después la especialización (tools/fp_red.json)."""
    red = json.loads((RAIZ / "tools" / "fp_red.json").read_text(encoding="utf-8"))
    cr = next((x for x in red["ciclos"] if x["id"] == c["id"]), None)
    cc = next((x for x in json.loads((RAIZ / "tools" / "fp_ciclos.json").read_text(encoding="utf-8"))["ciclos"] if x["id"] == c["id"]), None)
    if not cr:
        return ""
    if not cc:
        return camino_lineal(c)
    asig = {a["id"]: a for a in red["asignaturas"]}

    def caja(m, curso):
        a = asig.get(m["a"])
        req = m.get("requiere", [])
        nec = f'<small class="req">Necesita {e(", ".join(req))}</small>' if req else ""
        dato = f' data-m="{e(m["corto"])}"' + (f' data-req="{e("|".join(req))}"' if req else "")
        cuerpo = f'<b>{e(m["corto"])}</b><span>{e(m["nombre"])}</span>{nec}'
        if a:
            return f'<li{dato}><a href="{a["url"]}">{cuerpo}</a></li>'
        return f'<li{dato} class="sin"><div>{cuerpo}</div></li>'

    cols = "".join(f'<div class="col"><h3>{"1.º" if k["curso"] == 1 else "2.º"} curso</h3><ol>{"".join(caja(m, k["curso"]) for m in k["modulos"])}</ol></div>'
                   for k in cc["cursos"])
    esp = esp_por_curso() if any(not p["propio"] for p in cr["pasos"]) else ""
    antes = ""
    if cr.get("antes"):
        antes = '<p class="vienes">Vienes de ' + ", ".join(f'<a href="{x["url"].rsplit("/", 1)[1]}" title="{e(next((c["nombre"] for c in CICLOS if c["sigla"] == x["sigla"]), x["sigla"]))}">{e(x["sigla"])}</a>' for x in cr["antes"]) + "</p>"
    return f"""  <section class="camino">
    <h2>El camino del ciclo</h2>
    <p>Los módulos de primero y de segundo. Cada flecha une un módulo de primero con uno de segundo que se apoya en él; los que no tienen flecha no dependen de ninguno. Los módulos con apuntes llevan enlace. Pasa el ratón por un módulo para ver solo sus flechas.</p>
    {antes}<div class="ciclo-grafo">{cols}<svg class="flechas" aria-hidden="true"></svg></div>
    {esp}
  </section>
  <script>
(function(){{var g=document.querySelector(".ciclo-grafo");if(!g)return;var sv=g.querySelector("svg"),ns="http://www.w3.org/2000/svg";
function dibuja(){{sv.innerHTML='<defs><marker id="pt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>';
var cs=g.querySelectorAll(".col");if(cs.length<2||getComputedStyle(g).display!=="grid")return;var r0=g.getBoundingClientRect();sv.setAttribute("width",r0.width);sv.setAttribute("height",r0.height);
var uno={{}};cs[0].querySelectorAll("li[data-m]").forEach(function(li){{uno[li.dataset.m]=li}});
cs[1].querySelectorAll("li[data-req]").forEach(function(li){{li.dataset.req.split("|").forEach(function(k){{var o=uno[k];if(!o)return;var a=o.getBoundingClientRect(),b=li.getBoundingClientRect();
var x1=a.right-r0.left,y1=a.top+a.height/2-r0.top,x2=b.left-r0.left-2,y2=b.top+b.height/2-r0.top,m=(x1+x2)/2;var p=document.createElementNS(ns,"path");
p.setAttribute("d","M"+x1+" "+y1+"C"+m+" "+y1+" "+m+" "+y2+" "+x2+" "+y2);p.setAttribute("marker-end","url(#pt)");p.dataset.de=k;p.dataset.a=li.dataset.m;sv.appendChild(p)}})}})}}
function marca(k){{g.classList.toggle("foco",!!k);sv.querySelectorAll("path[data-de]").forEach(function(p){{p.classList.toggle("on",!!k&&(p.dataset.de===k||p.dataset.a===k))}});
g.querySelectorAll("li[data-m]").forEach(function(li){{var on=!k||li.dataset.m===k||[].some.call(sv.querySelectorAll("path.on"),function(p){{return p.dataset.de===li.dataset.m||p.dataset.a===li.dataset.m}});li.classList.toggle("apaga",!on)}})}}
g.querySelectorAll("li[data-m]").forEach(function(li){{li.addEventListener("mouseenter",function(){{marca(li.dataset.m)}});li.addEventListener("mouseleave",function(){{marca(null)}});li.addEventListener("focusin",function(){{marca(li.dataset.m)}});li.addEventListener("focusout",function(){{marca(null)}})}});
dibuja();addEventListener("resize",dibuja);if(document.fonts)document.fonts.ready.then(dibuja)}})();
  </script>"""


def cursos_gva():
    """Los cursos de especialización de la GVA con todos sus módulos (tools/fp_cursos.json, el mismo orden que el menú de las webs)."""
    return json.loads((RAIZ / "tools" / "fp_cursos.json").read_text(encoding="utf-8"))


def url_asig(clave):
    red = json.loads((RAIZ / "tools" / "fp_red.json").read_text(encoding="utf-8"))
    a = next((x for x in red["asignaturas"] if x["id"] == clave), None)
    return a["url"] if a else None


def corto(clave):
    red = json.loads((RAIZ / "tools" / "fp_red.json").read_text(encoding="utf-8"))
    return next((x["corto"] for x in red["asignaturas"] if x["id"] == clave), None)


def esp_por_curso():
    """Bloque «Después del ciclo» de las páginas de ciclo: cada curso de especialización con sus módulos con apuntes."""
    d = cursos_gva()
    filas = []
    for c in d["cursos"]:
        con = [(m, url_asig(m["a"])) for m in c["modulos"] if m["a"]]
        con = [(m, u) for m, u in con if u]
        sin = len(c["modulos"]) - len(con)
        chips = "".join(f'<li><a href="{u}" title="{e(m["nombre"])}"><small>{e(m["cod"])}</small>{e(corto(m["a"]) or m["nombre"])}</a></li>' for m, u in con)
        resto = f'<li class="sin"><a href="especializacion.html#{slug(c["corto"])}">{"+ " + str(sin) if con else str(sin)} módulo{"s" if sin != 1 else ""} sin apuntes todavía</a></li>' if sin else ""
        filas.append(f'<div class="esp-curso"><h4><a href="especializacion.html#{slug(c["corto"])}" title="{e(c["nombre"])}">{e(c["corto"])}</a></h4><ul class="esp">{chips}{resto}</ul></div>')
    apoyo = [(x, url_asig(x["a"])) for x in d.get("apoyo", [])]
    ap = "".join(f'<li><a href="{u}"><small>{e(x["desc"])}</small>{e(x["nombre"])}</a></li>' for x, u in apoyo if u)
    if ap:
        filas.append(f'<div class="esp-curso"><h4><a href="especializacion.html#cursos-de-apoyo">Cursos de apoyo</a></h4><ul class="esp">{ap}</ul></div>')
    return '<h3 class="despues">Después del ciclo · Cursos de especialización</h3><div class="esp-cursos">' + "".join(filas) + "</div>"


def especializacion(c):
    """Página de especialización: un apartado por curso de la GVA con todos sus módulos (los que no tienen apuntes, en gris)."""
    d = cursos_gva()
    cols, secciones = [], []
    for k in d["cursos"]:
        lis, tarjetas = [], []
        for m in k["modulos"]:
            u = url_asig(m["a"]) if m["a"] else None
            cuerpo = f'<b>{e(m["cod"])}</b><span>{e(m["nombre"])}</span>'
            if u:
                lis.append(f'<li><a href="{u}">{cuerpo}</a></li>')
            elif m.get("sai"):
                lis.append(f'<li class="sai"><a href="sai.html#{m["cod"]}" title="Especialidad SAI">{cuerpo}<em>SAI</em></a></li>')
            else:
                lis.append(f'<li class="sin"><div>{cuerpo}</div></li>')
            if u and m["a"] in ASIGNATURAS:
                tarjetas.append(tarjeta_asignatura(m["a"]))
            elif m.get("sai"):
                tarjetas.append(f"""      <article class="asignatura sin sai">
        <p class="datos">Módulo {e(m['cod'])} · {e(m['horas'])}</p>
        <h3>{e(m['nombre'])}</h3>
        <p><a href="sai.html#{m['cod']}">Especialidad SAI</a>: este módulo lo imparte el profesorado de Sistemas y Aplicaciones Informáticas.</p>
      </article>""")
            else:
                tarjetas.append(f"""      <article class="asignatura sin">
        <p class="datos">Módulo {e(m['cod'])} · {e(m['horas'])}</p>
        <h3>{e(m['nombre'])}</h3>
        <p>Sin apuntes todavía.</p>
      </article>""")
        n = sum(1 for m in k["modulos"] if m["a"] and url_asig(m["a"]))
        cols.append(f'<div class="col"><h3><a href="#{slug(k["corto"])}">{e(k["corto"])}</a> <small>{n}/{len(k["modulos"])}</small></h3><ol>{"".join(lis)}</ol></div>')
        secciones.append(f"""  <section id="{slug(k['corto'])}">
    <h2>{e(k['nombre'])}</h2>
    <p class="ce-datos">{len(k['modulos'])} módulos · {n} con apuntes · <a href="{e(k['gva'])}" target="_blank" rel="noopener">{"Real decreto en el BOE (sin currículo GVA todavía)" if k.get("ficha") == "boe" else "Ficha del curso en la GVA"} ↗</a></p>
    <div class="asignaturas">
{chr(10).join(tarjetas)}
    </div>
  </section>""")
    apoyo = next((ks for t, ks in c["grupos"] if t.startswith("Cursos de apoyo")), [])
    if apoyo:
        secciones.append(f"""  <section id="cursos-de-apoyo">
    <h2>Cursos de apoyo: Git y contenedores desde cero</h2>
    <p class="ce-datos">No son módulos oficiales: preparan lo que dan por sabido los cursos de especialización.</p>
    <div class="asignaturas">
{chr(10).join(tarjeta_asignatura(x) for x in apoyo)}
    </div>
  </section>""")
    vista = f"""  <section class="camino">
    <h2>Los cursos de un vistazo</h2>
    <p>Cada columna es un curso de especialización con sus módulos. Los que tienen apuntes llevan enlace; los demás aparecen en gris hasta que se publiquen.</p>
    <div class="ciclo-grafo cursos-grafo">{''.join(cols)}</div>
  </section>"""
    return vista, secciones


def sai():
    """Página «Especialidad SAI»: los módulos de cursos de especialización que no imparte la especialidad de Informática."""
    d = cursos_gva()
    bloques = []
    for k in d["cursos"]:
        ms = [m for m in k["modulos"] if m.get("sai")]
        if not ms:
            continue
        tarj = "\n".join(f"""      <article class="asignatura sin sai" id="{m['cod']}">
        <p class="datos">Módulo {e(m['cod'])} · {e(m['horas'])}</p>
        <h3>{e(m['nombre'])}</h3>
        <p>Especialidad SAI.</p>
      </article>""" for m in ms)
        bloques.append(f"""  <section>
    <h2>{e(k['nombre'])}</h2>
    <p class="ce-datos">{len(ms)} de {len(k['modulos'])} módulos · <a href="especializacion.html#{slug(k['corto'])}">Ver el curso completo</a></p>
    <div class="asignaturas">
{tarj}
    </div>
  </section>""")
    cuerpo = f"""<header class="portada">
  <h1>Especialidad SAI</h1>
  <p>Estos módulos de los cursos de especialización los imparte el profesorado de la especialidad de <strong>Sistemas y Aplicaciones Informáticas (SAI)</strong>, no el de Informática. Por eso estos apuntes no los desarrollan.</p>
</header>
{chr(10).join(bloques)}"""
    return pagina("Especialidad SAI", "especializacion", cuerpo, "Módulos de los cursos de especialización que corresponden a la especialidad de Sistemas y Aplicaciones Informáticas.")


def ciclo(c):
    grupos = []
    vista = None
    if c["id"] == "especializacion":
        vista, grupos = especializacion(c)
    for titulo, claves in ([] if vista else c["grupos"]):
        grupos.append(f"""  <section>
    <h2>{e(titulo)}</h2>
    <div class="asignaturas">
{chr(10).join(tarjeta_asignatura(k) for k in claves)}
    </div>
  </section>""")
    relacionados = [con for con in CONCEPTOS if any(k in {x for _, ks in c["grupos"] for x in ks} for k, _, _ in con[2])]
    lista = "".join(f'<li><a href="mapa.html#{ident(t)}">{e(t)}</a></li>' for t, _, _ in relacionados)
    cuerpo = f"""<header class="portada">
  <p class="migas"><a href="index.html">Inicio</a> › {e(c['sigla'])}</p>
  <h1>{e(c['sigla'])}</h1>
  <p>{e(c['nombre'])} · {e(c['tipo'])}</p>
</header>
<main>
{vista or camino(c)}
{chr(10).join(grupos)}
  <section class="aviso">
    <h2>Conceptos compartidos con otras asignaturas</h2>
    <ul class="columnas">{lista}</ul>
  </section>
</main>"""
    return pagina(c["sigla"], c["id"], cuerpo, f"Asignaturas de {c['nombre']}.")


def ident(t):
    """Ficha del concepto en el mapa (mismo identificador que mapa.html y red.py)."""
    import re
    import unicodedata
    t = "".join(ch for ch in unicodedata.normalize("NFD", t) if not unicodedata.combining(ch)).lower()
    return "c-" + re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def slug(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    return "-".join("".join(ch if ch.isalnum() else " " for ch in t).split())


def conceptos():
    filas = []
    for titulo, desc, enlaces in CONCEPTOS:
        items = []
        for clave, ruta, texto in enlaces:
            a = ASIGNATURAS[clave]
            items.append(f'<li><a href="{a["web"]}{ruta}"><b>{e(a["nombre"])}</b><span>{e(texto)}</span></a></li>')
        filas.append(f"""  <section class="concepto" id="{slug(titulo)}">
    <h2>{e(titulo)}</h2>
    <p>{e(desc)}</p>
    <ol class="recorrido">{''.join(items)}</ol>
  </section>""")
    cuerpo = f"""<header class="portada">
  <p class="migas"><a href="index.html">Inicio</a> › Relación entre asignaturas</p>
  <h1>Relación entre asignaturas</h1>
  <p>Cada concepto, en el orden en que se suele aprender: de los ciclos a los cursos de especialización.</p>
</header>
<main>
{chr(10).join(filas)}
</main>"""
    return pagina("Relación entre asignaturas", "conceptos", cuerpo, "Conceptos que se trabajan en varias asignaturas, con enlaces a cada una.")


def main():
    (RAIZ / "index.html").write_text(inicio(), encoding="utf-8")
    for c in CICLOS:
        (RAIZ / f"{c['id']}.html").write_text(ciclo(c), encoding="utf-8")
    (RAIZ / "conceptos.html").write_text(conceptos(), encoding="utf-8")
    (RAIZ / "sai.html").write_text(sai(), encoding="utf-8")
    (RAIZ / "llms.txt").write_text(llms(), encoding="utf-8")
    (RAIZ / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n", encoding="utf-8")
    print("Generadas:", ", ".join(["index.html"] + [f"{c['id']}.html" for c in CICLOS] + ["conceptos.html"]))


if __name__ == "__main__":
    main()

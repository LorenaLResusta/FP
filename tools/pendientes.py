#!/usr/bin/env python3
"""Módulos de cursos de especialización que aún no tienen web.

  python3 tools/pendientes.py            lista cada módulo, el repo previsto y la URL que tendrá
  python3 tools/pendientes.py 5022 id    marca el módulo 5022 como publicado con el id de la red (el mismo
                                          que se añade a datos.py y red.py); después, `python3 tools/red.py`
                                          y `python3 tools/generar.py`, y copiar fp_cursos.json y fp_red.json a las webs.
"""
import json, sys, os
F = os.path.join(os.path.dirname(__file__), 'fp_cursos.json')
BASE = 'https://lorenalresusta.github.io/'
d = json.load(open(F))
if len(sys.argv) == 3:
    cod, ident = sys.argv[1:]
    for c in d['cursos']:
        for m in c['modulos']:
            if m['cod'] == cod:
                m['a'] = ident
                m.pop('repo', None)
    json.dump(d, open(F, 'w'), ensure_ascii=False, indent=1)
    print('módulo', cod, '→', ident)
else:
    for c in d['cursos']:
        pend = [m for m in c['modulos'] if not m['a']]
        if not pend: continue
        print(f"\n{c['corto']}")
        for m in pend:
            r = m.get('repo', '(sin repo previsto)')
            print(f"  {m['cod']}  {m['nombre'][:55]:55}  {r}  {BASE}{r}/")

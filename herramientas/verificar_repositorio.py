#!/usr/bin/env python3
"""Comprueba la coherencia del repositorio (GOV-08: una fuente canónica, derivados contrastados).

Verifica, sin dependencias externas:
  1. catalogo.csv, MALLA-CURRICULAR.md y curriculo/bloques/Bxx.md coinciden con catalogo.json.
  2. Las cifras del README (bloques, clases, áreas, rutas) y su tabla de bloques salen del catálogo.
  3. Todos los enlaces e imágenes locales de los Markdown apuntan a archivos existentes.
  4. Cada SVG de assets/ es XML válido y accesible (role='img', <title> y <desc>).
Sale con código 1 y lista los problemas si encuentra alguno.
"""
import csv
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SVG_NS = '{http://www.w3.org/2000/svg}'


def miles(n):
    return f'{n:,}'.replace(',', '.')


def main():
    errores = []
    cat = json.loads((ROOT / 'curriculo' / 'catalogo.json').read_text(encoding='utf-8'))
    bloques = cat['bloques']
    total = sum(len(b['clases']) for b in bloques)
    areas = {b['area'] for b in bloques}

    # 1. CSV: una fila por clase, con los mismos campos que el JSON.
    with (ROOT / 'curriculo' / 'catalogo.csv').open(encoding='utf-8-sig', newline='') as f:
        filas = list(csv.DictReader(f))
    esperado = [(b['id'], c['id'], str(c['orden']), c['titulo'], c['estado'], c['archivo'])
                for b in bloques for c in b['clases']]
    obtenido = [(r['bloque_id'], r['clase_id'], r['orden_local'], r['titulo'], r['estado'], r['archivo_objetivo']) for r in filas]
    if esperado != obtenido:
        errores.append('catalogo.csv no coincide con catalogo.json')

    # 1b. Malla e índices por bloque.
    malla = (ROOT / 'curriculo' / 'MALLA-CURRICULAR.md').read_text(encoding='utf-8')
    for b in bloques:
        if f"| {b['id']} | [{b['titulo']}](bloques/{b['id']}.md) | {len(b['clases'])} |" not in malla:
            errores.append(f"MALLA-CURRICULAR.md: fila de {b['id']} desalineada")
        f = ROOT / 'curriculo' / 'bloques' / f"{b['id']}.md"
        texto = f.read_text(encoding='utf-8') if f.is_file() else ''
        for c in b['clases']:
            if f"| {c['orden']} | {c['id']} | {c['titulo']} |" not in texto:
                errores.append(f"bloques/{b['id']}.md: falta o difiere {c['id']}")
    if f'**Total: {len(bloques)} bloques · {miles(total)} clases planificadas.**' not in malla:
        errores.append('MALLA-CURRICULAR.md: total desalineado')

    # 2. README: cifras y tabla de bloques.
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    rutas_md = (ROOT / 'documentacion' / 'RUTAS-FORMATIVAS.md').read_text(encoding='utf-8')
    n_rutas = len([m for m in re.finditer(r'(?m)^\| ([^|]+?) \|', rutas_md) if m.group(1).strip() != 'Ruta'])
    cifras = f'## **{len(bloques)} bloques · {miles(total)} clases previstas · {len(areas)} áreas · {n_rutas} rutas**'
    if cifras not in readme:
        errores.append(f'README: cifras desalineadas; se esperaba «{cifras}»')
    for b in bloques:
        if f"| {b['id']} | [{b['titulo']}](curriculo/bloques/{b['id']}.md) | {len(b['clases'])} |" not in readme:
            errores.append(f"README: fila de {b['id']} desalineada")

    # 3. Enlaces locales en todos los Markdown.
    for md in ROOT.rglob('*.md'):
        if '.git' in md.parts:
            continue
        texto = re.sub(r'(?ms)^```.*?^```', '', md.read_text(encoding='utf-8'))
        for destino in re.findall(r'\]\(([^)\s]+)\)', texto):
            if re.match(r'^(https?:|mailto:|#)', destino):
                continue
            ruta = unquote(destino.split('#', 1)[0])
            if ruta and not (md.parent / ruta).exists():
                errores.append(f'{md.relative_to(ROOT)}: enlace roto → {destino}')

    # 4. SVG válidos y accesibles.
    svgs = sorted((ROOT / 'assets').glob('*.svg'))
    if not svgs:
        errores.append('assets/: no hay figuras SVG')
    for s in svgs:
        try:
            raiz = ET.parse(s).getroot()
        except ET.ParseError as e:
            errores.append(f'{s.name}: XML inválido ({e})')
            continue
        if raiz.get('role') != 'img' or raiz.find(SVG_NS + 'title') is None or raiz.find(SVG_NS + 'desc') is None:
            errores.append(f"{s.name}: falta role='img', <title> o <desc>")

    print(json.dumps(dict(bloques=len(bloques), clases=total, areas=len(areas), rutas=n_rutas,
                          markdown=sum(1 for p in ROOT.rglob('*.md') if '.git' not in p.parts),
                          svg=len(svgs), errores=errores), ensure_ascii=False, indent=2))
    return int(bool(errores))


if __name__ == '__main__':
    sys.exit(main())

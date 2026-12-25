#!/usr/bin/env python3
"""Comprueba la coherencia del repositorio (GOV-08: una fuente canónica, derivados contrastados).

Verifica, sin dependencias externas:
  1. catalogo.csv, MALLA-CURRICULAR.md, curriculo/bloques/Bxx.md y las zonas marcadas del README
     coinciden con lo que genera construir_derivados.py desde catalogo.json.
  2. Los documentos principales no anuncian cifras de clases desactualizadas.
  3. Todos los enlaces e imágenes locales de los Markdown apuntan a archivos existentes.
  4. Cada SVG de assets/ es XML válido y accesible (role='img', <title> y <desc>).
Sale con código 1 y lista los problemas si encuentra alguno.
"""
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

    # 1-2. Derivados del catálogo: CSV, malla, índices de bloque y zonas marcadas del README.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from construir_derivados import derivados  # noqa: E402
    for f, contenido in derivados().items():
        with f.open(encoding='utf-8', newline='') as h:
            if h.read() != contenido:
                errores.append(f'{f.relative_to(ROOT)}: desalineado con catalogo.json (ejecuta construir_derivados.py)')
    rutas_md = (ROOT / 'documentacion' / 'RUTAS-FORMATIVAS.md').read_text(encoding='utf-8')
    n_rutas = len([m for m in re.finditer(r'(?m)^\| ([^|]+?) \|', rutas_md) if m.group(1).strip() != 'Ruta'])
    # 2b. Ningún documento debe seguir anunciando cifras de la malla que ya no corresponden.
    vigentes = {miles(total), str(len(bloques))}
    for doc in ['README.md', 'CITATION.cff', 'documentacion/EMPIEZA-AQUI.md', 'documentacion/PREGUNTAS-FRECUENTES.md']:
        texto = (ROOT / doc).read_text(encoding='utf-8')
        for m in re.finditer(r'([\d.]+) clases (previstas|planificadas)', texto):
            if m.group(1) not in vigentes:
                errores.append(f'{doc}: cifra desactualizada «{m.group(0)}»')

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

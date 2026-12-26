#!/usr/bin/env python3
"""Construye todos los derivados del catálogo (fuente de verdad, GOV-08).

Genera desde curriculo/catalogo.json:
  - curriculo/catalogo.csv
  - curriculo/MALLA-CURRICULAR.md (agrupada por área)
  - curriculo/bloques/Bxx.md (índice navegable con anterior/siguiente)
  - curriculo/ampliaciones/README.md (registro de ampliaciones con su justificación)
  - las zonas marcadas del README.md (<!-- cifras:... --> y <!-- bloques:... -->)
  - los glosarios de documentacion/ (desde data/glosario/, ver glosarios.py)

Uso:
    python herramientas/construir_derivados.py              # escribe
    python herramientas/construir_derivados.py --verificar  # falla si algún derivado difiere
"""
import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CUR = ROOT / 'curriculo'

# Orden pedagógico de las áreas (un bloque nuevo se presenta dentro de su área, no al final).
AREAS = [
    'Acceso universal, infancia y autocultivo',
    'Fundamentos científicos y territoriales',
    'Suelo, agua, clima y agroecología',
    'Sistemas productivos y gestión agronómica',
    'Ingeniería, AgTech y biotecnología',
    'Alimentos, abastecimiento y comercialización',
    'Economía, asociatividad, leyes y comercio',
    'Resiliencia, sociedad, investigación y ejercicio profesional',
]
ESTADO = {'planificada': 'Planificada', 'borrador': 'Borrador', 'revision': 'En revisión', 'verificada': 'Verificada'}


def miles(n):
    return f'{n:,}'.replace(',', '.')


def cargar():
    cat = json.loads((CUR / 'catalogo.json').read_text(encoding='utf-8'))
    bloques = cat['bloques']
    por_area = {a: [b for b in bloques if b['area'] == a] for a in AREAS}
    desconocidas = {b['area'] for b in bloques} - set(AREAS)
    if desconocidas:
        raise SystemExit(f'Áreas sin orden definido en construir_derivados.py: {desconocidas}')
    rutas_md = (ROOT / 'documentacion' / 'RUTAS-FORMATIVAS.md').read_text(encoding='utf-8')
    rutas = [m.group(1).strip() for m in re.finditer(r'(?m)^\| ([^|]+?) \|', rutas_md) if m.group(1).strip() != 'Ruta']
    return cat, bloques, por_area, rutas


def origen(x):
    return 'Base' if x.get('origen', 'base') == 'base' else f"Ampliación {x['origen']}"


def csv_texto(bloques):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\r\n')
    w.writerow(['bloque_id', 'bloque_titulo', 'area', 'clase_id', 'orden_local', 'titulo', 'estado',
                'archivo_objetivo', 'minimo_palabras', 'origen'])
    for b in bloques:
        for c in b['clases']:
            w.writerow([b['id'], b['titulo'], b['area'], c['id'], c['orden'], c['titulo'], c['estado'],
                        c['archivo'], c['minimo_palabras'], c.get('origen', 'base')])
    return '\ufeff' + buf.getvalue()


def malla(cat, bloques, por_area):
    total = sum(len(b['clases']) for b in bloques)
    nuevas = sum(1 for b in bloques for c in b['clases'] if c.get('origen', 'base') != 'base')
    m = [f'# Malla curricular completa — {miles(len(bloques))} bloques y {miles(total)} clases', '',
         '> Diseño curricular: títulos y orden pedagógico, no lecciones redactadas. Bloques y clases se numeran de forma consecutiva en orden de estudio (`B19-C004` = bloque 19, clase 4); las renumeraciones quedan en [migraciones](migraciones/).', '',
         f"> Versión {cat['version']} en revisión. Ampliaciones aplicadas: {', '.join(cat.get('ampliaciones', [])) or 'ninguna'} "
         f"(+{miles(nuevas)} clases sobre las 1.500 de la fotografía inicial). Detalle en [ampliaciones](ampliaciones/README.md).", '']
    for a in AREAS:
        bs = por_area[a]
        m += [f'## {a}', '', f"{len(bs)} bloques · {miles(sum(len(b['clases']) for b in bs))} clases", '',
              '| Bloque | Tema | Clases | Nuevas |', '|---|---|---:|---:|']
        for b in bs:
            n = sum(1 for c in b['clases'] if c.get('origen', 'base') != 'base')
            m.append(f"| {b['id']} | [{b['titulo']}](bloques/{b['id']}.md) | {len(b['clases'])} | {n} |")
        m.append('')
    m += [f'**Total: {len(bloques)} bloques · {miles(total)} clases planificadas.**', '']
    return '\n'.join(m)


def bloque_md(b, ant, sig):
    nav = ' · '.join(x for x in [f'[← {ant["id"]}]({ant["id"]}.md)' if ant else '', '[Malla](../MALLA-CURRICULAR.md)',
                                 f'[{sig["id"]} →]({sig["id"]}.md)' if sig else ''] if x)
    m = [f"# {b['id']} — {b['titulo']}", '', f"Área: {b['area']}.", '',
         f"Clases: {len(b['clases'])}. Introducción: 5.000 palabras educativas mínimas, por redactar.", '', nav, '',
         '| N.º | ID | Clase | Estado | Origen |', '|---:|---|---|---|---|']
    m += [f"| {c['orden']} | {c['id']} | {c['titulo']} | {ESTADO.get(c['estado'], c['estado'])} | {origen(c)} |" for c in b['clases']]
    return '\n'.join(m) + '\n'


# Nombres cortos de área para la tabla del README (los mismos de las figuras).
from generar_visuales import AREA_CORTA  # noqa: E402


def readme(texto, bloques, por_area, rutas):
    total = sum(len(b['clases']) for b in bloques)
    cifras = (f"<!-- cifras:inicio -->\n## **{len(bloques)} bloques · {miles(total)} clases previstas · "
              f"{len([a for a in AREAS if por_area[a]])} áreas · {len(rutas)} rutas**\n<!-- cifras:fin -->")
    # Una sola tabla visible (sin <details>): todos los bloques, agrupados por área.
    out = ['<!-- bloques:inicio -->', '| Área | Bloque | Tema | Clases |', '|---|---|---|:-:|']
    for a in AREAS:
        bs = por_area[a]
        n = sum(len(b['clases']) for b in bs)
        for k, b in enumerate(bs):
            celda = f"**{AREA_CORTA[a]}** ({miles(n)})" if k == 0 else ''
            out.append(f"| {celda} | {b['id']} | [{b['titulo']}](curriculo/bloques/{b['id']}.md) | {len(b['clases'])} |")
    out.append(f"| **Total** | **{len(bloques)}** | | **{miles(total)}** |")
    out.append('<!-- bloques:fin -->')
    texto = re.sub(r'(?s)<!-- cifras:inicio -->.*?<!-- cifras:fin -->', lambda _: cifras, texto)
    texto = re.sub(r'(?s)<!-- bloques:inicio -->.*?<!-- bloques:fin -->', lambda _: '\n'.join(out), texto)
    # Insignia de clases y bloques: se calcula, no se escribe a mano.
    texto = re.sub(r'badge/clases-[^-)]+-15803d', f"badge/clases-{miles(total)}%20·%20{len(bloques)}%20bloques-15803d", texto)
    import glosarios  # noqa: E402
    texto = re.sub(r'(?s)<!-- glosarios:inicio -->.*?<!-- glosarios:fin -->', lambda _: glosarios.zona_readme(), texto)
    return texto


def ampliaciones_md(bloques):
    """Registro legible de cada ampliación: qué se añadió, dónde y por qué."""
    por_id = {b['id']: b for b in bloques}
    titulo = {c['id']: c['titulo'] for b in bloques for c in b['clases']}
    m = ['# Ampliaciones curriculares', '', '[🏠 Inicio](../../README.md) · [🗺️ Malla](../MALLA-CURRICULAR.md)', '',
         'La malla inicial (64 bloques, 1.500 clases, `temario-base.txt`) es una referencia de partida. Cada ampliación se '
         'registra en un archivo `Axx-*.json` con la justificación curricular de cada bloque, se aplica con '
         '`herramientas/aplicar_ampliacion.py`, que inserta cada clase o bloque en su lugar y renumera de forma consecutiva lo que sigue. '
         'Los IDs citados en cada ampliación están expresados en la numeración vigente; la equivalencia con números anteriores está en '
         '[migraciones](../migraciones/).', '']
    for f in sorted((CUR / 'ampliaciones').glob('A*.json')):
        a = json.loads(f.read_text(encoding='utf-8'))
        nuevas = [c for b in bloques for c in b['clases'] if c.get('origen') == a['id']]
        bn = a.get('bloques_nuevos', [])
        m += [f"## {a['id']} · {a['fecha']}", '', f"**Estado:** {a['estado']}.", '', a['motivo'], '',
              f"Resultado: **+{miles(len(nuevas))} clases**, de ellas {miles(sum(len(x['clases']) for x in bn))} en "
              f"{len(bn)} bloques nuevos. Archivo fuente: [{f.name}]({f.name}).", '']
        if bn:
            m += ['### Bloques nuevos', '', '| Bloque | Área | Clases | Justificación |', '|---|---|:-:|---|']
            m += [f"| [{x['id']} {x['titulo']}](../bloques/{x['id']}.md) | {x['area']} | {len(x['clases'])} | {x['justificacion']} |" for x in bn]
            m.append('')
        m += ['### Bloques existentes', '', '| Bloque | Nuevas | Reordenadas | Justificación |', '|---|:-:|---|---|']
        for bid, cambio in a.get('bloques', {}).items():
            mov = '<br>'.join(f"{cid} «{titulo[cid]}» tras {ancla}" for cid, ancla in cambio.get('mover', [])) or '—'
            m.append(f"| [{bid}](../bloques/{bid}.md) {por_id[bid]['titulo']} | {len(cambio.get('agregar', []))} | {mov} | {cambio['justificacion']} |")
        m.append('')
    return '\n'.join(m)


def derivados():
    cat, bloques, por_area, rutas = cargar()
    archivos = {CUR / 'catalogo.csv': csv_texto(bloques), CUR / 'MALLA-CURRICULAR.md': malla(cat, bloques, por_area)}
    for i, b in enumerate(bloques):
        archivos[CUR / 'bloques' / f"{b['id']}.md"] = bloque_md(b, bloques[i - 1] if i else None,
                                                                bloques[i + 1] if i + 1 < len(bloques) else None)
    archivos[CUR / 'ampliaciones' / 'README.md'] = ampliaciones_md(bloques)
    rd = ROOT / 'README.md'
    archivos[rd] = readme(rd.read_text(encoding='utf-8'), bloques, por_area, rutas)
    import glosarios  # noqa: E402  (mismo directorio)
    archivos.update(glosarios.paginas())
    return archivos


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--verificar', action='store_true')
    a = p.parse_args()
    distintos = []
    for f, contenido in derivados().items():
        actual = None
        if f.is_file():
            with f.open(encoding='utf-8', newline='') as h:  # sin traducir \r\n del CSV
                actual = h.read()
        if actual != contenido:
            if a.verificar:
                distintos.append(str(f.relative_to(ROOT)))
            else:
                f.parent.mkdir(parents=True, exist_ok=True)
                with f.open('w', encoding='utf-8', newline='') as h:
                    h.write(contenido)
    if distintos:
        print('Derivados desactualizados (ejecuta herramientas/construir_derivados.py):\n  ' + '\n  '.join(distintos))
        return 1
    print('Derivados ' + ('al día.' if a.verificar else 'construidos.'))
    return 0


if __name__ == '__main__':
    sys.exit(main())

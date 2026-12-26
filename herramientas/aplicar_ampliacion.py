#!/usr/bin/env python3
"""Aplica una ampliación curricular registrada (curriculo/ampliaciones/Axx-*.json) al catálogo.

Reglas que hace cumplir (AGENTS.md, reglas 2, 5 y 6):
  - Cada clase nueva se inserta tras su ancla; cada bloque nuevo, tras el bloque indicado en
    "despues_de" (o al final de su área si no se indica).
  - Luego se renumera todo de forma consecutiva (B01.., Bxx-C001..) y la equivalencia
    anterior → nueva se guarda en curriculo/migraciones/Mnn-<ampliación>.csv.
  - Ninguna clase se elimina ni cambia de título; los títulos repetidos se rechazan.
  - Una ampliación se aplica una sola vez (queda anotada en catalogo['ampliaciones']).
  - Los IDs del archivo de ampliación se escriben en la numeración vigente al aplicarlo.

Uso:
    python herramientas/aplicar_ampliacion.py curriculo/ampliaciones/A01-auditoria-2026-12-25.json
    python herramientas/construir_derivados.py   # regenera CSV, malla, bloques y tablas del README
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from renumeracion import renumerar, escribir_migracion, siguiente_migracion  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CATALOGO = ROOT / 'curriculo' / 'catalogo.json'


def nueva_clase(bid, numero, titulo, origen):
    """Construye una clase con los mismos campos que las de la edición inicial."""
    import re, unicodedata
    slug = re.sub(r'[^a-z0-9]+', '-', ''.join(
        c for c in unicodedata.normalize('NFKD', titulo.lower()) if not unicodedata.combining(c))).strip('-')
    cid = f'{bid}-C{numero:03}'
    return dict(id=cid, orden=0, titulo=titulo, slug=slug, archivo=f'contenido/{bid}/{cid}.md',
                estado='planificada', minimo_palabras=5000, origen=origen)


def aplicar(cat, amp):
    aid = amp['id']
    if aid in cat.setdefault('ampliaciones', []):
        raise SystemExit(f'La ampliación {aid} ya está aplicada al catálogo.')
    for b in cat['bloques']:
        b.setdefault('origen', 'base')
        for c in b['clases']:
            c.setdefault('origen', 'base')
    por_id = {b['id']: b for b in cat['bloques']}
    titulos = {c['titulo'].casefold() for b in cat['bloques'] for c in b['clases']}
    provisionales = set()  # IDs de clases nuevas: no existían antes, no van a la migración

    for bid, cambio in amp.get('bloques', {}).items():
        b = por_id[bid]
        lista = list(b['clases'])
        idx = {c['id']: c for c in lista}
        # 1. Movimientos: la clase se coloca justo después del ancla.
        for cid, ancla in cambio.get('mover', []):
            c = idx[cid]
            lista.remove(c)
            lista.insert(lista.index(idx[ancla]) + 1, c)
        # 2. Inserciones: varias con la misma ancla conservan el orden del archivo.
        siguiente = max(int(c['id'].split('-C')[1]) for c in lista) + 1
        ultimo_por_ancla = {}
        for ancla, titulo in cambio.get('agregar', []):
            if titulo.casefold() in titulos:
                raise SystemExit(f'Título repetido: {titulo}')
            titulos.add(titulo.casefold())
            c = nueva_clase(bid, siguiente, titulo, aid)
            provisionales.add(c['id'])
            siguiente += 1
            ref = ultimo_por_ancla.get(ancla)
            if ref is not None:
                pos = lista.index(ref) + 1
            elif ancla == 'inicio':
                pos = 0
            else:
                pos = lista.index(idx[ancla]) + 1
            lista.insert(pos, c)
            idx[c['id']] = c
            ultimo_por_ancla[ancla] = c
        for orden, c in enumerate(lista, 1):
            c['orden'] = orden
        b['clases'] = lista

    for nb in amp.get('bloques_nuevos', []):
        bid = f"NUEVO-{aid}-{len(cat['bloques']) + 1}"  # provisional: se renumera al final
        clases = []
        for n, titulo in enumerate(nb['clases'], 1):
            if titulo.casefold() in titulos:
                raise SystemExit(f'Título repetido: {titulo}')
            titulos.add(titulo.casefold())
            c = nueva_clase(bid, n, titulo, aid)
            c['orden'] = n
            clases.append(c)
        b = dict(id=bid, orden=0, titulo=nb['titulo'], area=nb['area'],
                 introduccion='', estado_introduccion='planificada',
                 minimo_palabras_introduccion=5000, origen=aid, clases=clases)
        # Posición: tras "despues_de" o tras el último bloque de su área.
        if nb.get('despues_de'):
            pos = cat['bloques'].index(por_id[nb['despues_de']]) + 1
        else:
            misma = [i for i, x in enumerate(cat['bloques']) if x['area'] == nb['area']]
            pos = (misma[-1] + 1) if misma else len(cat['bloques'])
        cat['bloques'].insert(pos, b)
        por_id[bid] = b
    cat['ampliaciones'].append(aid)
    cambios = [x for x in renumerar(cat) if x[1] not in provisionales]
    return cat, cambios


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    amp = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    cat = json.loads(CATALOGO.read_text(encoding='utf-8'))
    antes = (len(cat['bloques']), sum(len(b['clases']) for b in cat['bloques']))
    cat, cambios = aplicar(cat, amp)
    viejos = [x for x in cambios if not x[1].startswith('NUEVO-')]
    f = escribir_migracion(f"{siguiente_migracion()}-{amp['id']}", viejos,
                           f"Renumeración consecutiva tras aplicar {amp['id']}.")
    if f:
        cat.setdefault('migraciones', []).append(f.stem.split('-')[0])
        print(f'Renumeración registrada en {f.relative_to(ROOT)}: actualiza rutas y documentos con esa tabla.')
        import glosarios  # noqa: E402
        glosarios.migrar_bloques({a: n for t, a, n, _ in viejos if t == 'bloque'})
    despues = (len(cat['bloques']), sum(len(b['clases']) for b in cat['bloques']))
    CATALOGO.write_text(json.dumps(cat, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f"Ampliación {amp['id']} aplicada: {antes[0]} → {despues[0]} bloques, {antes[1]} → {despues[1]} clases.")


if __name__ == '__main__':
    main()

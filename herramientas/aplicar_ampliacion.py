#!/usr/bin/env python3
"""Aplica una ampliación curricular registrada (curriculo/ampliaciones/Axx-*.json) al catálogo.

Reglas que hace cumplir (AGENTS.md, reglas 2, 5 y 6):
  - Ningún ID existente cambia ni se elimina.
  - Cada clase nueva recibe el siguiente ID libre de su bloque (Bxx-Cnnn).
  - Solo se recalcula el orden local; los bloques nuevos toman el siguiente número libre.
  - Una ampliación se aplica una sola vez (queda anotada en catalogo['ampliaciones']).

Uso:
    python herramientas/aplicar_ampliacion.py curriculo/ampliaciones/A01-auditoria-2026-12-25.json
    python herramientas/construir_derivados.py   # regenera CSV, malla, bloques y tablas del README
"""
import json
import sys
from pathlib import Path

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
        bid = nb['id']
        esperado = f"B{len(cat['bloques']) + 1:02}"
        if bid in por_id or bid != esperado:
            raise SystemExit(f'Bloque nuevo {bid} inválido; el siguiente libre es {esperado}.')
        clases = []
        for n, titulo in enumerate(nb['clases'], 1):
            if titulo.casefold() in titulos:
                raise SystemExit(f'Título repetido: {titulo}')
            titulos.add(titulo.casefold())
            c = nueva_clase(bid, n, titulo, aid)
            c['orden'] = n
            clases.append(c)
        b = dict(id=bid, orden=len(cat['bloques']) + 1, titulo=nb['titulo'], area=nb['area'],
                 introduccion=f'contenido/{bid}/INTRODUCCION.md', estado_introduccion='planificada',
                 minimo_palabras_introduccion=5000, origen=aid, clases=clases)
        cat['bloques'].append(b)
        por_id[bid] = b
    cat['ampliaciones'].append(aid)
    return cat


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    amp = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    cat = json.loads(CATALOGO.read_text(encoding='utf-8'))
    antes = (len(cat['bloques']), sum(len(b['clases']) for b in cat['bloques']))
    cat = aplicar(cat, amp)
    despues = (len(cat['bloques']), sum(len(b['clases']) for b in cat['bloques']))
    CATALOGO.write_text(json.dumps(cat, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f"Ampliación {amp['id']} aplicada: {antes[0]} → {despues[0]} bloques, {antes[1]} → {despues[1]} clases.")


if __name__ == '__main__':
    main()

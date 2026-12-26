#!/usr/bin/env python3
"""Numeración consecutiva del catálogo y registro de migraciones de IDs.

Regla del titular (25-12-2026): los bloques se numeran B01, B02, … en el orden en que se
estudian, y las clases de cada bloque Bxx-C001, Bxx-C002, … en su orden. Si se inserta un
bloque o una clase en medio, se renumera lo que viene después y se registra la
equivalencia en curriculo/migraciones/Mnn-*.csv (id_anterior → id_nuevo). El validador
recorre esas migraciones para comprobar que cada clase de temario-base.txt sigue existiendo.
"""
import csv
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRACIONES = ROOT / 'curriculo' / 'migraciones'


def renumerar(cat, orden_bloques=None):
    """Renumera bloques y clases de forma consecutiva; devuelve [(tipo, anterior, nuevo, título)].

    orden_bloques: lista opcional de IDs actuales en el orden deseado; por defecto, el
    orden actual de la lista de bloques. Las clases se ordenan por su campo `orden`.
    """
    if orden_bloques is not None:
        por_id = {b['id']: b for b in cat['bloques']}
        if sorted(orden_bloques) != sorted(por_id):
            raise SystemExit('El orden de bloques debe contener exactamente los bloques del catálogo.')
        cat['bloques'] = [por_id[i] for i in orden_bloques]
    cambios = []
    for nb, b in enumerate(cat['bloques'], 1):
        bid = f'B{nb:02}'
        cambios.append(('bloque', b['id'], bid, b['titulo']))
        b['id'], b['orden'] = bid, nb
        b['introduccion'] = f'contenido/{bid}/INTRODUCCION.md'
        b['clases'].sort(key=lambda c: c['orden'])
        for nc, c in enumerate(b['clases'], 1):
            cid = f'{bid}-C{nc:03}'
            cambios.append(('clase', c['id'], cid, c['titulo']))
            c['id'], c['orden'], c['archivo'] = cid, nc, f'contenido/{bid}/{cid}.md'
    return [x for x in cambios if x[1] != x[2]]


def escribir_migracion(nombre, cambios, motivo):
    """Guarda la tabla de equivalencias; devuelve la ruta o None si no hubo cambios."""
    if not cambios:
        return None
    MIGRACIONES.mkdir(parents=True, exist_ok=True)
    buf = io.StringIO()
    buf.write(f'# {motivo}\n')
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(['tipo', 'id_anterior', 'id_nuevo', 'titulo'])
    w.writerows(cambios)
    f = MIGRACIONES / f'{nombre}.csv'
    f.write_text(buf.getvalue(), encoding='utf-8')
    return f


def siguiente_migracion():
    n = len(list(MIGRACIONES.glob('M*.csv'))) if MIGRACIONES.is_dir() else 0
    return f'M{n + 1:02}'


def cadena_equivalencias():
    """Diccionario id_original → id_vigente aplicando todas las migraciones en orden."""
    pasos = []
    for f in sorted(MIGRACIONES.glob('M*.csv')) if MIGRACIONES.is_dir() else []:
        filas = [l for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
        pasos.append({r['id_anterior']: r['id_nuevo'] for r in csv.DictReader(filas)})

    def vigente(i):
        for m in pasos:
            i = m.get(i, i)
        return i
    return vigente

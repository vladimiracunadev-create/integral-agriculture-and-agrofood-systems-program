#!/usr/bin/env python3
"""Glosarios del programa: valida los datos y genera todas las páginas de consulta.

Datos (fuente de verdad, se editan a mano):
  data/glosario/<area>.json        términos: {"termino","simple","tecnica","confundir"?,"ingles"?,"bloques":["Bxx"]}
  data/glosario/vocabulario.json   palabras del campo: {"expresion","tipo","significado","uso"}
  data/glosario/siglas.json        siglas: {"sigla","significado","ambito","bloques"}
  data/glosario-extra/confusiones.json  pares: {"a","b","diferencia","bloques"}
  data/glosario-extra/ingles.json       {"ingles","espanol","nota","falso_amigo","bloques"}

Páginas generadas (no se editan a mano): documentacion/GLOSARIO.md (portada),
GLOSARIO_SIMPLE.md, GLOSARIO_TECNICO.md, VOCABULARIO_DEL_CAMPO.md y documentacion/glosarios/
(letras, áreas, pares, se confunden, inglés y siglas). La figura assets/glosarios.svg la dibuja
generar_visuales.py con las mismas cifras.

Uso:
    python herramientas/glosarios.py --validar   # solo valida los datos
La generación forma parte de construir_derivados.py (y su --verificar).
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATOS = ROOT / 'data' / 'glosario'
EXTRA = ROOT / 'data' / 'glosario-extra'
DOC = ROOT / 'documentacion'
SUB = DOC / 'glosarios'

# Área del catálogo → archivo de datos, emoji y nombre corto (mismo orden pedagógico que la malla).
AREAS = [
    ('Acceso universal, infancia y autocultivo', 'infancia-y-autocultivo', '🌱', 'Infancia y autocultivo'),
    ('Fundamentos científicos y territoriales', 'fundamentos-cientificos', '🔬', 'Fundamentos científicos'),
    ('Suelo, agua, clima y agroecología', 'suelo-agua-y-clima', '💧', 'Suelo, agua y clima'),
    ('Sistemas productivos y gestión agronómica', 'sistemas-productivos', '🌾', 'Sistemas productivos'),
    ('Ingeniería, AgTech y biotecnología', 'ingenieria-y-agtech', '🤖', 'Ingeniería y AgTech'),
    ('Alimentos, abastecimiento y comercialización', 'alimentos-y-mercados', '🥕', 'Alimentos y mercados'),
    ('Economía, asociatividad, leyes y comercio', 'economia-y-derecho', '⚖️', 'Economía y derecho'),
    ('Resiliencia, sociedad, investigación y ejercicio profesional', 'resiliencia-y-profesion', '🛡️', 'Resiliencia y profesión'),
]
TIPOS = ['palabra del campo chileno', 'labor o faena', 'herramienta o implemento', 'medida tradicional',
         'construcción rural', 'producto o preparación', 'oficio o persona']

# Reglas de seguridad (AGENTS, regla 7): el glosario define, no prescribe.
DOSIS = re.compile(r'\b\d+(?:[.,]\d+)?\s*(?:kg|g|mg|l|ml|cc|t|unidades?)\s*/\s*(?:ha|hect[aá]rea|l|litro|m2|m²|planta|animal)\b', re.I)
LEY_NUM = re.compile(r'\b(ley|decreto|d\.?f\.?l\.?|d\.?s\.?)\s*(n[°º.o]*\s*)?\d', re.I)
AVISO = ('> ⚠️ **Material de estudio, no es fuente.** Las definiciones orientan la lectura y no indican dosis, '
         'tratamientos ni procedimientos peligrosos. Para decidir, consulta la etiqueta autorizada, la norma vigente '
         'y a un profesional competente. Aún no las ha revisado una persona experta de cada área.')


def miles(n):
    return f'{n:,}'.replace(',', '.')


def clave(s):
    s = unicodedata.normalize('NFD', s.lower().strip('¿¡«»"\' '))
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn' or ch == '\u0303')
    return re.sub(r'[^a-z0-9ñ ]', '', unicodedata.normalize('NFC', s))


def orden_letra(l):
    """Orden alfabético español: la Ñ va después de la N."""
    return 'N~' if l == 'Ñ' else l


def letra(s):
    k = clave(s)
    return k[:1].upper() if k[:1].isalpha() else '#'


def _leer(p):
    return json.loads(p.read_text(encoding='utf-8')) if p.is_file() else []


def catalogo():
    cat = json.loads((ROOT / 'curriculo' / 'catalogo.json').read_text(encoding='utf-8'))
    return {b['id']: b for b in cat['bloques']}


def cargar():
    terminos = []
    for area, slug, _, _ in AREAS:
        terminos += [dict(d, _area=area) for d in _leer(DATOS / f'{slug}.json')]
    return dict(terminos=terminos, vocabulario=_leer(DATOS / 'vocabulario.json'), siglas=_leer(DATOS / 'siglas.json'),
                pares=_leer(EXTRA / 'confusiones.json'), ingles=_leer(EXTRA / 'ingles.json'))


# ── Validación ──────────────────────────────────────────────────────────────────

def validar(err=None):
    err = [] if err is None else err
    bloques = catalogo()
    esperados = {f'{slug}.json' for _, slug, _, _ in AREAS} | {'vocabulario.json', 'siglas.json'}
    for p in DATOS.glob('*.json') if DATOS.is_dir() else []:
        if p.name not in esperados:
            err.append(f'glosario: archivo no reconocido {p.name}')
    reglas = [
        (DATOS, [f'{s}.json' for _, s, _, _ in AREAS], 'termino', ['termino', 'simple', 'tecnica', 'bloques']),
        (DATOS, ['vocabulario.json'], 'expresion', ['expresion', 'tipo', 'significado', 'uso']),
        (DATOS, ['siglas.json'], 'sigla', ['sigla', 'significado', 'ambito', 'bloques']),
        (EXTRA, ['confusiones.json'], 'a', ['a', 'b', 'diferencia', 'bloques']),
        (EXTRA, ['ingles.json'], 'ingles', ['ingles', 'espanol', 'nota', 'bloques']),
    ]
    for carpeta, nombres, campo, req in reglas:
        vistos = {}
        for n in nombres:
            p = carpeta / n
            if not p.is_file():
                continue
            try:
                datos = json.loads(p.read_text(encoding='utf-8'))
            except json.JSONDecodeError as e:
                err.append(f'glosario {n}: JSON inválido ({e})')
                continue
            for d in datos:
                nombre = d.get(campo, '?')
                for k in req:
                    if not d.get(k):
                        err.append(f'glosario {n}: «{nombre}» sin {k}')
                texto = ' '.join(str(v) for v in d.values())
                if DOSIS.search(texto):
                    err.append(f'glosario {n}: «{nombre}» incluye una dosis o tasa de aplicación')
                if LEY_NUM.search(texto):
                    err.append(f'glosario {n}: «{nombre}» cita un número de ley o decreto (verificar en la fuente, no en el glosario)')
                malos = [b for b in d.get('bloques', []) if b not in bloques]
                if malos:
                    err.append(f'glosario {n}: «{nombre}» bloques inexistentes {malos}')
                if campo == 'termino':
                    if len(d.get('tecnica', '').split()) < 10:
                        err.append(f'glosario {n}: «{nombre}» definición técnica demasiado corta')
                    if len(d.get('simple', '').split()) > 45:
                        err.append(f'glosario {n}: «{nombre}» definición simple demasiado larga')
                if campo == 'expresion' and d.get('tipo') not in TIPOS:
                    err.append(f'glosario {n}: «{nombre}» tipo inválido «{d.get("tipo")}»')
                k = clave(nombre) + ('|' + clave(d.get('b', '')) if campo == 'a' else '')
                if k in vistos:
                    err.append(f'glosario: «{nombre}» repetido en {vistos[k]} y {n}')
                vistos[k] = n
    return err


# ── Migración de números de bloque (la llama aplicar_ampliacion.py al renumerar) ──

def migrar_bloques(mapa):
    """Traduce las referencias Bxx de todos los datos del glosario con {anterior: nuevo}."""
    for p in list(DATOS.glob('*.json')) + list(EXTRA.glob('*.json')):
        datos = json.loads(p.read_text(encoding='utf-8'))
        cambio = False
        for d in datos:
            if 'bloques' in d:
                nuevos = [mapa.get(b, b) for b in d['bloques']]
                if nuevos != d['bloques']:
                    d['bloques'], cambio = nuevos, True
        if cambio:
            p.write_text(json.dumps(datos, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


# ── Páginas ─────────────────────────────────────────────────────────────────────

def _cabecera(titulo, nivel, d, bloques):
    up = '../' * nivel
    clases = miles(sum(len(b['clases']) for b in bloques.values()))
    return '\n'.join([
        '<div align="center">', '', f'# {titulo}', '',
        f'**Programa Integral de Agricultura · {len(bloques)} bloques · {clases} clases previstas · Chile**', '',
        f'[🏠 Inicio]({up}README.md) · [📖 Glosarios]({up}documentacion/GLOSARIO.md) · '
        f'[🗺️ Malla]({up}curriculo/MALLA-CURRICULAR.md) · [🧭 Rutas]({up}documentacion/RUTAS-FORMATIVAS.md) · '
        f'[❓ FAQ]({up}documentacion/PREGUNTAS-FRECUENTES.md)', '', '</div>', '', '---', ''])


def _pie(nivel):
    up = '../' * nivel
    return '\n'.join(['', '---', '', '<div align="center">', '',
                      f'**[Inicio]({up}README.md)** · **[Glosarios]({up}documentacion/GLOSARIO.md)** · '
                      f'**[Malla]({up}curriculo/MALLA-CURRICULAR.md)** · **[Seguridad y límites]({up}documentacion/SEGURIDAD-Y-LIMITES.md)** · '
                      f'**[Contribuir]({up}CONTRIBUTING.md)**', '',
                      '<sub>Material de estudio: no sustituye carrera, habilitación profesional ni asesoría técnica o jurídica.</sub>',
                      '', '</div>', ''])


def _blq(bs, nivel, bloques):
    up = '../' * nivel
    return ', '.join(f'[{b}]({up}curriculo/bloques/{b}.md)' for b in sorted(set(bs)) if b in bloques)


def _c(s):
    return str(s).replace('|', '\\|').replace('\n', ' ')


def _letras(nombres, prefijo=''):
    ls = sorted({letra(n) for n in nombres}, key=orden_letra)
    return ' · '.join(f'[{l}]({prefijo}letra-{l.lower()}.md)' if prefijo is not None else f'[{l}](#{l.lower()})' for l in ls)


def _agrupar(items, campo):
    out, actual = [], None
    for d in sorted(items, key=lambda x: clave(x[campo])):
        l = letra(d[campo])
        if l != actual:
            out.append(l)
            actual = l
        out.append(d)
    return out


def _entrada_tecnica(d, nivel, bloques, con_area=False):
    out = [f"### {d['termino']}", '', d['tecnica'], '', f"- **En simple:** {d['simple']}"]
    if d.get('confundir'):
        out.append(f"- **No confundir con:** {d['confundir']}")
    if d.get('ingles'):
        out.append(f"- **En inglés:** *{d['ingles']}*")
    if con_area:
        out.append(f"- **Área:** {d['_area']}")
    out += [f"- **Se estudia en:** {_blq(d['bloques'], nivel, bloques)}", '']
    return out


def paginas():
    g, bloques = cargar(), catalogo()
    T, V, S, P, I = g['terminos'], g['vocabulario'], g['siglas'], g['pares'], g['ingles']
    conf = [d for d in T if d.get('confundir')]
    f = {}

    # Simple
    out = [_cabecera('📘 Glosario simple', 1, g, bloques),
           f'**{miles(len(T))} términos** explicados sin tecnicismos, para quien empieza: una familia con su huerto, '
           'un estudiante o alguien que llega al campo desde otro oficio. Para la definición técnica, ver el '
           '[glosario técnico](GLOSARIO_TECNICO.md).', '', AVISO, '', _letras([d['termino'] for d in T], None)]
    for x in _agrupar(T, 'termino'):
        out += ['', f'## {x}', ''] if isinstance(x, str) else \
            [f"- **{x['termino']}:** {x['simple']} · *Bloques:* {_blq(x['bloques'], 1, bloques)}"]
    f[DOC / 'GLOSARIO_SIMPLE.md'] = '\n'.join(out) + '\n' + _pie(1)

    # Técnico
    out = [_cabecera('📕 Glosario técnico', 1, g, bloques),
           f'**{miles(len(T))} términos** con definición técnica, confusiones frecuentes, equivalente en inglés y los '
           'bloques donde se estudian. Contexto: Chile, salvo que se indique otro.', '', AVISO, '',
           _letras([d['termino'] for d in T], None)]
    for x in _agrupar(T, 'termino'):
        out += ['', f'## {x}', ''] if isinstance(x, str) else _entrada_tecnica(x, 1, bloques)
    f[DOC / 'GLOSARIO_TECNICO.md'] = '\n'.join(out) + '\n' + _pie(1)

    # Vocabulario del campo
    out = [_cabecera('🧑‍🌾 Vocabulario del campo', 1, g, bloques),
           f'**{miles(len(V))} palabras y expresiones** que se oyen en predios, ferias y faenas de Chile: chilenismos '
           'rurales, labores, herramientas, medidas tradicionales y oficios. Sirven para entender a quien trabaja la '
           'tierra; los ejemplos son ilustrativos.', '', AVISO, '', '| Tipo | Cuántas |', '|---|:-:|']
    out += [f'| {t} | {sum(1 for d in V if d["tipo"] == t)} |' for t in TIPOS if any(d['tipo'] == t for d in V)]
    for t in TIPOS:
        sub = sorted([d for d in V if d['tipo'] == t], key=lambda d: clave(d['expresion']))
        if sub:
            out += ['', f'## {t[0].upper() + t[1:]}', '', '| Expresión | Qué significa | Cómo se usa |', '|---|---|---|']
            out += [f"| **{_c(d['expresion'])}** | {_c(d['significado'])} | {_c(d['uso'])} |" for d in sub]
    f[DOC / 'VOCABULARIO_DEL_CAMPO.md'] = '\n'.join(out) + '\n' + _pie(1)

    nav = '[📖 Todos los glosarios](../GLOSARIO.md) · [🏠 README principal](../../README.md)'

    # Letras
    letras = sorted({letra(d['termino']) for d in T}, key=orden_letra)
    for i, l in enumerate(letras):
        sub = sorted([d for d in T if letra(d['termino']) == l], key=lambda d: clave(d['termino']))
        ant = f'[← {letras[i - 1]}](letra-{letras[i - 1].lower()}.md) · ' if i else ''
        sig = f' · [{letras[i + 1]} →](letra-{letras[i + 1].lower()}.md)' if i + 1 < len(letras) else ''
        out = [_cabecera(f'🔎 Diccionario · letra {l}', 2, g, bloques), ant + nav + sig, '',
               ' · '.join(f'[{x}](letra-{x.lower()}.md)' for x in letras), '', AVISO, '',
               f'**{len(sub)} términos**, con la versión simple y la técnica.', '']
        for d in sub:
            out += _entrada_tecnica(d, 2, bloques, con_area=True)
        f[SUB / f'letra-{l.lower()}.md'] = '\n'.join(out) + '\n' + _pie(2)

    # Áreas
    for area, slug, emoji, corto in AREAS:
        sub = sorted([d for d in T if d['_area'] == area], key=lambda d: clave(d['termino']))
        bl = [b for b in bloques.values() if b['area'] == area]
        out = [_cabecera(f'{emoji} Glosario · {corto}', 2, g, bloques), nav, '', AVISO, '',
               f'**{len(sub)} términos** del área *{area}*, que abarca {lista(bl)}.', '']
        for d in sub:
            out += _entrada_tecnica(d, 2, bloques)
        f[SUB / f'area-{slug}.md'] = '\n'.join(out) + '\n' + _pie(2)

    # Pares frente a frente
    out = [_cabecera('🔀 Conceptos frente a frente', 2, g, bloques), nav, '', AVISO, '',
           f'**{len(P)} pares** de conceptos que se confunden en el huerto, el predio o el examen, y su diferencia.', '',
           '| Concepto | Frente a | La diferencia | Bloques |', '|---|---|---|---|']
    out += [f"| **{_c(d['a'])}** | **{_c(d['b'])}** | {_c(d['diferencia'])} | {_blq(d['bloques'], 2, bloques)} |"
            for d in sorted(P, key=lambda d: clave(d['a']))]
    f[SUB / 'pares.md'] = '\n'.join(out) + '\n' + _pie(2)

    # Se suelen confundir
    out = [_cabecera('⚠️ Se suelen confundir', 2, g, bloques), nav, '', AVISO, '',
           f'**{len(conf)} términos** con la advertencia de con qué no confundirlos.', '',
           '| Término | No confundir con | Bloques |', '|---|---|---|']
    out += [f"| **{_c(d['termino'])}** | {_c(d['confundir'])} | {_blq(d['bloques'], 2, bloques)} |"
            for d in sorted(conf, key=lambda d: clave(d['termino']))]
    f[SUB / 'se-confunden.md'] = '\n'.join(out) + '\n' + _pie(2)

    # Inglés – español
    falsos = sum(1 for d in I if d.get('falso_amigo'))
    out = [_cabecera('🌐 Inglés – español', 2, g, bloques), nav, '', AVISO, '',
           f'**{len(I)} equivalencias** para leer manuales, fichas técnicas y artículos científicos en inglés; '
           f'**{falsos}** están marcadas como falsos amigos (⚠️).', '',
           '| Inglés | Español | Nota | Bloques |', '|---|---|---|---|']
    out += [f"| {'⚠️ ' if d.get('falso_amigo') else ''}**{_c(d['ingles'])}** | {_c(d['espanol'])} | {_c(d['nota'])} | {_blq(d['bloques'], 2, bloques)} |"
            for d in sorted(I, key=lambda d: clave(d['ingles']))]
    f[SUB / 'ingles.md'] = '\n'.join(out) + '\n' + _pie(2)

    # Siglas
    out = [_cabecera('🔤 Siglas y abreviaturas', 2, g, bloques), nav, '', AVISO, '',
           f'**{len(S)} siglas** de instituciones, normas técnicas, unidades e indicadores que aparecen en el programa.', '',
           '| Sigla | Significado | Ámbito | Bloques |', '|---|---|---|---|']
    out += [f"| **{_c(d['sigla'])}** | {_c(d['significado'])} | {_c(d['ambito'])} | {_blq(d['bloques'], 2, bloques)} |"
            for d in sorted(S, key=lambda d: clave(d['sigla']))]
    f[SUB / 'siglas.md'] = '\n'.join(out) + '\n' + _pie(2)

    # Portada
    out = [_cabecera('📖 Glosarios', 1, g, bloques), '![Los glosarios del programa](../assets/glosarios.svg)', '',
           'La agricultura usa varios lenguajes a la vez: el de la ciencia, el del oficio en el campo, el de las normas y el '
           'inglés de los manuales y la investigación. **Elige según lo que buscas:**', '',
           '| Glosario | Para quién | Qué contiene | Entradas |', '|---|---|---|:-:|',
           f'| 📘 [Glosario simple](GLOSARIO_SIMPLE.md) | Quien empieza, familias y escolares | Definiciones en lenguaje cotidiano | {miles(len(T))} |',
           f'| 📕 [Glosario técnico](GLOSARIO_TECNICO.md) | Técnicos, estudiantes y profesionales | Definición técnica, confusiones, inglés y bloques | {miles(len(T))} |',
           f'| 🧑‍🌾 [Vocabulario del campo](VOCABULARIO_DEL_CAMPO.md) | Quien llega al campo o trabaja con productores | Chilenismos rurales, labores, herramientas y medidas | {miles(len(V))} |',
           f'| 🔀 [Conceptos frente a frente](glosarios/pares.md) | Quien repasa o prepara una evaluación | Pares que se confunden y su diferencia | {miles(len(P))} |',
           f'| ⚠️ [Se suelen confundir](glosarios/se-confunden.md) | Quien duda de un término | Con qué no confundir cada uno | {miles(len(conf))} |',
           f'| 🌐 [Inglés – español](glosarios/ingles.md) | Quien lee manuales o artículos en inglés | Equivalencias y falsos amigos | {miles(len(I))} |',
           f'| 🔤 [Siglas y abreviaturas](glosarios/siglas.md) | Consulta rápida | Instituciones, normas, unidades e índices | {miles(len(S))} |',
           '', '## 🔎 Diccionario por letra', '', _letras([d['termino'] for d in T], 'glosarios/'), '',
           '## 🧱 Por área', '', 'El mismo término cambia de matiz según el área: «fertilidad» no significa lo mismo en suelos que en ganadería.', '',
           '| Área | Bloques | Términos |', '|---|---|:-:|']
    for area, slug, emoji, corto in AREAS:
        bl = [b for b in bloques.values() if b['area'] == area]
        out.append(f"| {emoji} [{corto}](glosarios/area-{slug}.md) | {lista(bl)} | {sum(1 for d in T if d['_area'] == area)} |")
    out += ['', AVISO, '', '## Cómo estudiar con los glosarios', '',
            '1. Tapa la definición técnica y reconstruye el concepto desde la versión simple.',
            '2. Busca un ejemplo en tu huerto, predio o región, y un caso que quede fuera de la definición.',
            '3. Repasa los [conceptos frente a frente](glosarios/pares.md) antes de una evaluación.',
            '4. Vuelve a los términos de tu ruta a los 7 y a los 30 días.', '',
            '## Cómo se mantienen', '',
            'Se **generan** con `python herramientas/construir_derivados.py` desde [`data/glosario/`](../data/glosario/) y '
            '[`data/glosario-extra/`](../data/glosario-extra/); no se editan a mano. El validador rechaza términos repetidos, '
            'campos vacíos, bloques inexistentes, dosis o tasas de aplicación y números de ley o decreto. Cuando una ampliación '
            'renumera bloques, `aplicar_ampliacion.py` actualiza también las referencias del glosario. Ver [cómo contribuir](../CONTRIBUTING.md).']
    f[DOC / 'GLOSARIO.md'] = '\n'.join(out) + '\n' + _pie(1)
    return f


def lista(bl):
    nums = sorted(int(b['id'][1:]) for b in bl)
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(f'B{nums[i]:02}' if i == j else f'B{nums[i]:02}–B{nums[j]:02}')
        i = j + 1
    return ', '.join(out)


def cifras():
    """Cifras para la figura SVG y el README."""
    g = cargar()
    return dict(terminos=len(g['terminos']), vocabulario=len(g['vocabulario']), siglas=len(g['siglas']),
                pares=len(g['pares']), ingles=len(g['ingles']),
                confundir=sum(1 for d in g['terminos'] if d.get('confundir')),
                por_area=[(corto, emoji, sum(1 for d in g['terminos'] if d['_area'] == area)) for area, _, emoji, corto in AREAS])


def zona_readme():
    """Tabla del README entre <!-- glosarios:inicio --> y <!-- glosarios:fin -->."""
    c = cifras()
    filas = [('📘 [Glosario simple](documentacion/GLOSARIO_SIMPLE.md)', 'Definiciones en lenguaje cotidiano', c['terminos']),
             ('📕 [Glosario técnico](documentacion/GLOSARIO_TECNICO.md)', 'Definición técnica, confusiones, inglés y bloques', c['terminos']),
             ('🧑‍🌾 [Vocabulario del campo](documentacion/VOCABULARIO_DEL_CAMPO.md)', 'Chilenismos rurales, labores, herramientas y medidas', c['vocabulario']),
             ('🔀 [Conceptos frente a frente](documentacion/glosarios/pares.md)', 'Pares que se confunden y su diferencia', c['pares']),
             ('🌐 [Inglés – español](documentacion/glosarios/ingles.md)', 'Equivalencias y falsos amigos', c['ingles']),
             ('🔤 [Siglas](documentacion/glosarios/siglas.md)', 'Instituciones, normas, unidades e índices', c['siglas'])]
    out = ['<!-- glosarios:inicio -->',
           f"**{miles(c['terminos'])} términos** con versión simple y técnica, más vocabulario del campo, siglas, pares y equivalencias en inglés. "
           'Todo se consulta también [por letra y por área](documentacion/GLOSARIO.md).', '',
           '| Glosario | Qué contiene | Entradas |', '|---|---|:-:|']
    out += [f'| {a} | {b} | {miles(n)} |' for a, b, n in filas]
    out.append('<!-- glosarios:fin -->')
    return '\n'.join(out)


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--validar', action='store_true')
    p.parse_args()
    err = validar()
    c = cifras()
    print(json.dumps(dict(cifras={k: v for k, v in c.items() if k != 'por_area'}, errores=err), ensure_ascii=False, indent=2))
    return int(bool(err))


if __name__ == '__main__':
    sys.exit(main())

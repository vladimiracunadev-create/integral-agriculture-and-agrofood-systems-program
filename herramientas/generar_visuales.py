#!/usr/bin/env python3
"""Genera los diagramas SVG del repositorio a partir del catálogo (fuente de verdad).

Uso:
    python herramientas/generar_visuales.py              # escribe assets/*.svg
    python herramientas/generar_visuales.py --verificar  # falla si algún SVG está desactualizado

Solo usa la biblioteca estándar. Las cifras salen de curriculo/catalogo.json,
documentacion/RUTAS-FORMATIVAS.md y del estado real de los archivos de contenido:
ningún número se escribe a mano, para que README, insignias y figuras no diverjan.
"""
import argparse
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validar_curriculo import count_body  # noqa: E402  (mismo conteo de palabras que el validador)

ASSETS = ROOT / 'assets'
FONT = "Segoe UI, Helvetica, Arial, sans-serif"

# Paleta por área: tonos de tierra, cultivo, agua y tecnología con contraste AA sobre blanco.
AREA_COLOR = {
    'Acceso universal, infancia y autocultivo': '#4d7c0f',
    'Fundamentos científicos y territoriales': '#0f766e',
    'Suelo, agua, clima y agroecología': '#92400e',
    'Sistemas productivos y gestión agronómica': '#15803d',
    'Ingeniería, AgTech y biotecnología': '#1d4ed8',
    'Alimentos, abastecimiento y comercialización': '#c2410c',
    'Economía, asociatividad, leyes y comercio': '#6d28d9',
    'Resiliencia, sociedad, investigación y ejercicio profesional': '#be123c',
}
AREA_CORTA = {
    'Acceso universal, infancia y autocultivo': 'Infancia y autocultivo',
    'Fundamentos científicos y territoriales': 'Fundamentos científicos',
    'Suelo, agua, clima y agroecología': 'Suelo, agua y clima',
    'Sistemas productivos y gestión agronómica': 'Sistemas productivos',
    'Ingeniería, AgTech y biotecnología': 'Ingeniería y AgTech',
    'Alimentos, abastecimiento y comercialización': 'Alimentos y mercados',
    'Economía, asociatividad, leyes y comercio': 'Economía y derecho',
    'Resiliencia, sociedad, investigación y ejercicio profesional': 'Resiliencia y profesión',
}
# Familias de rutas: cada nombre debe existir en RUTAS-FORMATIVAS.md (se comprueba).
FAMILIAS = [
    ('Infancia y educación', '#4d7c0f', ['Niños 5–7 años', 'Niños 8–11 años', 'Adolescentes 12–17 años', 'Educadores y familias']),
    ('Autocultivo, hogar y comunidad', '#15803d', ['Autocultivo desde cero', 'Huerto en departamento', 'Huerto comunitario', 'Jardinería y paisajismo', 'Cocina y alimentación del huerto', 'Alimentación y salud']),
    ('Producción y oficio', '#92400e', ['Micro productor independiente', 'Agricultor familiar campesino', 'Técnico agrícola', 'Ingeniería agronómica (autoestudio complementario)']),
    ('Especialidades agronómicas', '#0f766e', ['Especialista suelo y nutrición', 'Especialista agua y riego', 'Especialista hortícola', 'Especialista frutícola', 'Fitosanidad', 'Ganadería y sistemas mixtos', 'Bosque nativo y silvicultura']),
    ('Tecnología e industria', '#1d4ed8', ['Mecanización y mantenimiento', 'AgTech, datos e IA', 'Agroindustria e inocuidad', 'Logística alimentaria']),
    ('Mercado, gestión y sociedad', '#6d28d9', ['Ventas y ferias libres', 'Empresario y cooperativa', 'Gestión pública y crisis', 'Investigador y extensionista', 'Saberes patrimoniales y campesinos', 'Cumplimiento legal agroalimentario']),
]
# Recorrido del alimento: etapa → bloques del catálogo (los bloques nuevos se ubican en su etapa).
CADENA = [
    ('Aprender', 'y acceder', [1, 2, 3, 67, 68]), ('Comprender', 'la ciencia', list(range(4, 12))),
    ('Cuidar suelo,', 'agua y clima', list(range(12, 21))), ('Producir', 'y manejar', list(range(21, 35)) + [65, 69]),
    ('Tecnificar', 'e innovar', list(range(35, 46))), ('Transformar', 'y nutrir', [46, 47, 48, 70]),
    ('Distribuir', 'y vender', [49, 50]), ('Gestionar', 'y regular', list(range(51, 57)) + [71]),
    ('Proteger', 'y proyectar', list(range(57, 65)) + [66]),
]


def miles(n):
    """Formato chileno de miles: 1500 -> 1.500."""
    return f'{n:,}'.replace(',', '.')


def svg(w, h, titulo, desc, cuerpo):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' font-family='{FONT}' role='img' "
            f"aria-labelledby='t d'><title id='t'>{escape(titulo)}</title><desc id='d'>{escape(desc)}</desc>{cuerpo}</svg>\n")


def txt(x, y, s, size=16, fill='#fff', weight=400, anchor='start'):
    return (f"<text x='{x}' y='{y}' font-size='{size}' font-weight='{weight}' fill='{fill}' "
            f"text-anchor='{anchor}'>{escape(str(s))}</text>")


def datos():
    cat = json.loads((ROOT / 'curriculo' / 'catalogo.json').read_text(encoding='utf-8'))
    bloques = cat['bloques']
    areas = {}
    for b in bloques:
        a = areas.setdefault(b['area'], dict(bloques=[], clases=0))
        a['bloques'].append(b)
        a['clases'] += len(b['clases'])
    rutas_md = (ROOT / 'documentacion' / 'RUTAS-FORMATIVAS.md').read_text(encoding='utf-8')
    rutas = [m.group(1).strip() for m in re.finditer(r'(?m)^\| ([^|]+?) \|', rutas_md) if m.group(1).strip() != 'Ruta']
    # Estado real: unidad verificada solo si existe, alcanza el mínimo y está marcada como tal.
    unidades = verificadas = borradores = 0
    for b in bloques:
        pares = [(b['introduccion'], b['minimo_palabras_introduccion'], b['estado_introduccion'])]
        pares += [(c['archivo'], c['minimo_palabras'], c['estado']) for c in b['clases']]
        for ruta, minimo, estado in pares:
            unidades += 1
            f = ROOT / ruta
            if not f.is_file():
                continue
            w = count_body(f.read_text(encoding='utf-8')) or 0
            if estado == 'verificada' and w >= minimo:
                verificadas += 1
            else:
                borradores += 1
    return dict(version=cat['version'], bloques=bloques, areas=areas, rutas=rutas,
                clases=sum(len(b['clases']) for b in bloques), unidades=unidades,
                verificadas=verificadas, borradores=borradores)


def portada(d):
    filas = -(-len(d['bloques']) // 18)
    w, h = 960, 290 + filas * 42 + 70
    c = [f"<rect width='{w}' height='{h}' rx='16' fill='#14281d'/>",
         f"<path d='M0 {h - 70} C 240 {h - 100} 420 {h - 40} 960 {h - 90} L960 {h} L0 {h} Z' fill='#1f3d2b'/>",
         txt(480, 58, 'Programa Integral de Agricultura', 34, weight=700, anchor='middle'),
         txt(480, 94, 'Ingeniería agronómica y sistemas agroalimentarios', 21, '#bef264', anchor='middle'),
         txt(480, 124, 'Desde la infancia y el autocultivo hasta la especialización profesional · Chile e internacional', 15, '#d1d5db', anchor='middle')]
    cifras = [(len(d['bloques']), 'bloques'), (d['clases'], 'clases previstas'), (len(d['areas']), 'áreas'), (len(d['rutas']), 'rutas formativas')]
    for i, (n, lab) in enumerate(cifras):
        x = 40 + i * 222
        c.append(f"<rect x='{x}' y='146' width='206' height='88' rx='12' fill='#fff' fill-opacity='.07' stroke='#bef264' stroke-opacity='.45'/>")
        c.append(txt(x + 103, 192, miles(n), 38, weight=700, anchor='middle'))
        c.append(txt(x + 103, 220, lab, 16, '#d1d5db', anchor='middle'))
    # Mosaico de todos los bloques: 18 por fila, color por área; el <title> de cada tesela da nombre y tamaño.
    for i, b in enumerate(d['bloques']):
        x, y = 40 + (i % 18) * 49, 254 + (i // 18) * 42
        col = AREA_COLOR[b['area']]
        c.append(f"<g><title>{escape(b['id'])} · {escape(b['titulo'])} · {len(b['clases'])} clases</title>"
                 f"<rect x='{x}' y='{y}' width='45' height='36' rx='7' fill='{col}'/>"
                 + txt(x + 22.5, y + 23, b['id'], 13, weight=700, anchor='middle') + '</g>')
    c.append(txt(480, h - 44, 'Cada tesela es un bloque, coloreado por su área temática', 13, '#bef264', anchor='middle'))
    c.append(txt(480, h - 20, f"Versión {d['version']} en revisión · diseño curricular · clases por redactar y verificar", 13, '#d1d5db', anchor='middle'))
    desc = (f"Portada: {len(d['bloques'])} bloques, {miles(d['clases'])} clases previstas, {len(d['areas'])} áreas y "
            f"{len(d['rutas'])} rutas formativas. Mosaico de los bloques coloreado por área.")
    return svg(w, h, 'Programa Integral de Agricultura y Sistemas Agroalimentarios', desc, ''.join(c))


def mapa_areas(d):
    w = 960
    filas = list(d['areas'].items())
    h = 110 + len(filas) * 56 + 30
    maxc = max(a['clases'] for _, a in filas)
    c = [f"<rect width='{w}' height='{h}' rx='16' fill='#f7f7f2'/>",
         txt(40, 50, f"{len(filas)} áreas, {len(d['bloques'])} bloques de tamaño variable", 26, '#14281d', 700),
         txt(40, 78, 'Longitud de la barra = clases previstas del área. Cada segmento es un bloque.', 15, '#44403c')]
    x0, ancho = 300, 530
    for i, (area, a) in enumerate(filas):
        y = 104 + i * 56
        col = AREA_COLOR[area]
        c.append(txt(40, y + 18, AREA_CORTA[area], 17, '#1c1917', 700))
        c.append(txt(40, y + 38, f"{len(a['bloques'])} bloques", 14, '#57534e'))
        x = x0
        for b in a['bloques']:
            bw = ancho * len(b['clases']) / maxc
            c.append(f"<g><title>{escape(b['id'])} · {escape(b['titulo'])} · {len(b['clases'])} clases</title>"
                     f"<rect x='{x:.1f}' y='{y + 6}' width='{bw - 2:.1f}' height='30' rx='4' fill='{col}'/></g>")
            x += bw
        c.append(txt(x + 10, y + 27, f"{miles(a['clases'])} clases", 15, '#1c1917', 700))
    c.append(txt(40, h - 18, f"Total: {len(d['bloques'])} bloques · {miles(d['clases'])} clases · ningún bloque igualado artificialmente", 14, '#44403c'))
    desc = 'Barras por área: ' + '; '.join(f"{AREA_CORTA[k]}, {len(v['bloques'])} bloques y {v['clases']} clases" for k, v in filas) + '.'
    return svg(w, h, 'Mapa de áreas del programa', desc, ''.join(c))


def cadena(d):
    w, h = 960, 330
    por_id = {b['orden']: b for b in d['bloques']}
    c = [f"<rect width='{w}' height='{h}' rx='16' fill='#14281d'/>",
         txt(40, 48, 'El recorrido completo del alimento', 26, weight=700),
         txt(40, 76, 'El programa no se reduce a la agronomía: cubre desde aprender hasta proteger el sistema alimentario.', 15, '#d1d5db')]
    paso = (w - 80) / len(CADENA)
    for i, (l1, l2, nums) in enumerate(CADENA):
        x = 40 + i * paso
        col = AREA_COLOR[por_id[nums[0]]['area']]
        clases = sum(len(por_id[n]['clases']) for n in nums)
        pw = paso - 6
        punta = '' if i == len(CADENA) - 1 else f" L{x + pw + 12:.1f} 170"
        c.append(f"<path d='M{x:.1f} 110 L{x + pw:.1f} 110{punta} L{x + pw:.1f} 230 L{x:.1f} 230 Z' fill='{col}'/>")
        cx = x + pw / 2
        c.append(txt(round(cx, 1), 150, l1, 14, weight=700, anchor='middle'))
        c.append(txt(round(cx, 1), 170, l2, 14, weight=700, anchor='middle'))
        c.append(txt(round(cx, 1), 198, f'{len(nums)} bloques', 12, '#f5f5f4', anchor='middle'))
        c.append(txt(round(cx, 1), 216, f'{clases} clases', 12, '#f5f5f4', anchor='middle'))
    c.append(txt(40, 272, 'Semilla → suelo y agua → cultivo y ganado → maquinaria y datos → poscosecha → feria, mercado y mesa', 15, '#bef264'))
    c.append(txt(40, 300, 'Transversal: leyes chilenas, seguridad, inclusión, emergencias y fuentes oficiales verificadas.', 14, '#d1d5db'))
    desc = 'Cadena de nueve etapas: ' + '; '.join(f"{l1} {l2}: {', '.join(f'B{n:02}' for n in nums)}" for l1, l2, nums in CADENA) + '.'
    return svg(w, h, 'Recorrido del alimento cubierto por el programa', desc, ''.join(c))


def rutas(d):
    faltan = [r for _, _, rs in FAMILIAS for r in rs if r not in d['rutas']]
    sobran = [r for r in d['rutas'] if r not in {x for _, _, rs in FAMILIAS for x in rs}]
    if faltan or sobran:
        raise SystemExit(f'Rutas desalineadas con RUTAS-FORMATIVAS.md: faltan {faltan}, sin familia {sobran}')
    w = 960
    col_w, fila_h = 440, 30
    alturas = [70 + len(rs) * fila_h for _, _, rs in FAMILIAS]
    filas_y, y = [], 110
    for i in range(0, len(FAMILIAS), 2):
        filas_y.append(y)
        y += max(alturas[i:i + 2]) + 20
    h = y + 30
    c = [f"<rect width='{w}' height='{h}' rx='16' fill='#f7f7f2'/>",
         txt(40, 50, f"{len(d['rutas'])} rutas formativas: estudia solo lo que necesitas", 26, '#14281d', 700),
         txt(40, 78, f"Cada ruta selecciona bloques por edad, interés u oficio; ninguna exige las {miles(d['clases'])} clases.", 15, '#44403c')]
    for i, (nombre, colr, rs) in enumerate(FAMILIAS):
        x = 40 + (i % 2) * (col_w + 40)
        y = filas_y[i // 2]
        c.append(f"<rect x='{x}' y='{y}' width='{col_w}' height='{alturas[i]}' rx='12' fill='#fff' stroke='{colr}' stroke-width='2'/>")
        c.append(f"<rect x='{x}' y='{y}' width='{col_w}' height='44' rx='12' fill='{colr}'/>"
                 f"<rect x='{x}' y='{y + 30}' width='{col_w}' height='14' fill='{colr}'/>")
        c.append(txt(x + 18, y + 29, f'{nombre} · {len(rs)}', 17, weight=700))
        for j, r in enumerate(rs):
            yy = y + 72 + j * fila_h
            c.append(f"<circle cx='{x + 24}' cy='{yy - 5}' r='5' fill='{colr}'/>")
            c.append(txt(x + 38, yy, r, 15, '#1c1917'))
    c.append(txt(40, h - 18, 'Rutas de autoestudio: no equivalen a títulos, licencias ni habilitaciones profesionales.', 14, '#44403c'))
    desc = 'Familias de rutas: ' + '; '.join(f"{n}: {', '.join(rs)}" for n, _, rs in FAMILIAS) + '.'
    return svg(w, h, 'Rutas formativas por familia', desc, ''.join(c))


def ciclo(d):
    w, h = 960, 300
    estados = [('Planificada', ['título e ID estable', 'en el catálogo'], '#78716c'),
               ('Borrador', ['redacción de', '≥ 5.000 palabras netas'], '#a16207'),
               ('En revisión', ['técnica, pedagógica,', 'fuentes y seguridad'], '#1d4ed8'),
               ('Verificada', ['revisión humana', 'con evidencia'], '#15803d')]
    c = [f"<rect width='{w}' height='{h}' rx='16' fill='#f7f7f2'/>",
         txt(40, 50, 'Ciclo de vida de cada unidad', 26, '#14281d', 700),
         txt(40, 78, 'Una unidad avanza solo con evidencia; la extensión no basta para darla por verificada.', 15, '#44403c'),
         "<defs><marker id='f' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='8' markerHeight='8' orient='auto'>"
         "<path d='M0 0 L10 5 L0 10 Z' fill='#44403c'/></marker></defs>"]
    for i, (e, lineas, col) in enumerate(estados):
        x = 40 + i * 230
        c.append(f"<rect x='{x}' y='110' width='190' height='96' rx='14' fill='{col}'/>")
        c.append(txt(x + 95, 148, e, 20, weight=700, anchor='middle'))
        for k, l in enumerate(lineas):
            c.append(txt(x + 95, 174 + k * 18, l, 13, '#f5f5f4', anchor='middle'))
        if i < 3:
            c.append(f"<line x1='{x + 194}' y1='158' x2='{x + 226}' y2='158' stroke='#44403c' stroke-width='3' marker-end='url(#f)'/>")
    c.append(txt(40, 244, 'Validador estructural: python herramientas/validar_curriculo.py', 15, '#1c1917', 700))
    c.append(txt(40, 270, f"Publicación total: --publicacion falla a propósito hasta que las {miles(d['unidades'])} unidades estén verificadas.", 14, '#44403c'))
    return svg(w, h, 'Ciclo de vida de una unidad', 'Estados: ' + '; '.join(f"{e}: {' '.join(ls)}" for e, ls, _ in estados) + '.', ''.join(c))


def estado(d):
    w, h = 960, 220
    u, v, b = d['unidades'], d['verificadas'], d['borradores']
    p = u - v - b
    c = [f"<rect width='{w}' height='{h}' rx='16' fill='#14281d'/>",
         txt(40, 50, 'Estado honesto del desarrollo', 26, weight=700),
         txt(40, 78, f"{miles(u)} unidades = {miles(d['clases'])} clases + {len(d['bloques'])} introducciones de bloque", 15, '#d1d5db')]
    x, ancho = 40, 880
    for n, col, lab in [(v, '#22c55e', 'verificadas'), (b, '#eab308', 'en borrador o revisión'), (p, '#57534e', 'planificadas')]:
        if n:
            bw = ancho * n / u
            c.append(f"<rect x='{x:.1f}' y='100' width='{bw:.1f}' height='36' fill='{col}'/>")
            x += bw
    leyenda = [(v, '#22c55e', 'verificadas'), (b, '#eab308', 'en borrador o revisión'), (p, '#a8a29e', 'planificadas')]
    for i, (n, col, lab) in enumerate(leyenda):
        lx = 40 + i * 300
        c.append(f"<rect x='{lx}' y='158' width='16' height='16' rx='3' fill='{col}'/>")
        c.append(txt(lx + 24, 172, f'{miles(n)} {lab}', 16, weight=700))
    c.append(txt(40, 202, 'Se calcula desde los archivos reales; avanza solo cuando una unidad supera revisión.', 13, '#d1d5db'))
    desc = f'{v} unidades verificadas, {b} en borrador o revisión y {p} planificadas, de {u} en total.'
    return svg(w, h, 'Estado del desarrollo', desc, ''.join(c))


def arquitectura(d):
    w, h = 960, 330
    # (x, y, ancho, título, subtítulo, color)
    cajas = [(40, 120, 190, 'temario-base + Axx', 'origen y ampliaciones', '#78716c'),
             (262, 120, 190, 'catalogo.json', 'fuente de verdad', '#15803d'),
             (500, 70, 240, 'MALLA y bloques/Bxx.md', 'índices navegables', '#0f766e'),
             (500, 170, 240, 'catalogo.csv · assets/*.svg', 'derivados', '#1d4ed8'),
             (772, 120, 168, 'Validación CI', 'estructura y coherencia', '#c2410c')]
    c = [f"<rect width='{w}' height='{h}' rx='16' fill='#f7f7f2'/>",
         txt(40, 50, 'Cómo se mantiene coherente el repositorio', 26, '#14281d', 700),
         "<defs><marker id='a' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='8' markerHeight='8' orient='auto'>"
         "<path d='M0 0 L10 5 L0 10 Z' fill='#44403c'/></marker></defs>"]
    for x, y, cw, t, s, col in cajas:
        c.append(f"<rect x='{x}' y='{y}' width='{cw}' height='70' rx='12' fill='{col}'/>")
        c.append(txt(x + cw // 2, y + 30, t, 14, weight=700, anchor='middle'))
        c.append(txt(x + cw // 2, y + 52, s, 13, '#f5f5f4', anchor='middle'))
    for x1, y1, x2, y2 in [(232, 155, 260, 155), (454, 145, 498, 108), (454, 165, 498, 202), (742, 108, 770, 145), (742, 202, 770, 165)]:
        c.append(f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#44403c' stroke-width='2.5' marker-end='url(#a)'/>")
    c.append(txt(40, 270, 'aplicar_ampliacion.py añade clases con el siguiente ID libre; ningún ID Bxx-Cnnn se regenera.', 14, '#1c1917'))
    c.append(txt(40, 296, 'construir_derivados.py, generar_visuales.py y la CI mantienen cifras, figuras e índices coincidentes.', 14, '#1c1917'))
    return svg(w, h, 'Arquitectura de datos del repositorio', 'Flujo: temario base, catálogo como fuente de verdad, índices y derivados, validación continua.', ''.join(c))


FIGURAS = {'portada.svg': portada, 'mapa-areas.svg': mapa_areas, 'cadena-alimentaria.svg': cadena,
           'rutas.svg': rutas, 'ciclo-unidad.svg': ciclo, 'estado.svg': estado, 'arquitectura.svg': arquitectura}


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--verificar', action='store_true', help='No escribe: falla si un SVG difiere de lo generado.')
    a = p.parse_args()
    d = datos()
    ASSETS.mkdir(exist_ok=True)
    desfasados = []
    for nombre, fn in FIGURAS.items():
        contenido = fn(d)
        f = ASSETS / nombre
        if a.verificar:
            if not f.is_file() or f.read_text(encoding='utf-8') != contenido:
                desfasados.append(nombre)
        else:
            f.write_text(contenido, encoding='utf-8')
    if desfasados:
        print('SVG desactualizados (ejecuta herramientas/generar_visuales.py):', ', '.join(desfasados))
        return 1
    print(f"{len(FIGURAS)} SVG {'al día' if a.verificar else 'generados'} en assets/")
    return 0


if __name__ == '__main__':
    sys.exit(main())

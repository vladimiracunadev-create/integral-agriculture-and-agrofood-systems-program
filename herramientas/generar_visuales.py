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
    ('Aprender', 'y acceder', list(range(1, 6))), ('Comprender', 'la ciencia', list(range(6, 14))),
    ('Cuidar suelo,', 'agua y clima', list(range(14, 23))), ('Producir', 'y manejar', list(range(23, 39))),
    ('Tecnificar', 'e innovar', list(range(39, 50))), ('Transformar', 'y asegurar', [50, 51, 52]),
    ('Distribuir,', 'vender y nutrir', [53, 54, 55]), ('Gestionar', 'y regular', list(range(56, 63))),
    ('Proteger', 'y proyectar', list(range(63, 72))),
]


def miles(n):
    """Formato chileno de miles: 1500 -> 1.500."""
    return f'{n:,}'.replace(',', '.')


# ---------------------------------------------------------------------------
# Control de desborde. GitHub muestra las figuras a unos 640–830 px de ancho
# (≈ 0,7–0,85 del lienzo de 960), así que ningún texto baja de 17 unidades y
# cada texto declara el ancho disponible: si la estimación no cabe, la
# generación se detiene en vez de publicar una figura cortada.
# ---------------------------------------------------------------------------
ANCHO_LETRA = {'ancha': 0.62, 'media': 0.55, 'estrecha': 0.3}
ESTRECHAS = set("iljtfr.,:;'!|·() ")
ANCHAS = set('mwMWOQGD@%—')
DESBORDES = []


def ancho_texto(s, size, weight=400):
    """Estimación conservadora del ancho de un texto en una fuente sans serif."""
    u = 0.0
    for ch in str(s):
        u += ANCHO_LETRA['estrecha'] if ch in ESTRECHAS else ANCHO_LETRA['ancha'] if ch in ANCHAS or ch.isupper() else ANCHO_LETRA['media']
    return u * size * (1.07 if weight >= 700 else 1.0)


def svg(w, h, titulo, desc, cuerpo):
    # width/height explícitos: sin ellos GitHub muestra el archivo como miniatura.
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' font-family='{FONT}' role='img' "
            f"aria-labelledby='t d'><title id='t'>{escape(titulo)}</title><desc id='d'>{escape(desc)}</desc>{cuerpo}</svg>\n")


def txt(x, y, s, size=18, fill='#fff', weight=400, anchor='start', maxw=None):
    """Texto con comprobación de que cabe en `maxw` (por defecto, hasta el margen del lienzo de 960)."""
    if maxw is None:
        maxw = {'start': 920 - x, 'middle': 2 * min(x - 40, 920 - x), 'end': x - 40}[anchor]
    est = ancho_texto(s, size, weight)
    if est > maxw:
        DESBORDES.append(f'«{s}» ({size}px) necesita ~{est:.0f} y tiene {maxw:.0f}')
    return (f"<text x='{x}' y='{y}' font-size='{size}' font-weight='{weight}' fill='{fill}' "
            f"text-anchor='{anchor}'>{escape(str(s))}</text>")


def lista_bloques(nums):
    """B01–B03, B67 · compacta rangos consecutivos."""
    nums, out, i = sorted(nums), [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(f'B{nums[i]:02}' if i == j else f'B{nums[i]:02}–B{nums[j]:02}')
        i = j + 1
    return ', '.join(out)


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


def encabezado(w, h, titulo, sub, oscuro=False):
    fondo, t1, t2 = ('#14281d', '#ffffff', '#d1d5db') if oscuro else ('#f7f7f2', '#14281d', '#44403c')
    return [f"<rect width='{w}' height='{h}' rx='16' fill='{fondo}'/>",
            txt(40, 54, titulo, 30, t1, 700), txt(40, 88, sub, 18, t2)]


def portada(d):
    w, h = 960, 560
    c = [f"<rect width='{w}' height='{h}' rx='16' fill='#14281d'/>",
         txt(480, 64, 'Programa Integral de Agricultura', 38, weight=700, anchor='middle'),
         txt(480, 104, 'Ingeniería agronómica y sistemas agroalimentarios', 24, '#bef264', anchor='middle'),
         txt(480, 138, 'Desde la infancia hasta la especialización · Chile', 19, '#d1d5db', anchor='middle')]
    cifras = [(len(d['bloques']), 'bloques'), (d['clases'], 'clases previstas'), (len(d['areas']), 'áreas'), (len(d['rutas']), 'rutas')]
    for i, (n, lab) in enumerate(cifras):
        x = 40 + i * 225
        c.append(f"<rect x='{x}' y='164' width='205' height='100' rx='14' fill='#fff' fill-opacity='.08' stroke='#bef264' stroke-opacity='.5'/>")
        c.append(txt(x + 102.5, 216, miles(n), 44, weight=700, anchor='middle', maxw=195))
        c.append(txt(x + 102.5, 247, lab, 19, '#d1d5db', anchor='middle', maxw=195))
    # Ocho áreas en dos columnas: color, nombre corto y tamaño.
    for i, (area, a) in enumerate(d['areas'].items()):
        x, y = 40 + (i % 2) * 450, 296 + (i // 2) * 52
        c.append(f"<rect x='{x}' y='{y}' width='30' height='30' rx='6' fill='{AREA_COLOR[area]}'/>")
        c.append(txt(x + 44, y + 22, AREA_CORTA[area], 20, weight=700, maxw=250))
        c.append(txt(x + 430, y + 22, f"{miles(a['clases'])} clases", 18, '#d1d5db', anchor='end', maxw=140))
    c.append(txt(480, h - 30, f"Versión {d['version']} en revisión · malla definida, clases por redactar", 18, '#bef264', anchor='middle'))
    desc = (f"Portada: {len(d['bloques'])} bloques, {miles(d['clases'])} clases previstas, {len(d['areas'])} áreas y "
            f"{len(d['rutas'])} rutas formativas. " + '; '.join(f"{AREA_CORTA[k]}: {len(v['bloques'])} bloques, {v['clases']} clases" for k, v in d['areas'].items()) + '.')
    return svg(w, h, 'Programa Integral de Agricultura y Sistemas Agroalimentarios', desc, ''.join(c))


def mapa_areas(d):
    w = 960
    filas = list(d['areas'].items())
    h = 130 + len(filas) * 66 + 40
    maxc = max(a['clases'] for _, a in filas)
    c = encabezado(w, h, 'Clases previstas por área', 'Largo de la barra = clases del área · cada segmento es un bloque')
    x0, ancho = 300, 500
    for i, (area, a) in enumerate(filas):
        y = 120 + i * 66
        col = AREA_COLOR[area]
        c.append(txt(40, y + 22, AREA_CORTA[area], 20, '#1c1917', 700, maxw=250))
        c.append(txt(40, y + 46, f"{len(a['bloques'])} bloques", 17, '#57534e', maxw=250))
        x = x0
        for b in a['bloques']:
            bw = ancho * len(b['clases']) / maxc
            c.append(f"<g><title>{escape(b['id'])} · {escape(b['titulo'])} · {len(b['clases'])} clases</title>"
                     f"<rect x='{x:.1f}' y='{y + 8}' width='{bw - 2:.1f}' height='38' rx='4' fill='{col}'/></g>")
            x += bw
        c.append(txt(x + 12, y + 34, miles(a['clases']), 20, '#1c1917', 700, maxw=920 - x - 12))
    c.append(txt(40, h - 24, f"Total: {miles(d['clases'])} clases en {len(d['bloques'])} bloques de tamaño variable", 18, '#44403c'))
    desc = 'Barras por área: ' + '; '.join(f"{AREA_CORTA[k]}, {len(v['bloques'])} bloques y {v['clases']} clases" for k, v in filas) + '.'
    return svg(w, h, 'Mapa de áreas del programa', desc, ''.join(c))


def cadena(d):
    # Filas horizontales (no columnas): así cada etapa tiene espacio para nombre, bloques y cifras.
    w = 960
    fila = 56
    h = 120 + len(CADENA) * fila + 50
    por_id = {b['orden']: b for b in d['bloques']}
    c = encabezado(w, h, 'El recorrido completo del alimento', 'De aprender a sembrar a proteger el sistema alimentario', oscuro=True)
    for i, (l1, l2, nums) in enumerate(CADENA):
        y = 112 + i * fila
        col = AREA_COLOR[por_id[nums[0]]['area']]
        clases = sum(len(por_id[n]['clases']) for n in nums)
        c.append(f"<rect x='40' y='{y}' width='880' height='{fila - 8}' rx='10' fill='#fff' fill-opacity='.06'/>")
        c.append(f"<rect x='40' y='{y}' width='320' height='{fila - 8}' rx='10' fill='{col}'/>")
        c.append(txt(58, y + 31, f'{i + 1}. {l1} {l2}', 20, weight=700, maxw=295))
        c.append(txt(380, y + 31, lista_bloques(nums), 18, '#e7e5e4', maxw=380))
        c.append(txt(904, y + 31, f'{clases} clases', 19, '#bef264', 700, anchor='end', maxw=140))
    c.append(txt(40, h - 26, 'Transversal: leyes, seguridad, inclusión y fuentes oficiales verificadas', 18, '#d1d5db'))
    desc = 'Nueve etapas: ' + '; '.join(f"{l1} {l2}: {lista_bloques(nums)}" for l1, l2, nums in CADENA) + '.'
    return svg(w, h, 'Recorrido del alimento cubierto por el programa', desc, ''.join(c))


def rutas(d):
    faltan = [r for _, _, rs in FAMILIAS for r in rs if r not in d['rutas']]
    sobran = [r for r in d['rutas'] if r not in {x for _, _, rs in FAMILIAS for x in rs}]
    if faltan or sobran:
        raise SystemExit(f'Rutas desalineadas con RUTAS-FORMATIVAS.md: faltan {faltan}, sin familia {sobran}')
    w = 960
    col_w, fila_h = 430, 34
    alturas = [76 + len(rs) * fila_h for _, _, rs in FAMILIAS]
    filas_y, y = [], 120
    for i in range(0, len(FAMILIAS), 2):
        filas_y.append(y)
        y += max(alturas[i:i + 2]) + 24
    h = y + 40
    c = encabezado(w, h, f"{len(d['rutas'])} rutas formativas", 'Cada ruta elige bloques por edad, interés u oficio')
    for i, (nombre, colr, rs) in enumerate(FAMILIAS):
        x = 40 + (i % 2) * (col_w + 20)
        y = filas_y[i // 2]
        c.append(f"<rect x='{x}' y='{y}' width='{col_w}' height='{alturas[i]}' rx='12' fill='#fff' stroke='{colr}' stroke-width='2'/>")
        c.append(f"<rect x='{x}' y='{y}' width='{col_w}' height='48' rx='12' fill='{colr}'/>"
                 f"<rect x='{x}' y='{y + 34}' width='{col_w}' height='14' fill='{colr}'/>")
        c.append(txt(x + 18, y + 32, f'{nombre} ({len(rs)})', 20, weight=700, maxw=col_w - 30))
        for j, r in enumerate(rs):
            yy = y + 80 + j * fila_h
            c.append(f"<circle cx='{x + 24}' cy='{yy - 6}' r='5' fill='{colr}'/>")
            c.append(txt(x + 38, yy, r.replace(' (autoestudio complementario)', ' (autoestudio)'), 18, '#1c1917', maxw=col_w - 50))
    c.append(txt(40, h - 24, 'Rutas de autoestudio: no equivalen a títulos ni habilitaciones', 18, '#44403c'))
    desc = 'Familias de rutas: ' + '; '.join(f"{n}: {', '.join(rs)}" for n, _, rs in FAMILIAS) + '.'
    return svg(w, h, 'Rutas formativas por familia', desc, ''.join(c))


def ciclo(d):
    w, h = 960, 360
    estados = [('Planificada', ['Título e ID', 'en el catálogo'], '#78716c'),
               ('Borrador', ['5.000 palabras', 'netas escritas'], '#a16207'),
               ('En revisión', ['Técnica, fuentes', 'y seguridad'], '#1d4ed8'),
               ('Verificada', ['Revisión humana', 'con evidencia'], '#15803d')]
    c = encabezado(w, h, 'Ciclo de vida de cada unidad', 'Avanza solo con evidencia: la extensión no basta') + [
        "<defs><marker id='f' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
        "<path d='M0 0 L10 5 L0 10 Z' fill='#44403c'/></marker></defs>"]
    for i, (e, lineas, col) in enumerate(estados):
        x = 40 + i * 230
        c.append(f"<rect x='{x}' y='120' width='190' height='130' rx='14' fill='{col}'/>")
        c.append(txt(x + 95, 162, e, 22, weight=700, anchor='middle', maxw=176))
        for k, l in enumerate(lineas):
            c.append(txt(x + 95, 198 + k * 24, l, 17, '#f5f5f4', anchor='middle', maxw=176))
        if i < 3:
            c.append(f"<line x1='{x + 194}' y1='185' x2='{x + 226}' y2='185' stroke='#44403c' stroke-width='3' marker-end='url(#f)'/>")
    c.append(txt(40, 296, 'Validador: python herramientas/validar_curriculo.py', 18, '#1c1917', 700))
    c.append(txt(40, 326, f"Publicación total bloqueada hasta verificar las {miles(d['unidades'])} unidades", 18, '#44403c'))
    return svg(w, h, 'Ciclo de vida de una unidad', 'Estados: ' + '; '.join(f"{e}: {' '.join(ls)}" for e, ls, _ in estados) + '.', ''.join(c))


def estado(d):
    w, h = 960, 260
    u, v, b = d['unidades'], d['verificadas'], d['borradores']
    p = u - v - b
    c = encabezado(w, h, 'Estado real del desarrollo', f"{miles(u)} unidades = {miles(d['clases'])} clases + {len(d['bloques'])} introducciones", oscuro=True)
    x, ancho = 40, 880
    for n, col in [(v, '#22c55e'), (b, '#eab308'), (p, '#57534e')]:
        if n:
            bw = ancho * n / u
            c.append(f"<rect x='{x:.1f}' y='112' width='{bw:.1f}' height='40' fill='{col}'/>")
            x += bw
    for i, (n, col, lab) in enumerate([(v, '#22c55e', 'verificadas'), (b, '#eab308', 'en borrador'), (p, '#a8a29e', 'planificadas')]):
        lx = 40 + i * 300
        c.append(f"<rect x='{lx}' y='178' width='20' height='20' rx='4' fill='{col}'/>")
        c.append(txt(lx + 30, 195, f'{miles(n)} {lab}', 20, weight=700, maxw=260))
    c.append(txt(40, 236, 'Calculado desde los archivos reales del repositorio', 17, '#d1d5db'))
    desc = f'{v} unidades verificadas, {b} en borrador o revisión y {p} planificadas, de {u} en total.'
    return svg(w, h, 'Estado del desarrollo', desc, ''.join(c))


def arquitectura(d):
    # Flujo vertical en cuatro pasos: cada caja tiene el ancho completo para su texto.
    w = 960
    pasos = [('1. Fuente', 'temario-base.txt + ampliaciones Axx', 'Malla inicial y cambios justificados', '#78716c'),
             ('2. Verdad', 'curriculo/catalogo.json', 'Numeración consecutiva Bxx-Cnnn', '#15803d'),
             ('3. Derivados', 'Malla, índices, CSV, README y SVG', 'construir_derivados.py y generar_visuales.py', '#0f766e'),
             ('4. Control', 'Validación en CI', 'Falla si algo no coincide con el catálogo', '#c2410c')]
    caja, sep = 74, 30
    h = 120 + len(pasos) * (caja + sep) + 10
    c = encabezado(w, h, 'Cómo se mantiene coherente el repositorio', 'Todo sale del catálogo; nada se escribe dos veces a mano') + [
        "<defs><marker id='a' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
        "<path d='M0 0 L10 5 L0 10 Z' fill='#44403c'/></marker></defs>"]
    for i, (paso, t, s, col) in enumerate(pasos):
        y = 116 + i * (caja + sep)
        c.append(f"<rect x='40' y='{y}' width='880' height='{caja}' rx='12' fill='#fff' stroke='{col}' stroke-width='2'/>")
        c.append(f"<rect x='40' y='{y}' width='190' height='{caja}' rx='12' fill='{col}'/>")
        c.append(txt(135, y + 45, paso, 21, weight=700, anchor='middle', maxw=176))
        c.append(txt(252, y + 32, t, 20, '#1c1917', 700, maxw=650))
        c.append(txt(252, y + 58, s, 17, '#57534e', maxw=650))
        if i < len(pasos) - 1:
            c.append(f"<line x1='135' y1='{y + caja + 2}' x2='135' y2='{y + caja + sep - 3}' stroke='#44403c' stroke-width='3' marker-end='url(#a)'/>")
    return svg(w, h, 'Arquitectura de datos del repositorio',
               'Flujo: ' + '; '.join(f'{p} {t}: {s}' for p, t, s, _ in pasos) + '.', ''.join(c))


def glosarios_svg(d):
    """Portada visual de los glosarios: cada glosario con sus entradas y los términos por área."""
    import glosarios
    g = glosarios.cifras()
    w = 960
    tarjetas = [('Glosario simple', 'para quien empieza', g['terminos'], '#4d7c0f'),
                ('Glosario técnico', 'definición, inglés y bloques', g['terminos'], '#0f766e'),
                ('Vocabulario del campo', 'chilenismos, labores y medidas', g['vocabulario'], '#92400e'),
                ('Frente a frente', 'pares que se confunden', g['pares'], '#6d28d9'),
                ('Se suelen confundir', 'advertencias por término', g['confundir'], '#be123c'),
                ('Inglés – español', 'equivalencias y falsos amigos', g['ingles'], '#1d4ed8'),
                ('Siglas', 'instituciones, normas y unidades', g['siglas'], '#c2410c')]
    filas = -(-len(tarjetas) // 2)
    y_areas = 120 + filas * 84 + 30
    h = y_areas + 50 + 4 * 46 + 40
    c = encabezado(w, h, 'Los glosarios del programa', 'Elige según lo que buscas: lenguaje simple, técnico, del campo o en inglés')
    for i, (t, sub, n, col) in enumerate(tarjetas):
        x, y = 40 + (i % 2) * 450, 116 + (i // 2) * 84
        c.append(f"<rect x='{x}' y='{y}' width='430' height='70' rx='12' fill='#fff' stroke='{col}' stroke-width='2'/>")
        c.append(f"<rect x='{x}' y='{y}' width='10' height='70' rx='5' fill='{col}'/>")
        c.append(txt(x + 26, y + 31, t, 20, '#1c1917', 700, maxw=300))
        c.append(txt(x + 26, y + 56, sub, 17, '#57534e', maxw=300))
        c.append(txt(x + 412, y + 46, miles(n), 30, col, 700, anchor='end', maxw=100))
    c.append(txt(40, y_areas + 24, 'Términos por área', 22, '#14281d', 700))
    mx = max([n for _, _, n in g['por_area']] + [1])
    for i, (corto, _, n) in enumerate(g['por_area']):
        x, y = 40 + (i % 2) * 450, y_areas + 50 + (i // 2) * 46
        col = list(AREA_COLOR.values())[i]
        c.append(txt(x, y + 22, corto, 18, '#1c1917', maxw=220))
        bw = 150 * n / mx
        c.append(f"<rect x='{x + 230}' y='{y + 6}' width='{max(bw, 2):.1f}' height='22' rx='4' fill='{col}'/>")
        c.append(txt(x + 238 + bw, y + 23, miles(n), 18, '#1c1917', 700, maxw=60))
    desc = ('Glosarios: ' + '; '.join(f'{t}: {n} entradas' for t, _, n, _ in tarjetas) + '. Términos por área: '
            + '; '.join(f'{a}: {n}' for a, _, n in g['por_area']) + '.')
    return svg(w, h, 'Los glosarios del programa', desc, ''.join(c))


FIGURAS = {'portada.svg': portada, 'mapa-areas.svg': mapa_areas, 'cadena-alimentaria.svg': cadena,
           'rutas.svg': rutas, 'ciclo-unidad.svg': ciclo, 'estado.svg': estado, 'arquitectura.svg': arquitectura, 'glosarios.svg': glosarios_svg}


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--verificar', action='store_true', help='No escribe: falla si un SVG difiere de lo generado.')
    a = p.parse_args()
    d = datos()
    ASSETS.mkdir(exist_ok=True)
    desfasados = []
    contenidos = {nombre: fn(d) for nombre, fn in FIGURAS.items()}
    if DESBORDES:
        print('Textos que no caben en su caja (acorta el texto o amplía la caja):')
        print('\n'.join('  - ' + x for x in DESBORDES))
        return 1
    for nombre, contenido in contenidos.items():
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

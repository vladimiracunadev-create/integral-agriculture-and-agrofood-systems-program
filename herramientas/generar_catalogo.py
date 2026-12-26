#!/usr/bin/env python3
"""Inicialización reproducible del catálogo original. No ejecutar para renumerar una revisión publicada."""
from pathlib import Path
import csv, json, re, unicodedata
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'curriculo'/'temario-base.txt'
GROUPS=[
(1,3,'Acceso universal, infancia y autocultivo'),
(4,11,'Fundamentos científicos y territoriales'),
(12,20,'Suelo, agua, clima y agroecología'),
(21,34,'Sistemas productivos y gestión agronómica'),
(35,45,'Ingeniería, AgTech y biotecnología'),
(46,50,'Alimentos, abastecimiento y comercialización'),
(51,56,'Economía, asociatividad, leyes y comercio'),
(57,64,'Resiliencia, sociedad, investigación y ejercicio profesional')]
def slug(s):
    s=''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def main():
    # Protección: desde la publicación el catálogo es la fuente de verdad y puede contener ampliaciones.
    # Regenerarlo desde la fotografía inicial borraría clases nuevas y su orden local.
    actual=ROOT/'curriculo'/'catalogo.json'
    if actual.exists() and '--forzar-reconstruccion-inicial' not in __import__('sys').argv:
        raise SystemExit('catalogo.json ya existe: usa herramientas/aplicar_ampliacion.py y construir_derivados.py. '
                         'Esta herramienta solo documenta cómo se creó la edición inicial.')
    lines=BASE.read_text(encoding='utf-8').splitlines()
    blocks=[]; seen=set()
    for i in range(0,len(lines),2):
        bid,name=lines[i].split('|',1)
        n=int(bid[1:])
        group=next(s for a,b,s in GROUPS if a<=n<=b)
        lessons=[]
        for order,title in enumerate(lines[i+1].split(';'),1):
            title=title.strip()
            assert title and slug(title) not in seen, title
            seen.add(slug(title))
            lid=f'{bid}-C{order:03}'
            lessons.append(dict(id=lid,orden=order,titulo=title,slug=slug(title),
                archivo=f'contenido/{bid}/{lid}.md',estado='planificada',minimo_palabras=5000))
        blocks.append(dict(id=bid,orden=n,titulo=name,area=group,introduccion=f'contenido/{bid}/INTRODUCCION.md',
          estado_introduccion='planificada',minimo_palabras_introduccion=5000,clases=lessons))
    assert len(blocks)==64 and sum(len(b['clases']) for b in blocks)==1500
    data=dict(version='0.1.0',idioma='es-CL',fecha='2026-12-25',tipo='diseno_curricular',bloques=blocks)
    out=ROOT/'curriculo'
    (out/'catalogo.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    with (out/'catalogo.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(['bloque_id','bloque_titulo','area','clase_id','orden_local','titulo','estado','archivo_objetivo','minimo_palabras'])
        for b in blocks:
            for c in b['clases']: w.writerow([b['id'],b['titulo'],b['area'],c['id'],c['orden'],c['titulo'],c['estado'],c['archivo'],c['minimo_palabras']])
    md=['# Malla curricular completa — catálogo de 1.500 clases','',
        '> Diseño inicial: títulos y orden pedagógico, no lecciones redactadas. La numeración visible es local a cada bloque. Edición inicial; las renumeraciones posteriores se registran en curriculo/migraciones/.','',
        '| Bloque | Tema | Clases |','|---|---|---:|']
    for b in blocks: md.append(f"| {b['id']} | [{b['titulo']}](bloques/{b['id']}.md) | {len(b['clases'])} |")
    md.extend(['','**Total: 64 bloques · 1.500 clases planificadas.**',''])
    (out/'MALLA-CURRICULAR.md').write_text('\n'.join(md),encoding='utf-8')
    folder=out/'bloques';folder.mkdir(exist_ok=True)
    for b in blocks:
        m=[f"# {b['id']} — {b['titulo']}","",f"Área: {b['area']}.","",f"Clases: {len(b['clases'])}. Introducción: 5.000 palabras educativas mínimas, por redactar.","","[Volver a la malla](../MALLA-CURRICULAR.md)","","| Orden local | ID estable | Clase | Estado |","|---:|---|---|---|"]
        m += [f"| {c['orden']} | {c['id']} | {c['titulo']} | Planificada |" for c in b['clases']]
        (folder/f"{b['id']}.md").write_text('\n'.join(m)+'\n',encoding='utf-8')
    print('Catálogo inicial generado: 64 bloques, 1.500 títulos únicos.')
if __name__=='__main__': main()

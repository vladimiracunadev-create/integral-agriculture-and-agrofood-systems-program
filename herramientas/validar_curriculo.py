#!/usr/bin/env python3
"""Valida catálogo y contenido. --publicacion exige todas las unidades completas.

La meta de clases ya no es fija: la define el catálogo (1.500 fue la referencia inicial).
La numeración es consecutiva (AGENTS.md, regla 5): bloques B01..Bnn y clases Bxx-C001.. sin saltos.
Lo invariable es el contenido de la fotografía inicial: cada clase de temario-base.txt debe seguir
existiendo con su título; su ID vigente se obtiene recorriendo curriculo/migraciones/Mnn-*.csv.
"""
import argparse, json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from renumeracion import cadena_equivalencias  # noqa: E402
def count_body(text):
    start='<!-- CONTENIDO:INICIO -->'; end='<!-- CONTENIDO:FIN -->'
    if text.count(start)!=1 or text.count(end)!=1: return None
    before,_,rem=text.partition(start); body,_,after=rem.partition(end)
    if end in before or start in after:return None
    body=re.sub(r'(?ms)^\s*```.*?^\s*```\s*$', '', body)
    body=re.sub(r'<!--.*?-->', '', body, flags=re.S)
    body=re.sub(r'!\[[^\]]*\]\([^)]+\)', '', body)
    body=re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', body)
    body=re.sub(r'https?://\S+', '', body)
    body=re.sub(r'(?m)^\s{0,3}#{1,6}\s+.*$', '', body)
    body=re.sub(r'(?m)^\s*\|.*$', '', body)
    return len(re.findall(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*",body,flags=re.U))
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--publicacion',action='store_true',help='Exige que todas las unidades del catálogo (clases + introducciones) estén verificadas y completas.')
    a=p.parse_args()
    d=json.loads((ROOT/'curriculo'/'catalogo.json').read_text(encoding='utf-8'))
    blocks=d['bloques']; errors=[]; ids=set(); titles=set(); n=0; pending=0; verified=0; undeclared=0; words=0; lengths=set()
    def check(path,min_words,state,label):
        nonlocal pending,verified,undeclared,words
        f=ROOT/path
        if not f.is_file():
            if state=='verificada':errors.append(f'{label}: marcado verificado pero falta archivo')
            pending+=1;return
        txt=f.read_text(encoding='utf-8')
        w=count_body(txt)
        if w is None: errors.append(f'{label}: delimitadores de contenido inválidos');pending+=1;return
        words+=w
        if w<min_words:
            if state=='verificada':errors.append(f'{label}: solo {w} palabras; mínimo {min_words}')
            pending+=1;return
        if state!='verificada':
            undeclared+=1;pending+=1;return
        required=['## Objetivos','## Prerrequisitos','## Desarrollo','## Actividades','## Evaluación','## Glosario','## Fuentes','## Seguridad y límites']
        absent=[heading for heading in required if heading not in txt]
        if absent: errors.append(f'{label}: faltan secciones {absent}');pending+=1;return
        verified+=1
    for pos,b in enumerate(blocks,1):
        bid=b['id']
        if bid in ids or b['orden']!=pos or bid!=f'B{pos:02}':errors.append(f'Bloque {bid}: numeración no consecutiva (esperado B{pos:02})')
        if b['introduccion']!=f'contenido/{bid}/INTRODUCCION.md':errors.append(f'{bid}: ruta de introducción inesperada')
        ids.add(bid);lengths.add(len(b['clases']))
        check(b['introduccion'],b['minimo_palabras_introduccion'],b['estado_introduccion'],bid)
        for j,c in enumerate(b['clases'],1):
            n+=1
            key=c['titulo'].strip().casefold()
            if c['id'] in ids or key in titles or not re.fullmatch(bid+r'-C\d{3,}',c['id']):errors.append(f"ID o título repetido/inválido: {c['id']}")
            if c['orden']!=j or c['id']!=f'{bid}-C{j:03}': errors.append(f"{c['id']}: numeración no consecutiva (esperado {bid}-C{j:03})")
            if c['archivo']!=f"contenido/{bid}/{c['id']}.md": errors.append(f"{c['id']}: ruta de archivo inesperada")
            if c['minimo_palabras']<5000 or b['minimo_palabras_introduccion']<5000:errors.append(f"{c['id']}: mínimo inferior a 5.000")
            ids.add(c['id']);titles.add(key)
            check(c['archivo'],c['minimo_palabras'],c['estado'],c['id'])
    # Fotografía inicial: 64 bloques y 1.500 clases que deben seguir existiendo con su título,
    # en el ID vigente que indican las migraciones registradas.
    vigente=cadena_equivalencias()
    base=(ROOT/'curriculo'/'temario-base.txt').read_text(encoding='utf-8').splitlines()
    actuales={c['id']:c['titulo'] for b in blocks for c in b['clases']}
    bloques_actuales={b['id']:b['titulo'] for b in blocks}
    for i in range(0,len(base),2):
        bid,titulo=base[i].split('|',1)
        if bloques_actuales.get(vigente(bid))!=titulo: errors.append(f'{bid}→{vigente(bid)}: bloque de la fotografía inicial ausente o renombrado')
        for k,t in enumerate(base[i+1].split(';'),1):
            cid=vigente(f'{bid}-C{k:03}')
            if actuales.get(cid)!=t.strip(): errors.append(f'{bid}-C{k:03}→{cid}: clase de la fotografía inicial ausente o con título cambiado')
    if len(blocks)<64 or n<1500:errors.append(f'El catálogo no puede tener menos que la edición inicial (64 / 1500); encontrados {len(blocks)} / {n}')
    if len(lengths)<2:errors.append('Todos los bloques tienen el mismo tamaño')
    if a.publicacion and pending:errors.append(f'No publicable: {pending} unidades pendientes de desarrollo o revisión')
    print(json.dumps(dict(version=d['version'],ampliaciones=d.get('ampliaciones',[]),bloques=len(blocks),clases=n,unidades=n+len(blocks),longitudes_distintas=sorted(lengths),unidades_verificadas=verified,unidades_pendientes=pending,
         borradores_con_extension_no_verificados=undeclared,palabras_educativas_detectadas=words,errores=errors,
         modo='publicacion' if a.publicacion else 'estructura'),ensure_ascii=False,indent=2))
    return int(bool(errors))
if __name__=='__main__':sys.exit(main())

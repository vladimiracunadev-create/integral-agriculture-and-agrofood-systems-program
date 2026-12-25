#!/usr/bin/env python3
"""Valida catálogo y contenido. --publicacion exige todas las unidades completas."""
import argparse, json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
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
    p.add_argument('--publicacion',action='store_true',help='Exige 1.564 unidades verificadas y completas en la edición inicial.')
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
        if bid in ids or b['orden']!=pos:errors.append(f'Bloque duplicado u orden inválido: {bid}')
        ids.add(bid);lengths.add(len(b['clases']))
        check(b['introduccion'],b['minimo_palabras_introduccion'],b['estado_introduccion'],bid)
        for j,c in enumerate(b['clases'],1):
            n+=1
            key=c['titulo'].strip().casefold()
            if c['id'] in ids or key in titles or not re.fullmatch(bid+r'-C\d{3,}',c['id']):errors.append(f"ID o título repetido/inválido: {c['id']}")
            if c['orden']!=j: errors.append(f"{c['id']}: orden local no consecutivo")
            if c['minimo_palabras']<5000 or b['minimo_palabras_introduccion']<5000:errors.append(f"{c['id']}: mínimo inferior a 5.000")
            ids.add(c['id']);titles.add(key)
            check(c['archivo'],c['minimo_palabras'],c['estado'],c['id'])
    if len(blocks)!=64 or n!=1500:errors.append(f'La edición inicial exige 64 bloques y 1500 clases; encontrados {len(blocks)} / {n}')
    if len(lengths)<2:errors.append('Todos los bloques tienen el mismo tamaño')
    if a.publicacion and pending:errors.append(f'No publicable: {pending} unidades pendientes de desarrollo o revisión')
    print(json.dumps(dict(bloques=len(blocks),clases=n,longitudes_distintas=sorted(lengths),unidades_verificadas=verified,unidades_pendientes=pending,
         borradores_con_extension_no_verificados=undeclared,palabras_educativas_detectadas=words,errores=errors,
         modo='publicacion' if a.publicacion else 'estructura'),ensure_ascii=False,indent=2))
    return int(bool(errors))
if __name__=='__main__':sys.exit(main())

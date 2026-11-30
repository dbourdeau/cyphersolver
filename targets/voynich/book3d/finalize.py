import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from faces import L,SPINE
OUT='../../../docs/ljs51-book/voynich/'
pages=[]
def face(f): return {'id':f['id'],'label':f['label']}
for l in L:
    e={'folio':l['folio'],'front':face(l['front']),'back':face(l['back'])}
    if l.get('board'): e['board']=True
    if 'fold' in l:
        f=l['fold']
        def comp(c): return None if c is None else {'id':c['id'],'label':c['label'],'file':f"fold/{c['id']}.jpg"}
        e['fold']={'cols':f['cols'],'rows':f['rows'],'attach':f['attach'],'attachBack':f['attachBack'],
          'colEdges':{'front':f['colEdgesFront'],'back':f['colEdgesBack']},
          'front':comp(f['front']),'back':comp(f['back']),'confidence':f['confidence'],'note':f['note']}
        for k in ('front','back'):
            c=e['fold'][k]
            if c: assert os.path.exists(OUT+c['file']),c
    for k in ('front','back'): assert os.path.exists(OUT+f"pages/{e[k]['id']}.jpg"),e[k]
    pages.append(e)
pages.append({'spine':face(SPINE)})
json.dump(pages,open(OUT+'pages.json','w'),indent=1)
cfg=json.load(open(OUT+'config.json')); cfg['leafCount']=len(pages)-1
json.dump(cfg,open(OUT+'config.json','w'),indent=1)
b=json.load(open('boxes.json')); b.pop('v181a',None); json.dump(b,open('boxes.json','w'))
ids={p[k]['id'] for p in pages if 'front' in p for k in ('front','back')}|{'v211'}
import glob
extra=[os.path.basename(f) for f in glob.glob(OUT+'pages/*.jpg') if os.path.basename(f)[:-4] not in ids]
print(len(pages),'extra pages files:',extra)

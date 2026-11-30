import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,glob
from faces import L,SPINE
import stage4 as S4
OUT='../../../docs/ljs51-book/voynich/'
comps=json.load(open('work/composites.json'))
pages=[]
def face(f): return {'id':f['id'],'label':f['label']}
for l in L:
    e={'folio':l['folio'],'front':face(l['front']),'back':face(l['back'])}
    if l.get('board'): e['board']=True
    if 'fold' in l:
        f=l['fold']; fo=l['folio']
        def comp(c): return None if c is None else {'id':c['id'],'label':c['label'],'file':f"fold/{c['id']}.jpg",'mask':f"fold/{c['id']}.mask.png",'size':comps[c['id']]['size']}
        e['fold']={'cols':f['cols'],'rows':f['rows'],'attach':f['attach'],'attachBack':f['attachBack'],
          'colEdges':{'front':f['colEdgesFront'],'back':f['colEdgesBack']},
          'front':comp(f['front']),'back':comp(f['back']),'confidence':S4.CONF[fo],'note':f['note']}
        panels=[]
        for i,p in enumerate(S4.P[fo]):
            def rect(side,b):
                cdef=f[side]
                if not cdef or b is None: return None
                g=comps[cdef['id']]; x0,x1=g['xr']; y0,y1=g['y']
                u0,u1=(b[0]-x0)/(x1-x0),(b[1]-x0)/(x1-x0)
                if p.get('y'): v0,v1=(p['y'][0]-y0)/(y1-y0),(p['y'][1]-y0)/(y1-y0)
                else: v0,v1=0.0,1.0
                r=dict(u0=round(max(0,u0),4),u1=round(min(1,u1),4),v0=round(max(0,v0),4),v1=round(min(1,v1),4))
                r['file']=f"fold/{cdef['id']}.jpg"; r['mask']=f"fold/{cdef['id']}.mask.png"; return r
            b=p['fr'] if p['fr'] else p['bk']; ref=f['front'] if p['fr'] else f['back']
            canvas=ref['canvas']; Wc=comps[ref['id']]['W']; Hc=comps[ref['id']]['H']
            sc=S4.SCALE.get(canvas,1.0)
            wl=(b[1]-b[0])*Wc/(S4.LEAFW*sc)
            if p.get('y'): hl=(p['y'][1]-p['y'][0])*Hc/(3528*sc)
            else: hl=(comps[ref['id']]['box'][3]-comps[ref['id']]['box'][1])/(3528*sc)
            hinge,edge=p['hinge']
            panels.append(dict(id=f"f{fo}-p{i}",index=i,col=(i if not p.get('y') else None),row=None,
              widthLeaf=round(wl,2),heightLeaf=round(hl,2),hingeTo=hinge,hingeEdge=edge,foldAngleDir=1,
              additionalFold=bool(p.get('addfold')),front=rect('front',p['fr']),back=rect('back',p['bk']),
              maskFile=(f['front'] or f['back'] and None) and None))
        # grid positions for the 2-D sheets
        if fo==85: gp=[(0,1),(0,0)]
        elif fo==86: gp=[(1,1),(2,1),(1,0),(2,0)]
        else: gp=[(i,0) for i in range(len(panels))]
        for pnl,(c,r) in zip(panels,gp):
            pnl['col'],pnl['row']=c,r
            fr=pnl['front'] or {}; bk=pnl['back'] or {}
            pnl['maskFile']={'front':fr.get('mask'),'back':bk.get('mask')}
        e['fold']['panels']=panels; e['fold']['foldOrder']=S4.FOLDORDER[fo]
        e['fold']['foldAngleDirMeaning']='+1: the panel folds forward over the face on which it is hinged (recto-to-recto, its verso ends up outside); -1: folds back under it. Direction is inferred, see README.'
    pages.append(e)
pages.append({'spine':face(SPINE)})
json.dump(pages,open(OUT+'pages.json','w'),indent=1)
cfg=json.load(open(OUT+'config.json')); cfg['leafCount']=len(pages)-1
cfg['dims'].update({"leafWidthMeasuredPx":2544,"leafHeightMeasuredPx":3528})
json.dump(cfg,open(OUT+'config.json','w'),indent=1)
for l in L:
    if 'fold' in l:
        e=[p for p in pages if p.get('folio')==l['folio']][0]['fold']
        print(l['folio'],[(p['widthLeaf'],p['heightLeaf']) for p in e['panels']])

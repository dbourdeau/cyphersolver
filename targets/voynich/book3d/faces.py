# Leaf/face table for the Voynich model. Face spec: (id, canvas, xr, yr, label)
# xr / yr = fractions of the master canvas (None = use the auto/override box of the canvas)
import json
cs=json.load(open('canvases.json'))
LABEL={c[0]:(c[1]['none'][0] if isinstance(c[1],dict) else c[1][0]) for c in cs}
def fid(c,s=''): return f'v{c:03d}{s}'
leaves=[]   # each: dict(front=(id,canvas,xr,yr,label), back=..., fold=optional dict)
def F(c,label,xr=None,yr=None,s=''): return dict(id=fid(c,s),canvas=c,xr=xr,yr=yr,label=label)
def std(c,fol): return dict(folio=fol,front=F(c,f'f. {fol}r'),back=F(c+1,f'f. {fol}v'))
leaves.append(dict(folio='cover',board=True,front=F(0,'Front cover (outside)'),back=F(1,'Front cover (inside)')))
# folio numbers of canvases 2..115 by label
def folio_of(c): return int(''.join(ch for ch in LABEL[c] if ch.isdigit()))
for c in list(range(2,116,2))+[116,118]: leaves.append(std(c,folio_of(c)))
# foldouts etc, appended in order after 66
def fold(cols,rows,attach,front,back,note,edgesF=None,edgesB=None,attachB=None,conf='low'):
    return dict(cols=cols,rows=rows,attach=attach,attachBack=attachB,front=front,back=back,note=note,colEdgesFront=edgesF,colEdgesBack=edgesB,confidence=conf)
def comp(c,xr,label,s='c'): return dict(id=fid(c,s),canvas=c,xr=xr,yr=None,label=label)
L=leaves
L.append(dict(folio=67,front=F(120,'f. 67r (panel 1)',[0.028,0.505],s='a'),back=F(121,'f. 67v (panel 1)',[0.496,0.962],s='a'),
  fold=fold(2,1,[0,0],comp(120,[0.028,0.973],'f. 67r unfolded (panels 1-2)'),comp(121,[0.027,0.967],'f. 67v unfolded as photographed (spine at right: panels 2,1)'),
   'Two panels. Recto: panel 1 (attached) left, panel 2 right. Verso composite is stored as photographed, spine at the RIGHT, so the attached panel is col 1.',
   [0,0.5,1],[0,0.5,1],[1,0],'medium')))
L.append(dict(folio=68,front=F(122,'f. 68r (panel 1)',[0.032,0.306],s='a'),back=F(123,'f. 68v (panel 1)',[0.693,0.978],s='a'),
  fold=fold(3,1,[0,0],comp(122,[0.02,0.995],'f. 68r unfolded (panels 1-3)'),comp(123,[0.03,0.98],'f. 68v unfolded as photographed (spine at right)'),
   'Three panels. Crease positions estimated from the scans (see colEdges).',[0,0.304,0.567,1],[0,0.42,0.70,1],[2,0],'medium')))
L.append(dict(folio=69,front=F(124,'f. 69r'),back=F(125,'f. 69v',[0.065,0.343],s='a')))
L.append(dict(folio=70,front=F(125,'f. 70r (panel 1)',[0.343,0.604],s='b'),back=F(126,'f. 70v (panel 1)',[0.37,0.893],s='a'),
  fold=fold(3,1,[0,0],comp(125,[0.343,0.974],'f. 70r unfolded (panels 1-3; panel 3 narrow)'),comp(126,[0.0,0.893],'f. 70v partly unfolded as photographed (spine at right)'),
   'Recto: three creased panels of unequal width. Verso: only a partial unfolding is photographed (canvas 126; canvas 127 shows another part and is not used).',
   [0,0.41,0.78,1],[0,0.5,1],[1,0],'low')))
L.append(dict(folio=71,front=F(128,'f. 71r'),back=F(129,'f. 71v',[0.055,0.26],s='a')))
L.append(dict(folio=72,front=F(129,'f. 72r (panel 1)',[0.267,0.489],s='b'),back=F(131,'f. 72v (panel 1)',[0.07,0.96]),
  fold=fold(3,1,[0,0],comp(129,[0.267,0.985],'f. 72r unfolded (panels 1-3)'),comp(130,[0.0,0.985],'f. 72v partly unfolded as photographed (spine at right)'),
   'Voynich.nu: f72 is a foldout attached to f71, panels numbered away from the binding on both sides. Verso composite is canvas 130; attached verso panel is canvas 131 (hole at its right edge matches the hole in 72r1).',
   [0,0.308,0.57,1],[0,0.4,0.7,1],[2,0],'medium')))
L.append(std(132,73))
for c in range(134,154,2): L.append(std(c,folio_of(c)))
L.append(dict(folio=85,front=F(154,'f. 85r'),back=F(157,'f. 85v',[0.055,0.385],[0.49,0.985],s='a'),
  fold=fold(3,2,[0,1],None,comp(157,[0.045,0.98],'ff. 85v-86r side unfolded (3 x 2 sheet; f85 = left column)'),
   'Per voynich.nu (quire 14) f85 is the left column of the 3 x 2 sheet: the attached panel (bottom-left) and one panel above it, hinged along the head. Only the verso side is photographed unfolded.',None,None,[0,1],'medium')))
L.append(dict(folio=86,front=F(157,'f. 86r (attached cell)',[0.39,0.716],[0.49,0.985],s='b'),back=F(156,'f. 86v',[0.0,0.50],s='a'),
  fold=fold(3,2,[1,1],comp(157,[0.045,0.98],'ff. 85v-86r side unfolded (3 x 2 grid)'),comp(155,[0.0,1.0],'other side, partly unfolded (canvas 155)','c'),
   'A 3 x 2 sheet. In canvas 157 the bottom-left cell is the standard left-hand page f85v; the attached cell is bottom-middle; the top row spans all three columns. Other side only partly photographed. Which leaf (85 or 86) the sheet belongs to is not established.',None,None,None,'low')))
L.append(std(158,87))
L.append(dict(folio=88,front=F(160,'f. 88r'),back=F(161,'f. 88v',[0.013,0.30],s='a')))
L.append(dict(folio=89,front=F(161,'f. 89r (panel 1)',[0.314,0.60],s='b'),back=F(162,'f. 89v (panel 1)',[0.44,0.95]),
  fold=fold(3,1,[0,0],comp(161,[0.30,0.978],'f. 89r unfolded (panels 1-3)'),comp(162,[0.026,0.981],'f. 89v side as photographed, spine at right (canvas 162, partly unfolded)'),
   'Panel count inferred from visible creases; verso composite is a partial spread.',[0,0.40,0.74,1],[0,0.5,1],[1,0],'low')))
L.append(dict(folio=90,front=F(164,'f. 90r'),back=F(165,'f. 90v')))
L.append(std(166,93))
L.append(dict(folio=94,front=F(168,'f. 94r'),back=F(169,'f. 94v',[0.074,0.38],s='a')))
L.append(dict(folio=95,front=F(169,'f. 95r (panel 1)',[0.391,0.702],s='b'),back=F(171,'f. 95v'),
  fold=fold(2,1,[0,0],comp(169,[0.38,0.97],'f. 95r unfolded (panels 1-2)'),comp(170,None,'f. 95v part (canvas 170)'),
   'Two panels visible at the right of canvas 169; verso only as a partial scan.',[0,0.52,1],None,None,'low')))
L.append(std(172,96)); L.append(std(174,99))
L.append(dict(folio=100,front=F(176,'f. 100r'),back=F(177,'f. 100v',[0.06,0.39],s='a')))
L.append(dict(folio=101,front=F(177,'f. 101r (panel 1)',[0.39,0.68],s='b'),back=F(178,'f. 101v'),
  fold=fold(2,1,[0,0],comp(177,[0.39,0.977],'f. 101r unfolded (panels 1-2)'),comp(179,[0.005,0.337],'f. 101v side (canvas 179 left page)','d'),
   'Two panels at the right of canvas 177.',[0,0.49,1],None,None,'low')))
L.append(dict(folio=102,front=F(179,'f. 102r (panel 1)',[0.337,0.65],s='b'),back=F(181,'f. 102v'),
  fold=fold(2,1,[0,0],comp(179,[0.337,0.995],'f. 102r unfolded (panels 1-2)'),comp(180,None,'f. 102v part (canvas 180)'),
   'Two panels at the right of canvas 179 (second panel torn).',[0,0.5,1],None,None,'low')))
for c in range(182,206,2): L.append(std(c,folio_of(c)))
L.append(dict(folio='back flyleaf',front=F(206,'Back flyleaf recto'),back=F(207,'Back flyleaf verso',[0.01,0.47],s='a')))
L.append(dict(folio='back cover',board=True,front=F(207,'Back cover (inside)',[0.50,0.995],s='b'),back=F(212,'Back cover (outside)')))
SPINE=F(211,'Spine')
if __name__=='__main__':
    print(len(L)); print([ (l['folio']) for l in L][:5],[l['folio'] for l in L][-6:])
    for l in L:
        for k in ('front','back'):
            assert l[k]['canvas'] in LABEL

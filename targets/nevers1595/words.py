#!/usr/bin/env python3
"""Split the key output into words and count them. A word is 'read' only if the unedited key output is the word as it stands
(period spelling kept); any missing, changed, extra or unknown sign makes it a hole. Writes reading.tsv."""
import pathlib
from decode import R, val
H = pathlib.Path(__file__).resolve().parent
# per passage: key output of each word, in order; after '=' the proposed word if it is a hole; '?' = not proposed
W = [
't.e.m.p=temps (Roy) d.o.i.t m.e.t.r=mettre b.n.i.r=a_venir?',
'(nous) p.u.i.s.i.o.n.s d.s.a.i.e.r=delaier? l.o.i.s.i.r (Roy) de (faire) [k].re=? (que) l.a.d.[H2]=? de (Roy) (ie) re.c.o.n.o.i.s u.e.r.i.t.a.b.l.e [j]=? [Z]=? d.i.re c.a.m.b.re s.e p.e.r.de.r.a [w]=si (Roy) n.e (les) s.e.c.o.u.r.t (bien) t.o.s.t o.u (nous) n.a.t.a.r.d.i.o.n.s l.e c.o.n.b.a.t',
'a.p.r.o.c.h.i.o.n.s d.(ennemis) a l.i.e.u=lieue et de.m.i.e e.n.t.r.e c.a.t.e.l.e.t et c.a.[w1].[w2].r.a.i=Cambrai o.u i.l n.i a p.a.s d.u c.s.u.e.r.t=couvert n.i f.o.u.r.a.g.e p.u.s=plus d.[R2]=de c.h.a.u.i.m.e=chaume d.o.n.t r.[ZZ]=rend i.m.p.o.s.i.b.l.e d.i s.e.i.o.u.r.m.e.r=sejourner (plus) de u.n i.o.u.r',
'h.a.z.a.r.de.e.r=hazarder d.e.u.x m.i.l (hommes) [H2]=? (ie).o.i.n.t=ioint d.(un) p.a.r.e.i.l n.o.m.b.re de (hommes) e.n g.a.r.d.e de t.o.u.s c.o.t.e.z',
're=la? [WO]=cavalerie?',
'l.e r.e.t.o.u=retour (nous) (faire).o.n.s=ferons e.n t.e.l.l.e e.s.p.o.u.e.n.t.e e.t s.i n.o.i.n=loin',
'(nous) a m.a.r.c.o.i.n s.e a.u.e.n.s.e.r [z]=iusques? a n.o.i.e.l.e',
'n.d.u.r.o.n.t=endurant c.i.c=cinc m.i.l (hommes) (nous) (nous) t.r.o.u.e.r.o.n.s (bien) e.n.g.a.g.e.s e.t (bien) f.o.i.b.l.e.s',
'd.e.n.s d.i.x i.o.u.r.s l.e e.c.o.u.p=coup s.e f.r.a.p.e.r.a',
'o.u=on s.e.r.o.i.t a m.a.r.c.o.i.n d.e c.o.n.d.u.i.r.e a c.a.m.b.r.e t.o.u.s (les) (hommes) et [WO]=cavalerie? e.t (nous).n.s.u=ensuite? d.e.u.z i.o.u.r=iours (plus) a.p.r.e.s (faire) s.o.r.t.r=sortir [WO]=cavalerie? o.o=? (que) n.i p.o.u.r.o.i.e.t=pourroient u.[OR2].r.e=vivre et [H]=? (les) (hommes) de.f.e.n.d.r=defendre (Roy) (un) [J2]=? l.o=? p.o.u.r s.i t.a.t.e.n.i.e.n=attendant? a.u.e.n.u.e d.u (Roy)',
'[+]=y? u.e.n.[q2].i.r=venir?',
'c.e d.e.r.n.i.e.r s.e.c.o.s.r.s=secours a l.e (faire) [XX]=en g.r.o.s',
'm.i.n.t.e.n.e.n.t=maintenant (faire)',
'n.e.s.t e.n d.e.n.g.e=danger de s.u.c.e.d.e.t=succeder',
]
PROBABLE = ('(que)', '(plus)', '(un)', '(ie)')   # word signs fixed from the sense in one or two places: counted as holes
rows = []; tot = ok = code = 0
for i, (r, w) in enumerate(zip(R, W)):
    got = [val(s) for s in r if val(s)]
    words = [x for x in __import__('re').findall(r'((?:\[[^\]]*\]|\([^)]*\)|[a-z]+)(?:\.(?:\[[^\]]*\]|\([^)]*\)|[a-z]+))*)(=[^ ]*)?', w)]
    flat = [u for a, _ in words for u in a.split('.')]
    assert flat == got, (i, [(a, b) for a, b in zip(flat, got) if a != b][:3], len(flat), len(got))
    for a, b in words:
        hole = bool(b) or any(s in a for s in PROBABLE); tot += 1; ok += not hole
        rows.append((i, a.replace('.', ''), b[1:] if b else a.replace('.', '').strip('()'), 'hole' if hole else 'read'))
with open(H/'reading.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('passage\tkey output\tword\tstatus\n'); f.writelines('\t'.join(map(str, x)) + '\n' for x in rows)
print(f'{tot} words, {ok} read ({100*ok/tot:.1f}%), {tot-ok} holes')

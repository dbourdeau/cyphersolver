#!/usr/bin/env python3
"""Applique les signes gagnes a la base ; ecrit reread_f263r.txt, reread_f263v.txt, corrections_263.tsv ; verifie MOTS.tsv."""
import csv,json,os,re,sys,unicodedata
D=os.path.dirname(os.path.abspath(__file__))
def P(p): return os.path.join(D,p)
# (face, ligne, ancien, nouveau, cle)
C=[('263r','1.2','7 B f q u','7 B cy q u','qu'),
('263r','1.5','# 7 E b Pi','# 7 E3 b Pi','des1'),
('263r','1.5','# L E : psi','# L E3 : psi','des2'),
('263r','1.9','# L E Oi','# L E3 Oi','desA'),
('263r','1.10','G Tn wf','G tl wf','faict'),
('263r','1.10','phi q 7','cy q 7','que'),
('263r','1.11','L Tn psi? b Gm? E','L tl psi b Gm? E3','can1+can2+can4'),
('263r','1.12','ne 7 psi d f Oi w','ne 7 T psi b Eb w','dev1+dev2+dev3'),
('263r','1.13','E X f y','E hg f y','apu'),
('263r','1.13','7 Tn Pi','7 tl Pi','com'),
('263v','4.3','f T w PiG q n','f Eb w PiG G n','tro1+tro2'),
('263v','4.9','f q b Xo','f G Xo','vil'),
('263v','4.9','psi Xo E3 # L','psi Xo E # L','ala')]
out={}
for face in ('263r','263v'):
    L=open(P('base_f%s.txt'%face),encoding='utf-8').read().split('\n')
    for f,l,a,b,k in C:
        if f!=face: continue
        i=[n for n,x in enumerate(L) if x.startswith(l+'|')]
        assert len(i)==1 and L[i[0]].count(a)==1,(l,a,L[i[0]] if i else None)
        L[i[0]]=L[i[0]].replace(a,b)
    open(P('reread_f%s.txt'%face),'w',encoding='utf-8').write('\n'.join(L))
with open(P('corrections_263.tsv'),'w') as f:
    f.write('face\tline\tbase\treread\tblind_keys\n')
    for c in C: f.write('\t'.join(c)+'\n')
# verification des mots comptes
d=json.load(open(P('work/key_print.json')));key=d.get('key',d)
def dec(t):
    if t.startswith('#') and t[1:].rstrip('?').isdigit(): return ' '
    if t=='.': return ''
    if t.startswith(':'): return 'm'
    t=t.rstrip('?').split('/')[0]
    return key.get(t,'_').replace('y','i')
def norm(s):
    s=unicodedata.normalize('NFD',s.lower());s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub('[^a-z_]','',s.replace('j','i').replace('v','u').replace('y','i'))
mots=list(csv.DictReader(open(P('MOTS.tsv')),delimiter='\t'))
for face in ('263r','263v'):
    s=''
    for line in open(P('reread_f%s.txt'%face),encoding='utf-8').read().split('\n'):
        seg=line.split('|')[1:]
        for k,x in enumerate(seg):
            if k%2==1: s+=''.join(dec(t) for t in x.split('[')[0].split())
    print('#',face,s);pos=0
    for m in mots:
        if m['face']!=face or m['statut'].startswith('H'): continue
        w=norm(m['mot']);i=s.replace(' ','').find(w,pos);flat=s.replace(' ','')
        if i<0 or i>pos+60: print('ABSENT',face,m['n'],m['mot'],'apres ...',flat[max(0,pos-15):pos+30])
        else:
            if i-pos>0 and '-v' in sys.argv: print('  saut',repr(flat[pos:i]),'avant',m['mot'])
            pos=i+len(w)

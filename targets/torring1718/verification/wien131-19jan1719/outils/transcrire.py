# transcription publiee : copie w2, X (signe en deux traits) rendu 8, trois retouches du clair vues sur l'image ; desaccords de nombres entre copies signales
import re,sys,io,contextlib,os,importlib.util
sp=importlib.util.spec_from_file_location('d',os.path.join(os.path.dirname(os.path.abspath(__file__)),'decode.py')); d=importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(d)
bad={}
for i,(r,x) in enumerate(d.nb):
    if i not in d.ok: bad.setdefault(r,[]).append(x)
fix=[('018R.3','{je reçus}','{je recevrai}'),('022R.14',"s'entretenir","s'entretenoit"),('022R.16','entierement','extremement')]
print('# BayHStA, Gesandtschaft Wien 131, images 018 right to 024 right: minute to the Elector, 19 January 1719. Second of two blind copies; { } = clear words of the sheet; barre = struck out.')
print('# The two-stroke sign ("open 8", see NOTES.md) is given as 8. Remarks after # : 1 copy = the other copy has this number otherwise or doubtful.')
for l in open(sys.argv[3],encoding='utf-8'):
    m=re.match(r'(\d{3}[LR]\.\w+): ?(.*)',l)
    if not m or m[1].startswith('025'): continue
    t=re.sub(r'\s# .*','',m[2]); r=m[1]
    for a,x,y in fix:
        if a==r: assert x in t,a; t=t.replace(x,y)
    t=''.join(p if p.startswith('{') else p.replace('X','8') for p in re.split(r'(\{[^}]*\})',t))
    n=[]
    if r in bad: n.append('1 copy: '+' '.join(bad[r]))
    if r in [f[0] for f in fix]: n.append('clear word settled on the image')
    print(f'{r}: {t}'+(' # '+'; '.join(n) if n else ''))

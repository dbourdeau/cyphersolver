# DIAGNOSTIC POST-HOC, sans valeur de test
import sys,runpy,re,difflib
d=sys.argv[1]; m=runpy.run_path(d+'/protocole/mesure2.py',run_name='x')
L=[l.strip() for l in open(d+'/aveugle2/TRANSCRIPTION-C.txt') if re.match(r'F\d+\.\d',l)]
ref=m['N'](open(d+'/aveugle3/CLAIR-D.txt').read())
print(ref[:200]); print(''.join(c for c,_ in m['seq'](L,m['KEY']))[:200])
for sel in ('F1','F2','F3'):
    X=[l for l in L if l.startswith(sel)]; o=m['seq'](X,m['KEY'])
    s=''.join(c for c,_ in o); print(sel,'lettres chiffre',sum(f for _,f in o),'score local %.3f'%m['score'](o,ref))
# part des lettres chiffrées prises dans des blocs communs >=4 lettres (difflib)
o=m['seq'](L,m['KEY']); s=''.join(c for c,_ in o); ok=0
for b in difflib.SequenceMatcher(None,s,ref,autojunk=False).get_matching_blocks():
    if b.size>=4: ok+=sum(f for _,f in o[b.a:b.a+b.size])
print('blocs>=4 : %.3f'%(ok/sum(f for _,f in o)))

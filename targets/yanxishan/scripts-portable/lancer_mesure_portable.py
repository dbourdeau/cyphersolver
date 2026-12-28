# Portable copy of lancer_mesure.py (paths only; see README.md). Run from anywhere:
#   python3 -I -B lancer_mesure_portable.py
# Replays the fourth pass of the test on 0478-062 (criterion unchanged) on the consensus tables.
import hashlib,os,sys,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); Y=os.path.join(HERE,'..')
sha=lambda b: hashlib.sha256(b).hexdigest()
def norm(path,line2):   # the copy with its path line put back to a fixed marker, as hashed from the original
    L=open(path,encoding='utf-8').read().split('\n'); L[1]=line2; return sha('\n'.join(L).encode('utf-8'))
# 1. criterion: same hash as in the original launcher
assert sha(open(os.path.join(Y,'criterion-frozen','CRITERION.md'),'rb').read())=='e6ca43ea45a205bbc14e5bc1bfd57acd9661c0359cfb8de16dfe68c3b5f1ffc8'
# 2. the original launcher asserted SHA-256 5aff26ac...(mesure.py) ; here the copies are compared with the originals
#    after replacing their one path line by a marker (hash computed on the original with the same replacement)
assert norm(os.path.join(HERE,'mesure_portable.py'),"W='@W@'")=='2a97729efdb6bdd4f3a2fd58a9524b6abc4007be84663933980b2f5a82c55239'
assert norm(os.path.join(HERE,'ctc_portable.py'),"H='@H@'")=='c6e8b527fb178b6a09f6efb6badc423a2433e45ac9e4be9c1c58a8ac75ac3e8c'
# 3. the inputs are the files hashed before the test (consensus-frozen/GEL-AVANT-MESURE.sha256); ctc.py lines are not used
for l in open(os.path.join(Y,'consensus-frozen','GEL-AVANT-MESURE.sha256'),encoding='utf-8'):
    h,_,p=l.rstrip('\n').partition('  ')
    if p.startswith('mesure-n1') and not p.endswith('ctc.py'):
        assert sha(open(os.path.join(HERE,'inputs',p),'rb').read())==h,p
# public-code tables: targets/sunyatsen/tw.csv and cn.csv (same SHA-256 as in criterion-frozen/GEL.sha256)
S=importlib.util.spec_from_file_location('ctc',os.path.join(HERE,'ctc_portable.py')); m=importlib.util.module_from_spec(S); S.loader.exec_module(m); sys.modules['ctc']=m
s=open(os.path.join(HERE,'mesure_portable.py'),encoding='utf-8').read()
print('QUATRIEME PASSE, apres la seconde lecture, critere inchange (28/12/2026)')
for d,t in(('mesure-n1','NIVEAU 1 SEUL'),('mesure-n1n2','NIVEAUX 1 + 2 (groupes complets)')):
    print('\n==',t); sys.argv=['mesure.py',os.path.join(HERE,'inputs',d)]
    exec(compile(s,d,'exec'),{'__name__':'mesure'})

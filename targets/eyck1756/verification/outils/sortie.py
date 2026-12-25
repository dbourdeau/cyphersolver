# transcription/ et decryption/ d'apres n1 et n2 : nombre commun, sinon « ? » aux chiffres differents
import sys,os,subprocess,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
A,B=dict(nombres(sys.argv[1])),dict(nombres(sys.argv[2])); titre=sys.argv[3]
o=[f'# BayHStA, {titre}. Two blind copies; ? = figure not settled or read differently. Words in clear are left out.']
for r in A:
    if not any(r.split('.')[0]==p for p in sys.argv[4:]): continue
    a,b=A[r],B[r]
    if len(a)!=len(b): a=b
    o+=['# '+r.split('_')[1],' '.join(''.join(x if x==y else '?' for x,y in zip(p,q)) for p,q in zip(a,b))]
print('\n'.join(o))

"""python3 -I -B measure.py DIR QUIJOTE explore|heldout  (seed 20261225, 200 controls per family)"""
import sys,json,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from core2 import *
D,Q,W=sys.argv[1:4]; R=rows2(D+'/transcription_frozen.txt'); R=R[:15] if W=='explore' else R[15:]
r=test(R,load(D+'/key_frozen.tsv'),LM(Q)); r['lines']=len(R)
ok=r['valued']/r['signs']>=.8 and r['C']['above']==0==r['V']['above'] and r['C']['z']>=4 and r['V']['gap']>=.30
r['PASS']=ok; print(json.dumps(r,indent=1))

# S2-BC decode v1.0: one pass, frozen key v1.0, frozen transcription v1.0. python3 -I decode_v1.0.py KEY [rec ...]
import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common2 import words_of,TRAIN,HELD
K=json.load(open(sys.argv[1],encoding='utf-8')); key=K['values']; marks=K['marks']
def units(rec,skip_damaged=True):
    """-> list of words; word = list of (group, value or None); marks returned as ('d!',mark)"""
    out=[]
    for w in words_of(rec,skip_damaged):
        out.append([(g,(marks.get(g) if '!' in g else key.get(g))) for g in w])
    return out
def show(w): return ''.join((v if v is not None else '<'+g+'>') if '!' not in g else (' '+(v or '<'+g+'>')+' ') for g,v in w)
if __name__=='__main__':
    recs=sys.argv[2:] or HELD
    for r in recs:
        U=units(r,skip_damaged=False); n=sum(1 for w in U for g,v in w if '!' not in g); k=sum(1 for w in U for g,v in w if '!' not in g and v is not None)
        print('== %s  units=%d in_key=%d not_in_key=%d lone_marks=%d'%(r,n,k,n-k,sum(1 for w in U for g,v in w if '!' in g)))
        for i,w in enumerate(U): print('%d:%s'%(i,show(w)),end='  ')
        print('\n')

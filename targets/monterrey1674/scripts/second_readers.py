"""Run from the target folder: python3 -I scripts/second_readers.py
Agreement of the second blind readers with the first: 8 Apr clear (heldout_H3 vs h2/R_B), 23 Sep copy 2 cipher (bare_R3 vs h2/R_A)."""
import re, difflib, sys
sys.path.insert(0, 'verification')
from consensus2 import cmpk
def clear_words(p):
    w=[]
    for l in open(p,encoding='utf-8'):
        q=l.rstrip('\n').split('\t')
        if len(q)<4 or not re.fullmatch(r'\d+',q[2]): continue
        w+= [re.sub(r'[^a-zñç]','',re.sub(r'\[[^\]]*\]','',x.lower())) for x in q[3].split()]
    return [x for x in w if x]
def cipher(p):
    t=[]
    for l in open(p,encoding='utf-8'):
        q=l.rstrip('\n').split('\t')
        if len(q)<4 or not re.search(r'\d',q[2] or ''): continue
        t+=[cmpk(x) for x in re.findall(r'\{[^}]*\}|\S+',q[3]) if not x.startswith('{') and x not in ('.',',','=','-') and not x.startswith('\\')]
    return t
def rep(name,a,b):
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False); m=sum(x.size for x in sm.get_matching_blocks())
    print(f'{name}: first {len(a)}, second {len(b)}, identical aligned {m} ({m/max(len(a),len(b)):.3f})')
    return sm
rep('8 Apr clear copy, words (H3 vs R_B)', clear_words('transcription/raw/0408_clear_H3.tsv'), clear_words('transcription/raw/0408_clear_RB.tsv'))
a=cipher('transcription/raw/0923_266R_R3.tsv'); b=cipher('transcription/raw/0923_266R_RA.tsv')
sm=rep('23 Sep copy 2 cipher groups (bare_R3 vs R_A)',a,b)
sm2=rep('  same, ignoring strikes',[x.lstrip('~') for x in a],[x.lstrip('~') for x in b])

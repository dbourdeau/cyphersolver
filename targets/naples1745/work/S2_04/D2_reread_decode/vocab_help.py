# vocab_help.py KEY TRANSCRIPTION -> per record: fully-in-key decoded words NOT found in the Italian corpus vocabulary (u/v folded), for the reader to judge by eye.
# A helper only: it changes no figure by itself. Words in the vocabulary are taken as S; the rest are judged by eye and listed in score_v1.0.py.
from pathlib import Path
_HERE = Path(__file__).resolve().parent
import sys,re,importlib.util,collections
import os
spec=importlib.util.spec_from_file_location('d',os.environ.get('DEC','decode_v1.0.py')); d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
def fold(s): return s.lower().replace('v','u').replace('j','i')
V=set()
for f in ('it-nunziature.txt','it-renaissance.txt'):
    for w in re.findall(r"[a-zàèéìòù]+",open(str(_HERE.parents[4]/'lang'/'corpora'/f),encoding='utf-8',errors='ignore').read().lower()):
        V.add(fold(w.translate(str.maketrans('àèéìòù','aeeiou'))))
def invocab(s): return fold(s.replace('?','')) in V
if __name__=='__main__':
    print('vocab',len(V))
    for h,u in d.parse(sys.argv[2]):
        c=collections.Counter()
        for x in d.words(u):
            if x[0]!='w': continue
            if all(k[1] in d.key for k in x[1]):
                s=d.dec(x[1])
                if not invocab(s): c[s]+=1
        print(h[1:6],' '.join('%s%s'%(w,'' if n==1 else 'x%d'%n) for w,n in sorted(c.items())))

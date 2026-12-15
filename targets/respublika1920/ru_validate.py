"""Use Cyphersolver's whole-text validation with the Stomoniakov Russian sample.
Run in the Cyphersolver root. Adapted from the Rewolucja / NATISK validation."""
import gzip,json,re,subprocess,sys
from pathlib import Path
sys.path[:0]=['docs','.']
import _validate as v
from lang import lm
abc='абвгдежзиклмнопрстуфхцчшщьыюяэ'
def normalize(s):
    return re.sub('[^'+abc+']','',s.lower().replace('ё','е').replace('й','и').replace('ъ','ь'))
file='targets/stomoniakov1921/ru_wiki_corpus.txt.gz'
data=Path(file).read_bytes() if Path(file).exists() else subprocess.check_output(['git','show','HEAD:'+file])
model=lm.DenseLM.build(normalize(gzip.decompress(data).decode('utf8')),4,abc)
class Russian(v.Scorer):
    def __init__(self,model_id,norm=None):
        assert model_id=='ru-caw'
        self.model_id=model_id
        self.m=model
    def enc(self,value):
        return self.m.encode(normalize(value))
v.Scorer=Russian
def refits():
    # Supplement only. Do not change the validator's minimum length or its verdict.
    import random
    _, tokens, values = v.read_pairs(Path(__file__).with_name('validation.tsv'))
    known = {t:c for t,c in zip(tokens,values) if c!='?'}
    types = sorted(known)
    sc = Russian('ru-caw')
    inv = [sc.enc(known[t]) for t in types]
    idx = {t:i for i,t in enumerate(types)}
    seq = [idx.get(t,-1) for t in tokens]
    seq = [x for i,x in enumerate(seq) if x>=0 or not i or seq[i-1]>=0]
    actual, letters = sc.per_char([inv[x] if x>=0 else None for x in seq])
    rng = random.Random(20261214)
    given = list(range(len(types)))
    nb = v.neighbours(inv)
    fits = []
    for _ in range(6):
        order = [x for x in seq if x>=0]
        rng.shuffle(order)
        draw = iter(order)
        shuffled = [next(draw) if x>=0 else -1 for x in seq]
        starts = [given[:], rng.sample(given,len(given))]
        fits.append(max(v.anneal(sc,shuffled,inv,k,v.effort(len(types),False),rng,nb=nb)[0] for k in starts))
    return dict(scored_letters=letters,actual=round(actual,3),supplementary_refits=[round(x,3) for x in fits])

result=refits() if '--refit' in sys.argv else v.validate('respublika1920',seed=1,control='--control' in sys.argv)
print(json.dumps(result,ensure_ascii=False,indent=2))

"""Run Cyphersolver's complete _validate test with a Cyrillic DenseLM. No changes to its tests or thresholds."""
from pathlib import Path
import gzip, json, re, sys, hashlib
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1]/'docs'))
import _validate as v
from lang import lm

corpus = (here.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz').read_bytes()
def russian(s):
    return re.sub('[^а-я]', '', s.lower().replace('ё','е'))
class Russian(v.Scorer):
    def __init__(self, model_id, norm=None):
        self.model_id = model_id
        self.m = lm.DenseLM.build(russian(gzip.decompress(corpus).decode('utf-8')), v.ORDER,
                                  'абвгдежзийклмнопрстуфхцчшщъыьэюя')
    def enc(self, value):
        return self.m.encode(russian(value))

if __name__=='__main__':
    print('tttzqw / Gemini 4 Carbon, stomoniakov1921/ru_wiki_corpus.txt.gz',hashlib.sha256(corpus).hexdigest())
    # The stock registry has no Russian alphabet. Supply only its language interface.
    v.Scorer = Russian
    v.default_model = lambda lang, year: 'ru-stomoniakov1921'
    pairs = here/'three.tsv' if '--three' in sys.argv else None
    result = v.validate(here.name,pairs=pairs,control='--control' in sys.argv)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if '--write' in sys.argv and '--control' not in sys.argv and pairs is None:
        v.record(here.name, result)
        profile = here/'profile.json'
        data = json.loads(profile.read_text(encoding='utf-8'))
        profile.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    if '--control' in sys.argv:
        if result['verdict']=='pass': raise SystemExit('Negative control passed unexpectedly')
    elif result['verdict']!='pass': raise SystemExit(1)

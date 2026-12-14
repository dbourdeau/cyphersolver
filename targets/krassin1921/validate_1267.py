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
result=v.validate('krassin1921',pairs=Path(__file__).with_name('validation_1267.tsv'),seed=1)
print({k:result[k] for k in ('tokens','letters','verdict')})

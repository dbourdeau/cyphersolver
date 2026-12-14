"""Recreate the exploratory fits. Give the diary archive, compiled solver, and an empty output location."""
from pathlib import Path
from zipfile import ZipFile
from concurrent.futures import ThreadPoolExecutor
import random, re, sys, subprocess, unicodedata, hashlib
HERE=Path(__file__).resolve().parent
def fold(s):
    s=s.lower().replace('æ','ä').replace('ö','|').replace('ø','|').replace('å','{').replace('ä','}').replace('ß','ss')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
    return re.sub('[^a-z{|}]+',' ',s).strip()

def main():
    archive,solver,folder=(Path(x).resolve() for x in sys.argv[1:])
    folder.mkdir(parents=True,exist_ok=True)
    with ZipFile(archive) as z:
        corpus=fold(' '.join(z.read(n).decode('utf8',errors='replace') for n in z.namelist() if 'Benedictsson' in n))
    model=folder/'training.txt'
    model.write_text(corpus)
    print('Training SHA256',hashlib.sha256(model.read_bytes()).hexdigest())
    t=fold((HERE/'first.txt').read_text(encoding='utf8'))
    def run(i):
        r=random.Random(18871802+i)
        l=[c for c in t if c!=' ']
        r.shuffle(l)
        x=''.join(l.pop() if c!=' ' else c for c in t) if i else t
        result=subprocess.check_output([str(solver),str(model),'64'],input=x+'\n',text=True)
        return str(i)+'\t'+result
    with ThreadPoolExecutor(max_workers=4) as pool:
        result=''.join(pool.map(run,range(100)))
    (folder/'trials.tsv').write_text(result)
    scores=[float(l.split()[1]) for l in result.splitlines()]
    print('Observed and strongest shuffle',scores[0],max(scores[1:]))
    print('Same bytes as saved run',result==(HERE/'trials.tsv').read_text())
if __name__=='__main__':main()

import random, re, runpy, unicodedata
from pathlib import Path

folder = Path(__file__).resolve().parent
key = runpy.run_path(str(folder/'TABLE_FROZEN.txt'))['TABLE']
rows = [list(map(int,row.split())) for row in (folder/'ACTIVE.txt').read_text().splitlines()]
french = (folder/'FRENCH_CONTROL.txt').read_text()
french = re.sub(r'\[.*?\]', '', french)
french = re.sub('[^a-z]', '', unicodedata.normalize('NFKD', french.lower()))
trigrams=lambda s:[s[i:i+3] for i in range(len(s)-2)]
reference = set(trigrams(french))
def read(table):
    return ''.join(table[x] for row in rows for x in row)
def hits(s):
    windows=trigrams(s)
    return sum(x in reference for x in windows)/len(windows)
plain=read(key)
rng=random.Random(1341717)
controls=[]
for i in range(1000):
    labels=list(key.values())
    rng.shuffle(labels)
    controls.append(hits(read(dict(zip(key,labels)))))
assert len(plain) == 54 and plain.endswith('linstrdanslesmaisons')
assert hits(plain)>=0.2 and hits(plain)>max(controls)
print(' '.join(''.join(key[x] for x in row) for row in rows))
print(f'{len(plain)} digit groups. French trigram fraction {hits(plain):.4f}. Best of 1000 shuffled tables {max(controls):.4f}. Pass: {hits(plain)>=0.2 and hits(plain)>max(controls)}.')

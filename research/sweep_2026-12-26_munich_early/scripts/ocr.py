import sys,re,html
from mdz import get
sys.stdout.reconfigure(encoding='utf-8')
v=int(sys.argv[1])
for p in sys.argv[2:]:
    f=f'cs/ocr_{v}_{p}.html'
    if get(f'https://api.digitale-sammlungen.de/ocr/bsb{v:08d}/{p}',f): print(f'--- {v} p.{p}\n',re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',open(f,encoding='utf8').read()))),flush=True)

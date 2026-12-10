import csv,re,os
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sunyatsen')
tw={r['code']:r['character'] for r in csv.DictReader(open(os.path.join(H,'tw.csv'),encoding='utf-8'))}
cn={r['code']:r['character'] for r in csv.DictReader(open(os.path.join(H,'cn.csv'),encoding='utf-8'))}
def ch(x): return tw.get(x,cn.get(x,'□'))
def groups():
    t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'transcription.txt'),encoding='utf8').read()
    t=re.sub(r'\[.*?\]','',t); out=[]
    for line in t.splitlines():
        if line.startswith('#'):continue
        out+=re.findall(r'\b[\d?]{4}\b',line)
    return out

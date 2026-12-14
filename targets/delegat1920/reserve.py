"""Contributor's original portions. Tests the two fixed versions of one table."""
import csv, gzip, hashlib, re
from replay import D, read, records, run, main, auto, string
corpus=gzip.decompress((D.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz').read_bytes())
assert hashlib.sha256(corpus).hexdigest()=='6eb50ffca5338956769716719f87ed0cdd0297298ee50953a905aa0dab162c9d'
text=re.sub('[^а-я]','',corpus.decode('utf-8').lower().replace('ё','е').replace('ъ','ь').replace('й','и'))
grams={text[i:i+4] for i in range(len(text)-3)}
def hits(s):return sum(s[i:i+4] in grams for i in range(len(s)-3))
def size(ws):return len(ws),sum(len(w)>=3 for w in ws)
words=list(csv.DictReader(read('words.tsv').splitlines(),delimiter='\t'))
def literal(n):return [w['output_without_nulls'] for w in words if w['wire']==n and w['status']=='literal']
raw=[]; curated=[]
for n,m in [('10643','или четвертое части и линии считаем что'),('U222','орган рабочие протест и')]:
    a=records(n)
    scores=[]
    for off in ([444] if n=='10643' else range(0,1000,111)):
        ps=run(n,a['reserve'],'reserve',off)
        scores.append((hits(string(ps)),hits(string(ps,auto)),off))
    print(n,'curated hits, automatic hits, offset',scores)
    assert max(scores)==((111,108,444) if n=='10643' else (120,111,666))
    ps=run(n,a['reserve'],'reserve')
    for k,ws in [(main,literal(n)[-11:] if n=='10643' else literal(n)),(auto,m.split())]:
        s=string(ps,k)
        pos=0
        for w in ws:pos=s.index(w,pos)+len(w)
        print(n,'curated' if k==main else 'automatic',size(ws),' '.join(ws))
        (curated if k==main else raw).extend(ws)
fit=literal('10643')[:18]+literal('U247')+literal('U136')
print('fit, reserve, automatic reserve, total',size(fit),size(curated),size(raw),size(fit+curated))
assert [size(w) for w in [fit,curated,raw,fit+curated]]==[(31,23),(24,22),(11,9),(55,45)]

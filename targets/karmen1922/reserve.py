"""Apply all 398 training refits unchanged to each Karmen test."""
import csv, gzip, hashlib, re
from replay import D, read, records, run, main, auto, string
corpus=gzip.decompress((D.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz').read_bytes())
assert hashlib.sha256(corpus).hexdigest()=='6eb50ffca5338956769716719f87ed0cdd0297298ee50953a905aa0dab162c9d'
text=re.sub('[^а-я]','',corpus.decode('utf-8').lower().replace('ё','е').replace('ъ','ь').replace('й','и'))
from collections import Counter
from math import log
from replay import edition
counts=Counter(text[i:i+4] for i in range(len(text)-3))
keys=[r['key'] for r in csv.DictReader(read('refits.tsv').splitlines(),delimiter='\t')]
assert len(keys)==399 and keys[0][1:]==''.join(main.values())
def windows(ps):
    values=[int(p) if p in main else 0 for p in ps]
    return [values[i:i+4] for i in range(len(ps)-3) if 0 not in values[i:i+4]]
def score(ws,k):
    c=[counts[''.join(k[i] for i in w)] for w in ws]
    return sum(log(v+.2) for v in c)/len(c),sum(bool(v) for v in c)
train=[w for n in ('142','196','170') for w in windows(run(n,records(n)['train'],'train'))]
assert len(train)==237
for n,r in [('334','reserve'),('329','reserve'),('329','second'),('329','edition'),
            ('248','transfer'),('248','copy'),('233','transfer'),('233','copy'),('233','edition')]:
    a=records(n)
    ps=edition(n,a) if r=='edition' else run(n,a[r],r)
    ww=windows(ps)
    for label,ws in [('all',ww),('new',[w for w in ww if w not in train])]:
        val,hit=score(ws,keys[0])
        maxima=[max(score(ws,k)[0] for k in block) for block in [keys[1:200],keys[200:]]]
        print(n,r,label,f'{hit}/{len(ws)} {val:.5f} maxima {maxima[0]:.5f} {maxima[1]:.5f}')
        assert max(maxima)<val
words=list(csv.DictReader(read('words.tsv').splitlines(),delimiter='\t'))
def literal(n):return [r['output_without_nulls'] for r in words if r['wire']==n and r['status']=='literal']
def size(ws):return len(ws),sum(len(w)>=3 for w in ws)
fit=literal('142')+literal('196')+literal('170')
original=literal('334')+literal('329')[:3]
added=literal('329')[3:]
extra=literal('248')+literal('233')
assert 'говорите' not in fit and added==['снятия','вместе']
assert all(w in string(run('329',records('329')['reserve'],'reserve')) for w in literal('329')[:3])
assert all(w in string(run('329',records('329')['second'],'second')) for w in added)
assert all(w in string(run('248',records('248')['transfer'],'transfer')) for w in ('возможности','жду','по'))
for ws in [fit,original,added,extra]:print(size(ws),' '.join(ws))
assert [size(ws) for ws in (fit,original,added,extra)]==[(24,18),(11,9),(2,2),(7,5)]
print('locked',size(fit+original),'collated',size(fit+original+added),'all',size(fit+original+added+extra))

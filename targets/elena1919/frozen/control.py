"""One predeclared lookup. No shifts, padding, key fitting, dictionary completion or editorial repairs."""
import csv, gzip, hashlib, math, random, re, sys
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parent
table={r['pair']:r['value'] for r in csv.DictReader((base/'KEY.tsv').open(encoding='utf8'),delimiter='\t')}
assert sorted(map(int,table))==list(range(100))
digits=dict(zip('ИФЮАЗОСШБН','1234567890'))
def runs(s):
    # Join only numerical spans. Brackets around tentative digits retain the digit.
    return re.findall('[0-9]+',re.sub(r'[\[\]/\s]','',s.replace('[cut]','')))
def part(is974,reserve):
    branch='974-' if is974 else ''
    f=base/(branch+('check' if is974 else 'test')+'.txt' if reserve else branch+'train.txt')
    s=f.read_text(encoding='utf8')
    t=runs(s)
    if reserve and not is974:
        left=runs((base/'train.txt').read_text(encoding='utf8'))[-1]
        if len(left)%2: t[0]=left[-1]+t[0]
    return [re.findall('..|.$',v) for v in t]
def clean(s):
    return re.findall('[а-я]+',s.lower().translate(str.maketrans('йёъ','иеь')).replace('\u0301',''))
def words(key,rows):
    return [w for row in rows for w in clean(''.join(key.get(c,'?') if len(key.get(c,'?'))<=2 else '_' for c in row))]
def corpus():
    p=base.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz'
    if not p.is_file():
        p=base.parents[3]/'data/099/soviet1919_23/corp/ru_wiki_corpus.txt.gz'
    b=gzip.decompress(p.read_bytes())
    assert hashlib.sha256(b.replace(b'\r',b'')).hexdigest()=='6eb50ffca5338956769716719f87ed0cdd0297298ee50953a905aa0dab162c9d'
    return clean(b.decode())
def model():
    lex=corpus()
    gram=Counter()
    prefix=Counter()
    for w in lex:
        s='^^'+w+'$'
        for i in range(2,len(s)):
            gram[s[i-2:i+1]]+=1
            prefix[s[i-2:i]]+=1
    a={s:math.log(v+0.2) for s,v in gram.items()}
    b={s:math.log(v+6.6) for s,v in prefix.items()}
    def score(w):
        t='^^'+w+'$'
        return sum(a.get(t[i-2:i+1],-1.6094379124341003)-b.get(t[i-2:i],1.8870696490323797) for i in range(2,len(t)))
    return set(lex),score
def run(is974,reserve,n=10000):
    rows=part(is974,reserve)
    print('974' if is974 else '370','check' if reserve else 'train')
    for row in rows:
        print(' '.join(row))
        print(''.join(table.get(c,'?') for c in row))
    vocab,score=model()
    w=words(table,rows)
    print('raw dictionary hits 3+',[t for t in w if len(t)>=3 and t in vocab])
    print('letter cells',sum(len(table.get(i,''))==1 and table[i].isalpha() for r in rows for i in r),'pairs',sum(len(i)==2 for r in rows for i in r))
    def measure(k):
        v=words(k,rows)
        return (sum(map(score,v)),sum(1 for t in v if len(t)>=3 and t in vocab))
    obs=measure(table)
    print('observed',obs)
    for restrict in [False,True]:
        rng=random.Random(19191110+int(restrict))
        pool=[k for k,v in table.items() if len(v)==1 and v.isalpha()]
        groups=[[k for k in pool if (table[k] in 'аиоуыюэяе')==q] for q in [True,False]] if restrict else [pool]
        control=[]
        for _ in range(n):
            k=table.copy()
            for group in groups:
                v=[table[c] for c in group];rng.shuffle(v);k.update(zip(group,v))
            control.append(measure(k))
        for i,label in enumerate(['trigram','lexicon']):
            col=[v[i] for v in control]
            mean=sum(col)/n
            sd=(sum((v-mean)**2 for v in col)/n)**.5
            ge=sum(v>=obs[i]-1e-9 for v in col)
            print('vowel-fixed' if restrict else 'all-letter',label,'raw %.4f mean %.4f sd %.4f at least %d/%d p+ %.7f'%(obs[i],mean,sd,ge,n,(1+ge)/(1+n)))
if __name__=='__main__':
    run('--974' in sys.argv,'--check' in sys.argv,10000)

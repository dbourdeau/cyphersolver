"""Evaluate the original copy on the reserve and its conservative extension."""
import collections, csv, gzip, hashlib, json, math, random
from pathlib import Path
import re
root=Path(__file__).resolve().parent
def split(source='TRANSCRIPTION_FROZEN.txt'):
    text=(root/source).read_text(encoding='utf-8')
    return {r.split()[0]:[re.findall(r"[a-zA-Z][_.^+:/'\"]*",w)for w in re.sub(r'\[.*?\]','',r).split()[1:] if re.search('[a-zA-Z]',w)] for r in text.splitlines() if r and r[0]!='#'}
def samples():
    return [w for k,r in split().items() if k[0] in "12" for w in r]
K={r['sign']:r['value'] for r in csv.DictReader((root/'KEY.tsv').open(encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
C={k:v for k,v in K.items() if k[0].islower()}
def atoms(token):
    extra=token[1:]
    main=token[0]
    if main=='a' and '^' in extra:
        main='a^';extra=extra.replace('^','')
    double=2 if '^' in extra or '/' in extra else 1
    return (''.join(K[t] for t in extra if t in '"+\''),main,double,
            ''.join(K[t] for t in extra if t in '._:'))
def render(word,table):
    return ''.join(l+table.get(k,'?')*n+r for l,k,n,r in word)
def triples(w):
    s='{'+w+'}'
    return zip(s,s[1:],s[2:])
def metrics(words,lex,tri):
    return (sum(w in lex for w in words),round(sum(tri.get(t,0.)for w in words for t in triples(w)),5))
def audit(rows,lex,tri):
    words=[[atoms(s) for s in w] for row in rows for w in row]
    known=[k for w in words for _,k,_,_ in w if k in C]
    base=[render(w,K) for w in words]
    already={render([atoms(s) for s in w],K) for w in samples()}
    m=metrics(base,lex,tri)
    res=dict(base=base,covered=len(known),bases=sum(map(len,words)),lexicon=[w for w in base if w in lex],
             seen=[w for w in base if w in already],new_lex=[w for w in base if w in lex and w not in already],scores=m)
    for mode in ['key','occurrences']:
        rng=random.Random(55161212)
        scores=[[],[]]
        for _ in range(10000):
            if mode=='key':
                table=dict(zip(C,rng.sample(list(C.values()),len(C))))
                proposal=[render(w,table) for w in words]
            else:
                alt=iter(rng.sample(known,len(known)))
                proposal=[''.join(l+(K[next(alt)] if k in C else '?')*n+r for l,k,n,r in w) for w in words]
            for a,b in zip(scores,metrics(proposal,lex,tri)):a.append(b)
        res[mode]=[dict(trials=len(v),mean=round(sum(v)/len(v),5),maximum=max(v),
                        ge=sum(t>=actual for t in v)) for v,actual in zip(scores,m)]
    return res
def run():
    assert hashlib.sha256((root/'TRANSCRIPTION_FROZEN.txt').read_bytes().replace(b'\r',b'')).hexdigest()=='3174ec0e4754fffaef3d7b91d30e0bda7c2eaac201fab2914f9fcc696674d014'
    lx=(root.parents[1]/'lang/lexicons/de.json.gz').read_bytes()
    lex=json.loads(gzip.decompress(lx))
    counts=collections.Counter()
    for w,n in lex.items():counts.update({t:n for t in triples(w)})
    tri={t:math.log1p(n) for t,n in counts.items()}
    lines=split()
    result=dict(lex_sha=hashlib.sha256(lx).hexdigest(),base_key=C,
                train={line:[render([atoms(s) for s in w],K)for w in words] for line,words in lines.items() if line[0] in '12'})
    for group,keys in [('reserve',['3b','3c']),('extension',['3a']),('combined',['3a','3b','3c'])]:
        result[group]=audit([lines[k] for k in keys],lex,tri)
    return result
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,indent=1))

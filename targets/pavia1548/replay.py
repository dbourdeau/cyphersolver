"""Cyphersolver continuous-text adapter. A cut is an explicit editorial decision."""
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
from random import Random
import json,re,sys,unicodedata

ROOT=Path(__file__).resolve().parent
DIVIDED=False
POLYPHONY={}
SOURCES={'key':'key.tsv','transcription':'texts/*/figures.txt','reading':'texts/*/reading_it.txt'}
def read(p):
    return p.read_text(encoding='utf-8').replace('\r','')
def digest(p):
    return sha256(p.read_bytes().replace(b'\r',b'')).hexdigest()
def key(stage):
    out={}
    for line in read(ROOT/'key.tsv').splitlines()[1:]:
        unit,value,layer,other,places=line.split('\t')
        if layer in stage and value!='?':
            out[unit]=value
    return out
def records(p):
    for row in read(p/'figures.txt').splitlines():
        name,digits,tokens=row.split('\t')
        assert ''.join(tokens.split())==digits, name
        yield name,digits,tokens.split()
def folders():
    return sorted((ROOT/'texts').glob('*'))
def render(units,k):
    return ''.join(k.get(x,'{'+x+'}') for x in units)
def mechanical():
    k=key(['A','B','C'])
    return [(p.name,[[(x,k.get(x)) for x in u] for _,_,u in records(p)]) for p in folders()]
def reading():
    return {p.name:'\n'.join(re.findall(r'⟦(.*?)⟧',read(p/'reading_it.txt'))) for p in folders()}
def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isascii() and c.isalpha()).replace('v','u').replace('j','i')
def prefix(r):
    return re.findall('[1-5].|.',r)
def pairs(p):
    k=key(['A'])
    yield '# model: it-cinquecento'
    yield '# source: texts/'+p.name+'/figures.txt and key.tsv A only'
    yield '# note: whole body, fixed prefix rule, first values, no slip-selected cuts'
    for line,r,_ in records(p):
        yield '# line '+line
        for u in prefix(r):yield u+'\t'+k.get(u,'?')
def similarity(ref):
    # Myers bit-vector distance. One reference and a fresh seed for each comparison.
    masks=defaultdict(int)
    for j,c in enumerate(ref):masks[c]|=1<<j
    top=1<<(len(ref)-1)
    def score(s):
        pos,neg,d=-1,0,len(ref)
        for c in s:
            eq=masks[c]
            v=eq|neg
            h=(((eq&pos)+pos)^pos)|eq
            a,b=neg|~(h|pos),pos&h
            d+=bool(a&top)-bool(b&top)
            a,b=(a<<1)|1,b<<1
            pos,neg=b|~(v|a),a&v
        return 1-d/max(len(ref),len(s))
    return score
def slipref(p):
    t=' '.join(x[4:] for x in read(p/'slip.txt').splitlines() if not x.startswith('#'))
    t=re.sub(r'\[del\.[^]]*\]|\[edge\]','',t)
    return norm(t)
def tests(p,n=1000):
    k=key(['A'])
    ref=slipref(p)
    rows=[prefix(r) for _,r,_ in records(p)]
    sc=similarity(ref)
    def obs(rows,k):
        return sc(''.join(k.get(u,'#') for row in rows for u in row))
    groups=defaultdict(list)
    for x in sorted(k):
        if len(x)==2:groups[x[0],len(k[x])].append(x)
    rng=Random(393)
    real=obs(rows,k)
    easy=Random(1)
    keys=sorted(k)
    kinds=[[x for x in keys if (len(k[x])==1)==single] for single in [True,False]]
    scores=[[] for _ in range(5)]
    for _ in range(n):
        q=dict(k)
        for g in groups.values():
            values=[k[x] for x in g]
            rng.shuffle(values)
            q.update(zip(g,values))
        scores[0].append(obs(rows,q))
        sh=[]
        for row in rows:
            t=list(row)
            end=[t.pop()] if t[-1] in '12345' else []
            rng.shuffle(t)
            sh.append(t+end)
        scores[1].append(obs(sh,k))
        for c,bucket in enumerate(([keys],kinds),2):
            q=dict(k)
            for g in bucket:
                values=[k[x] for x in g]
                easy.shuffle(values)
                q.update(zip(g,values))
            scores[c].append(obs(rows,q))
        figure_shuffle=[]
        for row in rows:
            digits=list(''.join(row))
            easy.shuffle(digits)
            figure_shuffle.append(prefix(''.join(digits)))
        scores[4].append(obs(figure_shuffle,k))
    return [p.name,len(ref),round(real,6),n]+[x for v in scores for x in (round(max(v),6),sum(s>=real for s in v))]
def control_text():
    lines=['body\tslip_letters\tS\tdraws_each\tR_max\tR_ge\tU_max\tU_ge\tK1_max\tK1_ge\tK2_max\tK2_ge\tF_max\tF_ge']
    for p in folders():
        if (p/'slip.txt').exists():lines.append('\t'.join(map(str,tests(p))))
    return '\n'.join(lines)+'\n'
def check():
    k=key(['A','B','C'])
    prof=json.loads(read(ROOT/'profile.json'))
    counts={t['doc']:t for t in prof['outcome']['texts']}
    assert set(counts)==set(reading())|{'122'}
    assert len(counts)==8
    total=sure=0
    for p in folders():
        doc=p.name
        dec=''.join(line+'\t'+render(u,k)+'\n' for line,_,u in records(p))
        assert dec==read(p/'decode.txt'),doc
        data=list(records(p))
        assert [r for _,r,_ in data]==[''.join(x.split()) for x in read(p/'positions.txt').splitlines()]
        assert [x[0] for x in data]==[x.split('\t')[0] for x in read(p/'witnesses.tsv').splitlines()[1:]]
        words=reading()[doc].split()
        ledger=[x.split('\t') for x in read(p/'words.tsv').splitlines()[1:]]
        assert len(words)==len(ledger)
        for word,row in zip(words,ledger):
            assert ('[' in word)==(row[-1]!='exact')
            assert word.replace('[','').replace(']','').replace('?','')==row[1].replace('[','').replace(']','')
            if row[-1]=='exact':assert int(row[2])==int(row[3])>0
        holes=sum('[' in x for x in words)
        entry=counts[doc]
        assert len(words)==entry['cipher_words'],doc
        # Clear matter on 287 uses daggers in Italian and lacunae in English.
        # Only the cipher spans have word-level hole counts in both languages.
        spans=[re.findall('⟦(.*?)⟧',read(p/('reading_'+lang+'.txt'))) for lang in ['it','en']]
        assert len(spans[0])==len(spans[1])>0
        for italian,english in zip(*spans):
            assert italian.count('[…]')==english.count('[…]'),doc
            assert italian.strip() and english.strip()
        total+=len(words);sure+=len(words)-holes
        print(doc,len(words)-holes,len(words),holes)
    assert 'g{?}\n505r.09\tia' in read(ROOT/'texts/505/decode.txt')
    assert '68\tgià\t3\t3\tpartial' in read(ROOT/'texts/505/words.tsv')
    assert (sure,total)==(1248,1602)
    import importlib.util
    for mod_name,rel_py in [('pavia_recount','recount.py'),('pavia_122','mdp426_122/decode.py')]:
        spec=importlib.util.spec_from_file_location(mod_name,ROOT/rel_py)
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        if mod_name=='pavia_recount':mod.main()
        else:
            for fn,body in mod.build().items():assert (ROOT/'mdp426_122'/fn).read_text(encoding='utf-8')==body,fn
            ok122,n122,_=mod.count('122')
            assert (ok122,n122)==(281,338)
            c122=counts['122']
            assert (c122['cipher_words'],c122['holes'],c122['read_share'])==(338,57,round(281/338,4))
            assert abs(prof['outcome']['fraction_read']-(1559+ok122)/(total+n122))<1e-6
    assert '\n'.join(pairs(ROOT/'texts'/'505'))+'\n'==read(ROOT/'validation.tsv')
    r=next(u for name,_,u in records(ROOT/'texts'/'160') if name=='160r.06')
    assert '83 33 600 82 33' in ' '.join(r)
    assert digest(ROOT/'key_A.txt')=='a3c179c88dcc56379a050c700abf4714a0249b2efeedc08148d1b5cb68106e8c'
    assert key(['A'])=={x.split()[0]:x.split()[1].split('|')[0] for x in read(ROOT/'key_A.txt').splitlines() if x and x[0].isdigit()}
    for line in read(ROOT/'SHA256SUMS.txt').splitlines():
        h,n=line.split('  ',1)
        assert digest(ROOT/n)==h,n
    if '--controls' in sys.argv:
        assert read(ROOT/'controls.tsv')==control_text()
    print('sure / all',sure,total,'verified')
if __name__=='__main__':check()

"""Verify Code 2 against every group, including the original T31 variant."""
import csv, hashlib, json, re, unicodedata
from pathlib import Path
D=Path(__file__).resolve().parent
DIVIDED,POLYPHONY=False,{}
SOURCES=dict(key='key.json',transcription='T19–T31/cipher.txt',reading='T19–T31/italian.txt')
def read(path):
    return (D/path).read_text(encoding='utf-8')
key=json.loads(read('key.json'))
words=dict(csv.reader(read('words.tsv').splitlines(),delimiter='\t'))
def rows(name,locked=False):
    txt=read(name+('/locked.txt' if locked and name=='T31' else '/cipher.txt'))
    return [[int(x) for x in row.split()] for row in txt.splitlines() if not row.startswith('#')]
def body(name,locked=False):
    xs=sum(rows(name,locked),[])
    return (42,xs[15:]) if name=='T19' else (xs[0],xs[1:])
def decode(k,x):
    if x>=300:
        return str(x),key['nomenclator'].get(str(x))
    coord=f'{(x//10-k//10)%27:02d},{(x-k)%10}'
    return coord,key['canon_grid'].get(coord)
def stream(name,locked=False):
    k,xs=body(name,locked)
    return [decode(k,x) for x in xs]
def mechanical():
    return [(n,[[ (c,v) for c,v in stream(n) ]]) for n in words]
def edition(name,lang):
    return read(f'{name}/{lang}.txt').split('⟦')[1].split('⟧')[0]
def reading():
    return {n:edition(n,'italian') for n in words}
def fold(w):
    return ''.join(c for c in unicodedata.normalize('NFD',w.lower()) if c.isascii() and c.isalnum())

if __name__=='__main__':
    assert hashlib.sha256(read('key.json').encode()).hexdigest()=='c46f7f07a89a1f5a59b425d7838774e9cd609ceb6352cb6ba4f7f0906b575841'
    assert [v for c,v in stream('T31',True)[40:45]]==['si','n','pe','u','sa']
    assert [v for c,v in stream('T31')[40:45]]==['di','s','pe','n','sa']
    assert [i for i,(a,b) in enumerate(zip(body('T31')[1],body('T31',True)[1],strict=True),1) if a!=b]==[41,42,44]
    o=json.loads(read('profile.json'))['outcome']
    target={t['doc'][0]:t for t in o['texts']}
    total=good=test=secure=mapped=groups=0
    pairs=[]
    for n,seg in words.items():
        tab=list(csv.reader(read(n+'/decryption.tsv').splitlines(),delimiter='\t'))[1:]
        flat=[(i,x) for i,row in enumerate(rows(n),1) for x in row]
        assert [(int(r[0]),int(r[2])) for r in tab]==flat
        assert [int(r[1]) for r in tab]==list(range(1,len(tab)+1))
        start=15 if n=='T19' else 1
        assert [r[-1] for r in tab[:start]]==['—']*start
        content=''
        for (c,v),row in zip(stream(n),tab[start:],strict=True):
            assert row[3:]==[c,v or '['+c+']']
            if v not in ('.',',',';',chr(96)):content+=row[4]
            pairs.append(c+'\t'+('?' if v is None else v if any(ch.isalpha() for ch in v) else '-'))
        pairs.append('boundary\t?')
        assert content==seg.replace('?','').replace(' ',''),n
        w=seg.split()
        it=edition(n,'italian').split()
        assert len(it)==len(w),n
        for a,b in zip(w,it):
            assert a.startswith('?')==b.startswith('[') and (a.startswith('?') or fold(a)==fold(b)),(n,a,b)
        holes=sum(x.startswith('?') for x in w)
        assert edition(n,'english').count('[')==holes,n
        entry=target[n]
        assert (len(w),holes)==(entry['cipher_words'],entry['holes'])
        assert abs(1-holes/len(w)-entry['read_share'])<1e-6
        total+=len(w)
        good+=len(w)-holes
        if n in key['heldout_untouched']:
            test+=len(w)
            secure+=len(w)-holes
            mapped+=sum(v is not None for _,v in stream(n,True))
            groups+=len(stream(n,True))
        print(n,len(w)-holes,len(w),holes)
    assert pairs[:-1]==[r for r in read('validation.tsv').splitlines() if not r.startswith('#')]
    assert (good,total,secure,test,mapped,groups)==(246,317,58,81,198,210)
    assert abs(o['fraction_read']-good/total)<1e-6
    print('Locked:',good-1,total,secure-1,test,'mapped',mapped,groups)
    print('With the three later scan changes:',good,total,secure,test)

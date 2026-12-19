"""Audit the I at phase 8 and search for temporary key displacements without changing ink."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import re
import sys
from hashlib import sha256

from lee import apply, KEY
from further import records
from winter import STEWART, STEWART_PT
from audit import COMPLETE, RALLY

BASE = Path(__file__).parent
MARCH = 'GBQQP ABCT OIM IHGCQW QFFBCM ECKMQGNM NYK GHDXFF XDOPWOFMFR UP WDWNXOGKCZ SW WXCNB GHVHTQ AVP'
MARCH_PT = 'ENEMY WILL NOT ATTACK MOBILE DIRECTLY BUT COMPEL EVACUATION BY OCCUPATION OF SELMA MONTGO MRY'
APRIL = 'USZHZRZ NKW CCU OZH JXHIFM ZKWA UGFQ XISHGA BHW AHBTSE QLWM SM NIOMR VP HTMJ HBLMDNBWB'
APRIL_PT = 'SENDING TRO OPS AND STORES FROM HERE TROOPS AND STORES MUST BE MOVED IN THIS DIRECTION'
MAURY = 'VEASGW LYWVEW VCG DS EIEX MF LFGH XCYKG MRU THIBJLG WT GJS EX FVWJ JMNH'
MAURY_PT = 'TROOPS SHOULD NOT BE SENT TO DEMO POLIS AND PORTION OF THE ST ORES ALSO'


def lexicon(folder):
    words = Counter()
    for line in (BASE/'ranking.sha256').read_text().splitlines():
        digest,name = line.split()
        path = folder / name
        if not path.exists():
            path = folder / ('warofrebellion'+name[2:8]+'rootrich_djvu.txt')
        raw = path.read_bytes()
        assert sha256(raw).hexdigest()==digest
        s = re.sub(r'-\s+(?=[a-z])','',raw.decode())
        words.update(w.replace('-','').upper() for w in re.findall('[a-zA-Z]+(?:-[a-zA-Z]+)*',s))
    return words


def candidates(ct,start,key,offsets):
    yield apply(ct,key,start), (0,0,0)
    for d in offsets:
        normal = apply(ct,key,start)
        shifted = apply(ct,key,start+d)
        for a in range(len(ct)):
            for b in range(a+1,len(ct)+1):
                yield normal[:a]+shifted[a:b]+normal[b:], (d,a+1,b)


def search(ct,start,key,words):
    print(ct,start,apply(ct,key,start),'direct count',words[apply(ct,key,start)])
    for size in (1,7):
        trials = list(candidates(ct,start,key,[d for d in range(-size,size+1) if d]))
        hits = defaultdict(list)
        for w,trial in trials:
            if words[w]:
                hits[w].append(trial)
        print('Range',size,'trials',len(trials),'distinct',len(set(w for w,_ in trials)),
              'hits',[(w,words[w],h[:3]) for w,h in sorted(hits.items())])


def compare(name,c,p):
    start = 0
    print(name)
    x,y = c.split(),p.split()
    assert list(map(len,x))==list(map(len,y))
    for g,(ct,word) in enumerate(zip(x,y),1):
        if name=='April' and g==2:
            start+=3
        model = apply('A'*len(ct),KEY,start,1)
        implied = apply(ct,word)
        bad = [j for j,(u,v) in enumerate(zip(model,implied)) if u!=v]
        print(g,start,ct,apply(ct,KEY,start),word,model,implied,[j+1 for j in bad])
        if bad:
            print('One contiguous excursion', [trial for w,trial in candidates(ct,start,KEY,
                  [d for d in range(-7,8) if d]) if w==word])
        start+=len(ct)


def archive():
    for f in ('nov9_alignment.tsv','nov1_alignment.tsv','continuation_alignment.tsv','alignment.tsv'):
        d=Counter()
        with (BASE.parent/f).open() as h:
            table=csv.reader(h,delimiter='\t')
            next(table)
            for r in table:
                if f=='alignment.tsv':
                    doc,raw,corrected,plain=r[:4]
                    i=d[doc]
                    d[doc]+=len(corrected)
                    plain=re.sub('[^A-Z]','',plain.upper())
                elif f.startswith('c'):
                    doc,_,i,raw,_,corrected,plain=r[:7]
                else:
                    doc,_,i,raw,_,plain,corrected=r[:7]
                if doc in ('v10-0054','v10-0056','v196-0053-dw','v196-0031-wirt',
                           'v196-0055-dw','v196-0055-wirt','v10-0049','v196-0071-surget'):
                    continue
                if apply(corrected,KEY,int(i))!=plain or len(raw)!=len(plain):
                    print('Exclude',doc,i,raw,plain)
                    continue
                yield doc,int(i),raw,plain

    for doc,raw,pt in list(records())+[
            ('Stewart',STEWART.split(),STEWART_PT.split()),
            ('April',APRIL.split(),APRIL_PT.split()),
            ('March',MARCH.split(),MARCH_PT.split()),('MauryApr10',MAURY.split(),MAURY_PT.split())]:
        i=0
        for j,(c,p) in enumerate(zip(raw,pt),1):
            if doc=='April' and j==2:
                i+=3
            yield doc,i,c,p
            i+=len(c)


def survey():
    counts=defaultdict(Counter)
    paper=set()
    for doc,i,raw,pt in archive():
        paper.add(doc)
        keys=apply(raw,pt)
        assert len(keys)==len(pt)
        for j,k in enumerate(keys):
            phase=(i+j)%15
            counts[phase][k]+=1
            if phase==8 and k!=KEY[8]:
                print('Other than I at 8',doc,i+j,raw,pt,k)
        for s in range(len(pt)-1):
            if keys[s:s+2]==apply('AA',KEY,i+s+1,1):
                print('Two consecutive +1',doc,i+s,raw,pt,keys[s:s+2])
    print(len(paper),'documents',sorted(paper))
    for j in range(15):
        print(j, KEY[j], 'next',KEY[(j+1)%15], 'observed',sum(counts[j].values()),
              'normal',counts[j][KEY[j]],'next',counts[j][KEY[(j+1)%15]])


def run():
    compare('March',MARCH,MARCH_PT)
    compare('April',APRIL,APRIL_PT)
    survey()
    for text,i in [('ZKWA',25),('GHVHTQ',70),('JXHIFMZKWA',19),('WXCNBGHVHTQ',65)]:
        print('Continuous',text,apply(text,KEY,i),apply(text,KEY,i+1))
    for c,i,j in [('JXHIFM',19,4),('WXCNB',65,3),('GHVHTQAVP',70,7)]:
        w=apply(c,KEY,i)
        print(c,'all temporary +1 end positions starting at',j+1,
              [w[:j]+apply(c,KEY,i+1)[j:b]+w[b:] for b in range(j+1,len(c)+1)])
    for i in range(15):
        print('After SENDING, phase',i,apply('NKWCCUOZHJXHIFMZKWAUGFQ',KEY,i))
    words=lexicon(Path(sys.argv[1]))
    print('Vocabulary',len(words))
    for c,i in [('JXHIFM',19),('JXHIFN',19),('WXCNB',65),('GHVHTQAVP',70),
                ('HBLMDNBWB',65),('THIBJLG',35),('EXFVWJ',47),('JMMH',53),('JMNH',53),
                ('OEIV',107),('YIV',125),('UGEQ',29),('NKWCCU',10)]:
        search(c,i,KEY,words)
    for c,i in [('PEFQV',73),('HTTE',17)]:
        search(c,i,RALLY,words)
    for c,i in [('JKRGOYQZEMW',73),('GBOBJ',150),('TLGAIIOKGS',140)]:
        search(c,i,COMPLETE,words)


if __name__=='__main__':
    run()

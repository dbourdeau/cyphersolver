"""Apply KHA A23-311 key 26 and check every run and strict word against the edition."""
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
IDS = range(8924, 8931)
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription='8924.txt to 8930.txt', reading='8924.nl.md to 8930.nl.md')
VERNOU = dict(zip("TL_0 TLB_0 TLR_0 TBLR_0 TR_0 BR_0 TL_1 LB_1 TLR_1 LBR_1 TR_1 TRB_1 BR_1".split(),
                  "zyhseligpkrnq", strict=True))


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


KEY = {r['token']: r for r in csv.DictReader(read('key.tsv').splitlines(), delimiter='\t')}


def decode(t):
    if t in ('[FAINT]', '[TORN]', '[BLOT]'):
        return None
    row = KEY[t.rstrip('?')]
    return None if row['kind']=='open' else row['value']


def lines(n):
    for s in read(f'{n}.txt').splitlines():
        if s and not s.startswith('#'):
            label, text = s.split(': ')
            yield label, text.split()


def runs(n):
    groups = defaultdict(list)
    for label, tokens in lines(n):
        groups[label[0]].extend(tokens)
    return groups


def mechanical():
    return [(f'{n}{r}', [[(t, decode(t)) for t in ts]]) for n in IDS for r, ts in runs(n).items()]


# Tentative word boundaries inside sized holes, never counted as firm.
GAPS = {'8926A': '[die?] [iden?]', '8926E': '[hout?] [twe?] [an?]',
            '8929C': '[meinunen?] […] [rne?]', '8929E': '[sulen?] [d?]och [seasswyn?] [erholden?] [kende?]'}

def reading():
    result = {}
    for n in IDS:
        words = re.findall('⟦([^⟦⟧]+)⟧', read(f'{n}.nl.md'))
        for r, s in zip(runs(n), words, strict=True):
            # _replay aligns characters. Mark every character covered by a sized
            # gap with its hole symbol, in groups matching the tentative word lengths.
            label=f'{n}{r}'
            if label in GAPS:
                lengths=[len(re.sub('[^a-z…]', '', w)) for w in GAPS[label].split()]
                marker=f'[… {len(lengths)}]'
                assert s.count(marker)==1
                s=s.replace(marker, ' '.join('#'*k for k in lengths))
            result[label]=s
    return result


def products():
    out = {}
    pairs = ['# model: nl-1600', '# source: all seven transcriptions in catalogue order, key.tsv',
             '# note: BREAK is a boundary at clear writing or a new document. Doubts, lost ink and open signs break the score.']
    for n in IDS:
        raw = ['# Run.line   Key output with nulls removed. A dash is an all-null line.',
               '# ? follows a doubtful value. Braces mark whole signs, square brackets damage.']
        for label, tokens in lines(n):
            if (len(raw)>2 and raw[-1][0] != label[0]) or (len(raw)==2 and n!=min(IDS)):
                pairs.append('BREAK\t?')
            s = ''
            for t in tokens:
                v = decode(t)
                pairs.append(t+'\t'+('?' if v is None or t.endswith('?') else v or '-'))
                if t.startswith('NOM_'):
                    s += '{'+(v or t+'?')+'}'
                elif t.startswith('['):
                    s += t
                elif t.endswith('?'):
                    s += (v or '{null}')+'?'
                else:
                    s += v
            raw.append(label+': '+(s or '-'))
        out[f'{n}.dec.txt']='\n'.join(raw)+'\n'
    out['validation.tsv']='\n'.join(pairs)+'\n'
    return out


def tally():
    """Consume the entire key output in order. No automatic credit for spelling guesses or names."""
    ledger = ['catalogue\trun\tword\tfirst\tlast\treading\tfirm']
    totals = {}
    for n in IDS:
        where = defaultdict(list)
        for label, ts in lines(n):
            for j,t in enumerate(ts,1):
                v=decode(t)
                if v=='': continue
                symbol = '…' if t.startswith('[') else (v or '…')
                for ch in symbol.lower():
                    where[label[0]].append((ch, f'{label}.{j}', t))
        counts=Counter()
        total=0
        texts = re.findall('⟦([^⟦⟧]+)⟧', read(f'{n}.nl.md'))
        for (r, stream), phrase in zip(where.items(),texts,strict=True):
            if f'{n}{r}' in GAPS:
                words_in_gap = GAPS[f'{n}{r}']
                mark = '[… '+str(len(words_in_gap.split()))+']'
                assert phrase.count(mark)==1 and all('[' in w for w in words_in_gap.split())
                phrase = phrase.replace(mark,words_in_gap)
            words = phrase.split()
            pos = 0
            for word in words:
                w = word.strip(',.!?')
                letters = re.sub('[^a-z…]', '', w.lower())
                assert letters and w.count('[')==w.count(']'), (n,r,w)
                segment=stream[pos:pos+len(letters)]
                actual=''.join(x[0] for x in segment)
                assert actual==letters,(n,r,w,actual,segment[:1])
                firm = bool(re.fullmatch('[a-z]+',w))
                if firm:
                    assert all('?' not in t and KEY[t]['kind']=='letter' for _,_,t in segment)
                else:
                    assert '[' in w, (n,w)
                pos+=len(letters)
                counts[r]+=firm
                total+=1
                ledger.append(f'{n}\t{r}\t{total}\t{segment[0][1]}\t{segment[-1][1]}\t{w}\t{int(firm)}')
            assert pos==len(stream),(n,r,stream[pos:])
        totals[n]=dict(firm=counts.total(), by_run=dict(counts), cipher_words=total,
                       holes=total-counts.total(),read_share=round(counts.total()/total,6))
    return totals, '\n'.join(ledger)+'\n'


def control(score):
    """Both readings use identical windows, conditional on removal of Eusum nulls."""
    rows=['catalogue\twindows\tEusum\tVernou']
    pool=[]
    for n in IDS:
        pairs=[]
        for ts in runs(n).values():
            strip=[]
            for t in ts:
                if t.startswith('NULL_') and not t.endswith('?'): continue
                if t not in VERNOU:
                    strip.clear()
                    continue
                strip.append(t)
                if len(strip)>=4:
                    pairs.append(tuple(score(''.join(f(x) for x in strip[-4:]))
                                       for f in (decode,VERNOU.get)))
        pool.extend(pairs)
        a,b=map(mean,zip(*pairs))
        assert a>b
        rows.append(f'{n}\t{len(pairs)}\t{a:.4f}\t{b:.4f}')
    a,b=map(mean,zip(*pool))
    rows.append(f'all\t{len(pool)}\t{a:.4f}\t{b:.4f}')
    return '\n'.join(rows)+'\n'


def main():
    totals,ledger=tally()
    generated=products()
    generated['words.tsv']=ledger
    if '--model' in sys.argv:
        sys.path.insert(0, str(ROOT.parents[1]))
        from lang import lm
        generated['control.tsv']=control(lm.load('nl-1600', order=4, spaces=False).score)
    prof=json.loads(read('profile.json'))
    texts=prof['outcome']['texts']
    firm=total=0
    for n,t in zip(IDS,texts,strict=True):
        a=totals[n]
        assert str(n)==t['doc']
        assert all(t[k]==a[k] for k in ('cipher_words','holes','read_share'))
        assert sum(len(ts) for _,ts in lines(n))==prof['documents'][n-8924]['length']['tokens']
        assert read(t['translation']).count('⟦')==len(runs(n))
        if t['state']!='decoded, not read':
            firm+=a['firm']
            total+=a['cipher_words']
        print(n,a)
    assert round(firm/total,6)==prof['outcome']['fraction_read']
    for name,body in generated.items():
        assert read(name)==body,name
    for line in read('SHA256SUMS.txt').splitlines():
        want,name=line.split('  ')
        assert hashlib.sha256(read(name).encode('utf-8')).hexdigest()==want,name
    print(read('control.tsv'),end='')
    print(f'Counted documents: {firm}/{total}')


if __name__=='__main__':
    main()

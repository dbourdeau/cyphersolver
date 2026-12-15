"""Align the six strips, the literal output and every cipher word in ru.md."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, re, sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from control import table as frozen_table, digits as frozen_digits

with (HERE/'KEY.tsv').open(encoding='utf-8') as stream:
    key = {r['pair']:r['value'] for r in csv.DictReader(stream, delimiter='\t')}
table = {k:v for k,v in key.items() if k.isdigit()}
digits = {k:v for k,v in key.items() if k.isalpha()}
assert table == frozen_table and digits == frozen_digits

DIVIDED = True
POLYPHONY = {}
SOURCES = dict(key='KEY.tsv',
               transcription='tape.txt', reading='ru.md')
# (strip, numerical block on strip), first pass and visual revision.
EDITS = {(1,2):('613','513'), (3,1):('246','245'), (3,4):('086','085'),
         (4,5):('760','750'), (4,8):('268','266')}
# Proposed period slips. Word and position are numbered from one. These
# alternatives affect only the marked reading, never the mechanical output.
SLIPS = {3:(4,'33','63'), 5:(7,'13','16'), 6:(4,'33','63'),
         8:(7,'80','86'), 9:(5,'23','26')}

def text(f):
    return (HERE/f).read_text(encoding='utf-8')

def collate():
    src = text('TRANSCRIPTION.txt').split('TRAIN\n')[1]
    assert src == text('frozen/train.txt') + 'TEST\n' + text('frozen/test.txt')
    body = src.replace('TEST\n','').splitlines()
    for (i,j),(a,b) in EDITS.items():
        m = list(re.finditer('[0-9]+',body[i-1]))[j-1]
        assert m[0] == a
        body[i-1] = body[i-1][:m.start()] + b + body[i-1][m.end():]
    assert body[0].startswith('КА[Т]ЯЦ-')
    body[0] = body[0].replace('КА[Т]ЯЦ-', 'КАПЯЦ-').replace('1[5]0', '150')
    body[3] = body[3].replace('[96]8', '968')
    assert body[5].startswith('[cut]74')
    body[5] = body[5].replace('[cut]', '[?]')
    return '\n'.join(body)+'\n'

def spans():
    # Keep the prefix and the final И as distinct units of uncertain function.
    s = re.sub(r'[\s\[\]]','',collate())
    lead, first, middle, council, then, order, after, last, end = re.split('([0-9?]+)',s)
    assert (lead,middle,then,after,end) == ('КАПЯЦ-','Б,ПОЛУЧЕНОРАСПОРЯЖЕНИЕОТ-',
                                            ',ИФНЕ',',НЕПРОШЕДШИИ','И')
    def decode(run):
        assert len(run)%2 == 0
        pairs = []
        for pair in re.findall('..',run):
            if pair == '08':
                assert pairs
                yield pairs
                pairs = []
            else:
                pairs.append((pair,table.get(pair)))
        assert not pairs
    yield [(lead[:-1],None)]
    yield from decode(first)
    yield [(middle[0],digits[middle[0]])]
    yield from decode(council)
    yield [(c,digits[c]) for c in then[1:3]]
    yield from decode(order)
    yield from decode(last)
    yield [(end,digits[end])]

def segments():
    words = ' '.join(re.findall(r'⟦(.*?)⟧',text('ru.md'))).split()
    for i,(span,w) in enumerate(zip(spans(),words,strict=True),1):
        raw = ''.join(v or '·' for t,v in span)
        if i in SLIPS:
            pos,a,b = SLIPS[i]
            assert span[pos-1][0] == a and sum(x!=y for x,y in zip(a,b)) == 1
            assert w == raw[:pos-1] + '['+table[b]+']' + raw[pos:]
            grade = 'hole'
        elif '[' in w:
            assert i in (1,11,12,13)
            grade = 'hole'
        else:
            assert raw == w
            grade = 'literal'
        yield i,span,raw,w,grade

def strips():
    # Keep the last edge unpadded here. Only the word alignment assumes a loss.
    rows = ['strip\tprinted groups after collation\tunpadded lookup with clear words retained\tcarry out']
    carry = ''
    pairs = []
    for i,s in enumerate(collate().splitlines(),1):
        def value(m):
            nonlocal carry
            run = carry+re.sub(r'[^0-9?]','',m[0])
            carry = run[-1] if len(run)%2 else ''
            row = re.findall('..',run)
            pairs.extend(row)
            return ''.join(table.get(c,'·') for c in row)
        r = re.sub(r'[0-9]+(?: +[0-9]+)*', value, s.replace('[?]',''))
        r = r.replace('КАПЯЦ','[…]').replace('Б,','9,').replace('ИФ','12')
        if i==6:r=r.removesuffix(' И') + ' [1?]'
        rows.append(f'{i}\t{s}\t{r}\t{carry or "-"}')
    from control import runs
    visible = runs(collate().replace('[?]', ''))
    assert pairs == [p for run in visible for p in re.findall('..',run)] and carry == '8'
    assert pairs[-5:] == ['13','87','42','07','90']
    return '\n'.join(rows)+'\n'

def files(build=False):
    for line in text('frozen/FROZEN.sha256').splitlines():
        h,f = line.split()
        assert hashlib.sha256((HERE/'frozen'/f).read_bytes()).hexdigest()==h
    counts = Counter()
    raw = ['word\tunits\tlookup\treading\tcount']
    val = ['# Complete body. Unknowns and numeral register split the language test. 08 = separator.']
    for i,span,out,w,grade in segments():
        counts[grade] += 1
        raw.append('\t'.join([str(i),' '.join(t for t,v in span),out,w,grade]))
        val.extend(t+'\t'+(v if v and v.isalpha() else '?') for t,v in span)
        if span[0][0].isdigit():
            val.append('08\t-')
    for f,body in [('strips.tsv',strips()),('tape.txt',collate()),('raw.tsv','\n'.join(raw)+'\n'),
                   ('validation.tsv','\n'.join(val)+'\n')]:
        if build:
            (HERE/f).write_text(body,encoding='utf-8')
        assert text(f) == body, f
    kinds = [row.split('\t')[0] for row in val[1:]]
    n = sum(counts.values())
    share = round(1-counts['hole']/n,6)
    assert [i for i,_,_,_,g in segments() if g=='literal'] == [2,4,7,10]
    print('words',n,dict(counts),'read share',share,'units',len(kinds),'distinct',len(set(kinds)))
    if not build:
        profile = json.loads(text('profile.json'))
        o = profile['outcome']
        t = o['texts'][0]
        assert t['read_share']==o['fraction_read']==share
        assert t['cipher_words']==n and t['holes']==counts['hole']
        assert {g['item'] for g in o['gaps']} == {f'370.{i}' for i,*_,g in segments() if g=='hole'}
        assert o['class']==profile['documents'][0]['read']=='not read'
        assert t['state']=='decoded, not read' and 'reading_review' not in t
        length = profile['documents'][0]['length']
        assert length['tokens']==len(kinds) and length['distinct']==len(set(kinds))
    return n,counts['hole'],share,len(kinds),len(set(kinds))

# Reversible Cyrillic escapes as in kravtsov1919. zx plus a letter denotes a digit.
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk'.split()))
LATIN.update({str(i):'zx'+c for i,c in enumerate('abcdefghik')})

def encode(s):
    return ''.join(LATIN.get(c,c) for c in s.lower())

def mechanical():
    for i,span,*_ in segments():
        yield f'370.{i}', [[(t,encode(v) if v else None) for t,v in span]]

def reading():
    return {f'370.{i}':encode(w) for i,_,_,w,_ in segments()}

if __name__=='__main__':
    files('--build' in sys.argv)

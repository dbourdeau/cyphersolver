"""Rebuild the Kubaniec key, align both copies and check every Russian word.
Run replay.py --build to generate the key, raw text and validator input.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription='13.txt', reading='13-ru.md')
# I.301.8.631/1 p. 43. See NOTES on the corrections at 20 and 22 and the
# readings of 14 and 22. The first pass used only the glosses on 664/4 p. 80.
GRID = {f'{i:02d}': v for i, v in enumerate('квмхяюфлцугочытиебдпшьсзнажрщ',1)}
ADD = (164320,23461)


def text(file):
    return (HERE/file).read_text(encoding='utf-8')


def rows(file):
    for line in text(file).splitlines():
        if line and not line.startswith('#'):
            yield line.split()


def parts(g, phase):
    if not re.fullmatch(r'[0-9]{6}',g):
        return ['??']*3
    diff = f'{(int(g)-ADD[phase]) % 1000000:06d}'
    return [diff[:2],diff[2:4],diff[4:]]


def gloss(file):
    for line,start,*fields in rows(file):
        for j,token in enumerate(fields):
            group,letters = token.split(':')
            for p,v in zip(parts(group,(j+(start=='B'))%2),letters,strict=True):
                if p!='??' and v!='?':
                    yield p,v,group


def rebuild():
    votes = defaultdict(Counter)
    for p,v,g in gloss('gloss.txt'):
        if p=='27' and g in ('116184','317112'):
            continue  # compare 215184, 317132 in the parallel no. 14 on p. 82
        votes[p][v]+=1
    first = {}
    for p,c in votes.items():
        v,n = c.most_common(1)[0]
        if (n>=2 or p=='27') and n*2>sum(c.values()):
            first[p]=v
    assert first['27']=='ж' and first['10']=='у'
    assert {p:v for p,v in first.items() if GRID.get(p)!=v}=={'00':'в'}
    assert len(first)==23
    yield 'token\tvalue\tgrade\tgloss_only\tobservations_after_exclusions'
    for p in ['00',*GRID]:
        counts=','.join(f'{v}={n}' for v,n in votes[p].most_common()) or '-'
        grade = 'M' if p=='00' else 'H'
        yield '\t'.join([p,GRID.get(p,'?'),grade,first.get(p,'?'),counts])


def readkey(column=1):
    return {row[0]:row[column] for row in list(rows('key.tsv'))[1:] if row[column]!='?'}


def copies():
    base = [g for row in rows('13.txt') for g in row]
    pen = [g for l in text('13.txt').splitlines() if l.startswith('# pen ') for g in l.split()[2:]]
    assert len(base)==len(pen)==99 and len(set(base))==96
    assert [(i,g,h) for i,(g,h) in enumerate(zip(base,pen),1) if g!=h]==[
        (37,'055074','05?0?4'),(71,'284016','284076')]
    assert base[87]=='24836' and all(len(g)==6 for i,g in enumerate(base) if i!=87)
    return base,pen


def phase(i):
    return (i-1+(i>22))%2


def units():
    k=readkey()
    for i,g in enumerate(copies()[0],1):
        if i==90:
            yield 'interference',None
        for p in parts(g,phase(i)):
            yield p,k.get(p)
    yield '??end',None


def raw():
    key,first=readkey(),readkey(3)
    def show(ps,k):
        return ''.join(k.get(p,'·') for p in ps)
    yield '# Both copies before editing. Middle dot = unresolved. See 13.txt for the clear service text.'
    yield '# field\tp84\tp77\tsubtract\tp84_pairs\tp84_raw\tp77_pairs\tp77_raw\tp84_gloss_only'
    for i,(g,h) in enumerate(zip(*copies()),1):
        if i==90:
            yield '# (przeszkadza "kca")'
        a,b=parts(g,phase(i)),parts(h,phase(i))
        yield '\t'.join([str(i),g,h,f'{ADD[phase(i)]:06d}',' '.join(a),show(a,key),
                         ' '.join(b),show(b,key),show(a,first)])
    yield '# ? ? = stop'


def validation():
    yield '# source: 13.txt with key.tsv, column value. Run validate_ru.py for the Russian corpus.'
    yield '# note: Each unresolved position breaks the run, including the interference and terminal question marks.'
    for p,v in units():
        yield p+'\t'+(v or '?')


def files(build=False):
    for name,lines in [('key.tsv',rebuild()),('13-raw.tsv',raw()),('validation.tsv',validation())]:
        body='\n'.join(lines)+'\n'
        if build:
            (HERE/name).write_text(body,encoding='utf-8')
        assert text(name)==body,name
    ev=list(gloss('control.txt'))
    for k in (readkey(3),readkey()):
        print('Key size, control matches and total',len(k),sum(k.get(p)==v for p,v,g in ev),len(ev))
    assert len(list(units()))==299
    # Choose the change of phase by coverage, without looking at the letters.
    base,_=copies()
    k=readkey(3)
    scores=Counter()
    for start in (0,1):
        for end in range(1,len(base)+1):
            scores[start,end]=sum(p in k for i,g in enumerate(base) for p in parts(g,(start+i+(i>=end))%2))
    (best,n),(_,next_n)=scores.most_common(2)
    assert best==(0,22) and n>next_n
    print('First key, best phase and cut, assigned, runner up',best,n,next_n)


# Reversible Cyrillic escapes adapted from trud1920 via kwadrat1921.
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk'.split()))


def segments():
    chunks=re.findall('⟦(.*?)⟧',text('13-ru.md'))
    assert len(chunks)==2
    words=[w.strip('.,!?') for line in chunks for w in line.split()]
    stream=list(units())
    pos=0
    for i,((raw,edited),word) in enumerate(zip(rows('words.tsv'),words,strict=True),1):
        assert edited==word,(i,word,edited)
        span=stream[pos:pos+len(raw)]
        assert raw==''.join(c or '·' for _,c in span),(i,raw,span)
        if '[' not in word:
            assert raw==word.lower().replace('-','') and raw.isalpha(), (raw,word)
        if pos==267:
            assert i==len(chunks[0].split())+1 and span[0][0]=='interference'
        pos+=len(raw)
        yield f'13.{i}',span,word
    assert pos==len(stream) and len(list(rows('words.tsv')))==len(words)


def mechanical():
    for label,span,_ in segments():
        yield label,[[(p,LATIN.get(v)) for p,v in span]]


def reading():
    return {label:''.join(LATIN.get(c,c) for c in word.lower()) for label,_,word in segments()}


def measure():
    words=[w for _,_,w in segments()]
    n=len(words)
    holes=sum('[' in w for w in words)
    return dict(cipher_words=n,holes=holes,read_share=round((n-holes)/n,6))


if __name__=='__main__':
    files('--build' in sys.argv)
    if '--build' not in sys.argv:
        counts=measure()
        print(counts)
        outcome=json.loads(text('profile.json'))['outcome']
        assert outcome['fraction_read']==counts['read_share']
        assert outcome['texts'][0].items()>=counts.items()
        for digest,filename in rows('SHA256SUMS.txt'):
            assert sha256(text(filename).encode('utf-8')).hexdigest()==digest,filename
        print('Profile counts and manifest agree.')

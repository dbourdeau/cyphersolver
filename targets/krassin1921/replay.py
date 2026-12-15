"""Read the unchanged Harumi-Matsuba core. Keep edges and unvalued pairs visible."""
from pathlib import Path
import csv, json, re

D = Path(__file__).resolve().parent
DIVIDED, POLYPHONY = False, {}
SOURCES = dict(key='key.tsv', transcription='ciphertext_1267_02.txt', reading='decryption_1267_02.tsv')
def read(name):
    return (D/name).read_text(encoding='utf-8')
def digits(name):
    return ''.join(re.findall('[0-9?]', ''.join(l for l in read(name).splitlines() if not l.startswith('#'))))

core = {}
for row in csv.DictReader(read('key.tsv').splitlines(),delimiter='\t'):
    if row['pair']=='28': break   # end of the core, before contextual proposals
    core[row['pair']] = row['value']
assert len(core) == 32
s = digits(SOURCES['transcription'])
assert len(s)==290 and s.count('?')==1

def lines(n=49,pad=4,reverse=True,swap=True,phase=0):
    """A row consists only of digits 1..len(s) present in the surviving strip."""
    cols = (pad+len(s)+n-1)//n
    for r in range(n):
        ix = [r-pad+c*n for c in range(cols)]
        if reverse: ix.reverse()
        paired,used = [],set()
        for j in range((phase+r*n)%2,cols-1,2):
            a,b = ix[j:j+2]
            if min(a,b)<0 or max(a,b)>=len(s): continue
            if swap: a,b = b,a
            paired.append((a,b,s[a]+s[b]))
            used.update((a,b))
        yield paired,[i for i in ix if 0<=i<len(s) and i not in used]

def project():
    table = ['row\tslots (one-based)\tpairs\tdecode\tunpaired slot=digit']
    seen = []
    for r,(pairs,edges) in enumerate(lines(),1):
        slots = ' '.join(f'{a+1},{b+1}' for a,b,_ in pairs)
        raw = ' '.join(p for _,_,p in pairs)
        text = ''.join(core.get(p,'['+p+']') for _,_,p in pairs)
        table.append('\t'.join([str(r),slots,raw,text,' '.join(f'{i+1}={s[i]}' for i in edges) or '-']))
        seen += [i for a,b,_ in pairs for i in (a,b)]+edges
    assert sorted(seen)==list(range(290))
    return '\n'.join(table)+'\n'

def validation():
    rows = ['# model: ru-caw','# source: ciphertext_1267_02.txt after transposition. Gaps separate rows.']
    for pairs,_ in lines():
        for _,_,p in pairs:
            rows.append(p+'\t'+(core[p] if p in core and core[p].isalpha() else '?'))
        rows.append('edge\t?')
    return '\n'.join(rows)+'\n'

def old(number,n):
    data = digits(f'ciphertext_{number}.txt').ljust(n*n,'?')
    rows = [data[r::n] for r in range(n)]
    pairs = []
    for row in rows:
        ps = [row[j:j+2] for j in range(0,n,2)]
        pairs += ps[::-1] if number==451 else [p[::-1] for p in ps]
    while pairs[-1] in ('00','?0'): pairs.pop()
    assert ''.join(core.get(p,'['+p+']') for p in pairs)==read(f'decryption_{number}.txt').strip()

# The shared aligner drops Cyrillic. Map letters injectively to Latin pairs.
def latin(c):
    if c=='.': return 'stop'
    return 'abc'[(ord(c)-1072)//12]+'abcdefghklmn'[(ord(c)-1072)%12]
def mechanical():
    return [(str(i),[[(p,latin(core[p]) if p in core else None) for _,_,p in ps]])
            for i,(ps,_) in enumerate(lines(),1)]
def reading():
    return {r['row']:''.join('#' if c.startswith('[') else latin(c)
            for c in re.findall(r'\[[^]]+\]|.',r['decode']))
            for r in csv.DictReader(read(SOURCES['reading']).splitlines(),delimiter='\t')}

if __name__=='__main__':
    old(451,40)
    old(523,24)
    assert project()==read(SOURCES['reading'])
    assert validation()==read('validation_1267.tsv')
    obs = [p for ps,_ in lines() for _,_,p in ps if '?' not in p]
    assert len(obs)==120 and sum(core.get(p,'').isalpha() for p in obs)==115
    assert sorted(p for p in obs if p not in core)==['23','28','50','56']
    assert obs.count('10')==1
    out=json.loads(read('profile.json'))['outcome']
    assert out['fraction_read']==0.872 and out['texts'][-1]['state']=='decoded, not read'
    print('451 and 523 reproduce. 1267_02: 290 slots, 120 clear pairs, 115 letters, one stop, four open. Zero secure words.')

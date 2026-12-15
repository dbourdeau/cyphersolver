"""Reproduce the complete grid, text and word charges. Based on the Klub and Karmen replays."""
from pathlib import Path
import csv, hashlib, json, re, sys

D = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.json', transcription='tape.txt', reading='ru.txt')

def read(name):
    return (D/name).read_text(encoding='utf-8')

key = json.loads(read('key.json'))
abc = key['alphabet']
table = key['map']
assert len(table) == 29 and set(table.values()) == set(abc)

def witnesses():
    sheets = {}
    for line in read('tape.txt').splitlines():
        if line.startswith('@'):
            page = line[1:]
            sheets[page] = []
        elif line and not line.startswith(('#','⟨')):
            sheets[page].extend(line.split())
    return sheets

def decode(pairs):
    return ''.join(table.get(p,'?') for p in pairs)

doc = '9601'
def route(head):
    s = head + ''.join(c for c in abc if c not in head)
    cols = [s[i::len(head)] for i in range(len(head))]
    row = ''
    while cols:
        row += cols.pop(0)
        if cols:
            row += cols.pop()[::-1]
    return row

assert list(table) == [f'{i:02}' for i in range(1,30)]
row = route(key['indicator'])
assert row == ''.join(table.values())
assert [1+row.index(c) for c in key['indicator']] == key['starts']

def streams():
    for page, groups in witnesses().items():
        yield page, ''.join(groups), 3

def edition():
    s = witnesses()
    assert [len(s[p]) for p in ('67','65','66','69')] == [28,28,28,29]
    assert s['69'][7:9] == ['21941','81181'] and s['66'][17] == '408'
    pairs = [x[:2] for x in re.findall('...', ''.join(s['67']))]
    assert len(pairs)==46
    return pairs

# (source slots, number of holes, Russian, English). Zero slots means an insertion.
spans = [(5,0,'Рация','The radio station'), (6,1,'снялас[ь]','[has moved off]'),
         (3,0,'для','in order to'), (10,0,'следования','proceed'), (0,1,'[в]','[to]'),
         (7,1,'Корос[т]ен[ь].','[Korosten?].'), (8,0,'Начрадио','Chief of radio'), (7,1,'[…].','[…].')]

# Each numbered source group has its own column. The relay insertion has no p.67 counterpart.
def extras():
    s = witnesses()
    rows = ['slot\tp67\tp65\tp66\tp69']
    for i in range(28):
        rows.append('\t'.join([str(i+1),s['67'][i],s['65'][i],s['66'][i],s['69'][i+(i>=8)]]))
        if i==7:
            rows.append('8a\t-\t-\t-\t'+s['69'][8])
    return {'collation.tsv':rows}

def make():
    grid=['copy_or_run\tdigit_1based\tsource\tcode\tvalue']
    for label,run,step in streams():
        for i in range(0,len(run),step):
            unit=run[i:i+step]
            code=unit[:2] if len(unit)==step else '-'
            grid.append('\t'.join([label,str(i+1),unit,code,table.get(code,'?')]))
    units=edition()
    validation=['# model: ru-caw','# source: complete primary stream, preserving gaps']
    validation.extend(p+'\t'+table.get(p,'?') for p in units)
    ledger=['first\tlast\tmechanical\tholes\tRussian\tEnglish']
    header,footer=[s for s in read('tape.txt').splitlines() if s.startswith('⟨')][:2]
    ru,en=[header],[header]
    pos=0
    for size,holes,russian,english in spans:
        end=pos+size
        raw=decode(units[pos:end])
        assert len(raw)==size
        if not holes:
            assert raw==russian.lower() and raw.isalpha()
        else:
            assert '[' in russian and '[' in english
        ledger.append('\t'.join([str(pos+1) if size else '-',str(end) if size else '-',
                                 raw or '-',str(holes),russian,english]))
        pos=end
        ru.append(russian)
        en.append(english)
    assert pos==len(units),(pos,len(units))
    return {'decode.tsv':grid,'words.tsv':ledger,'validation.tsv':validation,
            'ru.txt':[' '.join(ru+[footer])],'en.txt':[' '.join(en+[footer])],**extras()}

def audit(write=False):
    for name,lines in make().items():
        s='\n'.join(lines)+'\n'
        if write:
            (D/name).write_text(s,encoding='utf-8')
        else:
            assert read(name)==s,name
    holes=sum(h for _,h,_,_ in spans)
    exact=sum(h==0 for _,h,_,_ in spans)
    total=exact+holes
    print(doc,exact,'of',total,'estimated cipher words,',holes,'holes')
    if not write:
        o=json.loads(read('profile.json'))['outcome']
        t,=o['texts']
        assert (t['cipher_words'],t['holes'],t['read_share'])==(total,holes,round(exact/total,6))
        assert o['fraction_read']==t['read_share']
        for line in read('SHA256SUMS.txt').splitlines():
            digest,name=line.split('  ',1)
            assert hashlib.sha256((D/name).read_bytes().replace(b'\r',b'')).hexdigest()==digest,name

# The common replay drops Cyrillic and folds i/j and u/v. Use reversible digraphs.
def latin(c):
    i=abc.index(c)
    return 'ab'[i//16]+'abcdefghklmnopqr'[i%16]

def mechanical():
    return [(doc,[[(p,latin(table[p]) if p in table else None) for p in edition()]])]

def reading():
    audit()
    words=[]
    for r in csv.DictReader(read('words.tsv').splitlines(),delimiter='\t'):
        if r['holes']=='0':
            words.append(''.join(map(latin,r['Russian'].lower())))
        elif r['mechanical']!='-':
            words.append(''.join('##' if c in abc else '#' for c in r['mechanical']))
    return {doc:' '.join(words)}

if __name__=='__main__':
    audit('--write' in sys.argv)

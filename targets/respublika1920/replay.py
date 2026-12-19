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

doc = '9602'
assert list(table) == [str(i) for i in range(10,39)]

def streams():
    groups = witnesses()['68']
    assert len(groups)==68 and groups[32]==groups[48]=='(9)'
    for name, run in zip('ABC', ''.join(groups).split('(9)')):
        yield name,run,2

def edition():
    pairs = []
    for name,run,_ in streams():
        if pairs:
            pairs.append('(9)')
        pairs.extend(re.findall('..',run))
        if len(run)%2:
            pairs.append(run[-1])
    return pairs

# Each slot is one pair, an incomplete pair or a loss mark. Charge the opening separately.
def hole(slots, words=1):
    gap = '[…]' if words==1 else f'[… {words}]'
    return slots,words,gap,gap

spans = [hole(0),hole(3),(5,0,'штаба','of headquarters'),hole(7,2),
         (8,0,'двадцать','twenty'),(3,0,'час','hours'),hole(6),hole(11),hole(7),
         hole(10),hole(20,4),hole(1),hole(38,7),hole(1),(4,0,'мель','shoal'),
         hole(1),(8,0,'пришлите','send'),(6,0,'срочно','urgently'),hole(29,5)]

def extras():
    # Reproduce the initial comparison which broke runs on *each* damaged group.
    groups = witnesses()['68']
    out = ['first_group\tsource\tpairs\tunused_digit\tmechanical']
    i = 0
    while i<len(groups):
        j = i
        while j<len(groups) and groups[j].isdigit():
            j += 1
        if j==i:
            out.append(f'{i+1}\t{groups[i]}\t-\t-\t?')
            i += 1
            continue
        s = ''.join(groups[i:j])
        ps = re.findall('..',s)
        out.append('\t'.join([str(i+1),' '.join(groups[i:j]),' '.join(ps),s[len(ps)*2:] or '-',decode(ps)]))
        i = j
    return {'split_at_damage.tsv':out}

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

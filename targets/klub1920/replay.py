"""Rebuild the literal decryption, punctuation, word ledger and validation input.
Adapted from Karmen. Run with --write only when editing this edition.
"""
import hashlib, json, re, runpy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.json', transcription='texts/*/tape.txt', reading='texts/*/division.txt')
cipher = runpy.run_path(str(D/'cipher.py'))
docs = sorted((D/'texts').iterdir())

def read(path):
    return path.read_text(encoding='utf-8')

key = json.loads(read(D/'key.json'))
row = key['row']
def alphabet(keyword):
    starts = key['starts']
    cells = ['?'] * 30
    for j, letter in enumerate(dict.fromkeys(keyword + key['alphabet'])):
        step, col = divmod(j, len(starts))
        code = starts[col] + (step if col < (len(starts)+1)//2 else -step)
        assert cells[code] == '?'
        cells[code] = letter
    return ''.join(cells[1:])

assert key['map']=={f'{i:02}':c for i,c in enumerate(row,1)}
assert alphabet(key['indicator']) == row and len(set(row)) == 29

def letter(p):
    return row[int(p)-1] if p.isdigit() and 1 <= int(p) <= 29 else '?'

def witnesses(n):
    data = {}
    for line in read(n/'tape.txt').splitlines():
        if line.startswith('#'):
            continue
        if line.startswith('@'):
            label = line[1:]
            assert label not in data
            data[label] = []
        else:
            data[label].extend(line.split())
    return data

def decode(n):
    for label,start,gs,pairs in cipher['decode'](key,witnesses(n)):
        yield label,start,gs,pairs,''.join(map(letter,pairs))

def tokens(n):
    for token in read(n/'division.txt').split():
        if token.startswith('['):
            yield '', 'clear', '⟨'+token[1:-1]+'⟩'
            continue
        raw,sep,proposal = token.partition('=')
        src = raw.lstrip('!').replace('_','').lower()
        if raw.startswith('!'):
            yield src, 'service', proposal
        elif sep:
            yield src, 'hole', '[?'+proposal+']' if proposal else '[…]'
        else:
            yield src, 'literal', raw

def audit(write=False):
    def emit(path, lines):
        value = '\n'.join(lines)+'\n'
        if write:
            path.write_text(value,encoding='utf-8')
        else:
            assert read(path)==value,path
    ledger=['doc\tfirst\tlast\tstatus\tmechanical\treading']
    validation=['# model: ru-caw','# source: all edition rows of decode.tsv, including damage and clear breaks']
    totals={}
    for n in docs:
        rows=list(decode(n))
        plain=''
        anchored=''
        grid=['version\tfirst_token\tciphertext\tpairs\tmechanical']
        for mode,start,gs,ps,text in rows:
            grid.append('\t'.join([mode,str(start),' '.join(gs),' '.join(ps),text or gs[0]]))
            if mode=='edition':
                plain+=text
                anchored+=text or gs[0]
                validation.extend(p+'\t'+letter(p) for p in ps)
                if not text:
                    validation.append('clear\t?')
        validation.append('end\t?')
        emit(n/'decode.tsv',grid)
        tape=read(n/'tape.txt').splitlines()
        reading=['⟨'+tape[1][2:]+'⟩']
        pos=count=0
        consumed=''
        literal=[]
        for src,status,shown in tokens(n):
            end=pos+len(src)
            assert plain[pos:end]==src,(n.name,pos,src,plain[pos:pos+22])
            consumed+=src if status!='clear' else '['+shown[1:-1]+']'
            if status=='literal':
                assert src.isalpha()
                literal.append(src)
            if status in ('literal','hole'):
                count+=1
            if shown:
                reading.append(shown)
            if src or status!='service':
                span=[str(pos+1),str(end)] if src else ['-','-']
                ledger.append('\t'.join([n.name,*span,status,src or '-',shown]))
            pos=end
        assert consumed==anchored,(n.name,'check clear positions and final span')
        reading.append('⟨'+tape[-1][2:]+'⟩')
        emit(n/'ru.txt',[re.sub(r' +([.,])',r'\1',' '.join(reading))])
        cipher['check'](rows,n,literal)
        totals[n.name]=(len(literal),count)
        print(n.name,len(literal),'of',count,'cipher words,',count-len(literal),'holes')
    emit(D/'words.tsv',ledger)
    emit(D/'validation.tsv',validation)
    if not write:
        o=json.loads(read(D/'profile.json'))['outcome']
        assert set(totals)=={t['doc'] for t in o['texts']}
        for t in o['texts']:
            a,b=totals[t['doc']]
            assert (b,b-a,round(a/b,6))==(t['cipher_words'],t['holes'],t['read_share'])
        a,b=map(sum,zip(*totals.values()))
        assert round(a/b,6)==o['fraction_read']
        for line in read(D/'SHA256SUMS.txt').splitlines():
            digest,name=line.split('  ',1)
            assert hashlib.sha256((D/name).read_bytes().replace(b'\r',b'')).hexdigest()==digest,name

# The common alignment folds Latin letters and strips Cyrillic. Encode each
# Russian letter injectively, avoiding the i/j and u/v mergers.
def latin(c):
    if c=='?':
        return '#'
    i=key['alphabet'].index(c)
    return 'ab'[i//16]+'abcdefghklmnopqr'[i%16]

def mechanical():
    return [(n.name,[[(p,latin(letter(p)) if letter(p)!='?' else None)
                     for label,_,_,ps,_ in decode(n) if label=='edition' for p in ps]]) for n in docs]

def reading():
    audit()
    def project(src,status,shown):
        raw=''.join(map(latin,src))
        if status=='literal':
            return raw
        if status=='service':
            return '['+raw+']'
        return '#' * len(raw)
    return {n.name:' '.join(project(*t) for t in tokens(n)) for n in docs}

if __name__=='__main__':
    audit('--write' in sys.argv)

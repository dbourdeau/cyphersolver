"""Known-text reconstruction. All 59 cipher positions were visible when fitting."""
import csv
import sys
from pathlib import Path
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
DIGITS = ''.join((HERE / 'transcription.txt').read_text(encoding='utf-8').split())
TEXT = (HERE / 'circular.txt').read_text(encoding='utf-8').strip()
with (HERE.parent / 'sunyatsen/tw.csv').open(encoding='utf-8') as stream:
    book = {r['code']:r['character'] for r in csv.DictReader(stream)}
standard = {v:k for k,v in book.items()}

def align():
    """Score later repetitions against first occurrences, without giving a key."""
    fits = []
    for phase in range(4):
        units = [DIGITS[i:i+4] for i in range(phase,len(DIGITS)-3,4)]
        for start in range(len(units)-len(TEXT)+1):
            first, count = {}, 0
            for ch,code in zip(TEXT,units[start:]):
                if ch in first:
                    count += first[ch] == code
                first.setdefault(ch, code)
            fits.append((count,phase,start))
    return sorted(fits,reverse=True)

def place(pair):
    # Physical row and column are numbered 1,2,...,9,0. 01 = position 91.
    return (int(pair[0])-1)%10*10 + (int(pair[1]) or 10)

def reconstruct():
    units = [DIGITS[i:i+4] for i in range(0,len(DIGITS)-3,4)]
    assert len(units)==66 and len(TEXT)==60 and DIGITS[264:]=='0'
    scores = align()
    print(len(scores),'possible alignments. Best and second (hits, phase, start)',scores[:2])
    assert scores[0]==(10,0,6) and scores[1][0]<10
    assert ''.join(book[c] for c in units[:6])=='辦事長官堂密'
    assert book[units[-1]]==TEXT[-1]=='印'
    rows, key, pages = [], {}, {}
    positions = defaultdict(list)
    for n, (code, ch) in enumerate(zip(units[6:-1],TEXT[:-1]),7):
        form = '旂' if ch=='旗' else ch
        ref = standard[form]
        q,rem = divmod(int(ref),100)
        delta = place(code[2:])-rem
        assert 0<=delta<=7
        assert pages.setdefault(q,(code[:2],delta))==(code[:2],delta)
        assert key.setdefault(code,(ch,ref))==(ch,ref)
        positions[code].append(str(n))
        rows.append((n,code,ch,form,ref,place(code[2:]),delta))
    assert len(set(p for p,d in pages.values()))==len(pages)
    assert len({v[0] for v in key.values()})==len(key)
    # Reproduce the body from the fitted page entries and standard-code positions.
    inverse = {p:(q,delta) for q,(p,delta) in pages.items()}
    def read(code):
        q,d = inverse[code[:2]]
        return book[f'{100*q+place(code[2:])-d:04d}']
    result = ''.join(read(c) for c in units[6:-1])
    assert result==TEXT[:-1].replace('旗','旂')
    print(len(key),'distinct fitted codes;',len(pages),'observed page pairs')
    print(''.join(book[c] for c in units[:6]),result,book[units[-1]],DIGITS[-1])
    def write(file,header,data):
        with (HERE/file).open('w',encoding='utf-8',newline='') as out:
            w=csv.writer(out,delimiter='\t',lineterminator='\n')
            w.writerow(header.split())
            w.writerows(data)
    write('key.tsv','wire normalized standard positions',[(c,*key[c],','.join(positions[c])) for c in sorted(key)])
    write('pages.tsv','standard_hundreds wire_prefix displacement',[(f'{q:02}',*pages[q]) for q in sorted(pages)])
    write('alignment.tsv','block wire newspaper_normalized code_form standard position displacement',rows)
    with (HERE/'decryption.txt').open('w',encoding='utf-8') as f:
        for i,c in enumerate(units,1):
            plain = i<=6 or i==66
            value = book[c] if plain else read(c)
            print(f'{i:02}  {c}  {value}  '+('standard' if plain else 'matched to circular'),file=f)
        print('     0     residual digit',file=f)

if __name__=='__main__':
    reconstruct()

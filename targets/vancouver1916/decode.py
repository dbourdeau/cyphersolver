"""Read only the two numerical cables with the published Chinese telegraph table."""
import csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
TABLE = HERE.parent / 'sunyatsen' / 'tw.csv'
def write(name, text):
    (HERE/name).write_bytes(text.encode('utf-8'))
def run():
    with TABLE.open(encoding='utf-8') as stream:
        table = {r['code']:r['character'] for r in csv.DictReader(stream)}
    used = {}
    for scan, size, padding in [(31,51,3),(22,24,4)]:
        groups = (HERE/f'scan{scan}.txt').read_text(encoding='ascii').split()
        assert len(groups)==size and all(len(g)==5 and g.isdigit() for g in groups)
        digits = ''.join(groups)
        assert digits.endswith('0603'+'0'*padding)
        stream = digits[:-padding]
        assert len(stream)%4==0
        codes = [stream[i:i+4] for i in range(0,len(stream),4)]
        text = ''.join(table[c] for c in codes)
        print(scan,len(codes),len(set(codes)),text, '+',digits[-padding:])
        rows = ['position\tfirst_digit\tcode\tcharacter']
        for i,code in enumerate(codes):
            used[code]=table[code]
            rows.append(f'{i+1}\t{i*4+1}\t{code}\t{table[code]}')
        write(f'lookup{scan}.tsv','\n'.join(rows)+'\n')
        write(f'decryption{scan}.txt',text+'\n')
    write('key.tsv','code\tcharacter\n'+''.join(f'{c}\t{used[c]}\n' for c in sorted(used)))
if __name__=='__main__':
    run()

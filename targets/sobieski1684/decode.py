"""Sobieski, 1683-1684.
python decode.py   writes decryption.txt (the unedited output of the key) and counts the words of the reading."""
import csv,pathlib,sys
H=pathlib.Path(__file__).resolve().parent
def rows(n): return list(csv.DictReader((H/n).open(encoding='utf8'),delimiter='\t'))

KEY={r['code']:r['value'] for r in rows('key.tsv')}
def run():
    out={}
    for r in rows('transcription.tsv'): out.setdefault(r['passage'],[]).append(KEY.get(r['code'],'{'+r['code']+'}'))
    return ''.join(f'{k}\t{"".join(v)}\n' for k,v in out.items())

def count():
    """Cipher words stand in « »; a word with [ ] in it is a hole."""
    import re
    tot=0;hol=0
    for name in ('reading_1684.md',):
        t=(H/name).read_text(encoding='utf8'); w=[x for m in re.findall('«(.*?)»',t,flags=re.S) for x in re.findall(r'\S*\[[^\]]*\]\S*|\S+',m) if re.search(r'\w|\[',x)]
        h=[x for x in w if '[' in x]; tot+=len(w);hol+=len(h); print(f'{name}: {len(w)-len(h)} of {len(w)} cipher words exact; holes: '+', '.join(h))
    print(f'all: {tot-hol} of {tot} = {(tot-hol)/tot:.4f}')

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    out=run(); (H/'decryption.txt').write_text(out,encoding='utf8',newline='\n'); print(out); count()

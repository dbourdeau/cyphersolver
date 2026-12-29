"""W. H. Hooper to William Jennings, 22 February 1882
python decode.py   writes decryption.txt (the unedited output of the key) and counts the words of the reading."""
import csv,pathlib,sys
H=pathlib.Path(__file__).resolve().parent
def rows(n): return list(csv.DictReader((H/n).open(encoding='utf8'),delimiter='\t'))

KEY=''.join(r['key_letter'] for r in rows('key.tsv'))
def run():
    k=0;out=[]
    for r in rows('transcription.tsv'):
        t=r['text']
        if r['type']=='cipher':
            p=''
            for c in t.upper(): p+=chr((ord(c)-ord(KEY[k%len(KEY)]))%26+65); k+=1
            t=p
        elif r['type']=='struck out': t='('+t+')'
        out.append((r['page'],r['line'],t))
    lines=[]
    for p,l,t in out:
        if lines and lines[-1][0]==(p,l): lines[-1][1].append(t)
        else: lines.append([(p,l),[t]])
    return ''.join(f'{p}.{l}\t{" ".join(t)}\n' for (p,l),t in lines)

def count():
    """Cipher words stand in « »; a word with [ ] in it is a hole."""
    import re
    tot=0;hol=0
    for name in ('reading.md',):
        t=(H/name).read_text(encoding='utf8'); w=[x for m in re.findall('«(.*?)»',t,flags=re.S) for x in re.findall(r'\S*\[[^\]]*\]\S*|\S+',m) if re.search(r'\w|\[',x)]
        h=[x for x in w if '[' in x]; tot+=len(w);hol+=len(h); print(f'{name}: {len(w)-len(h)} of {len(w)} cipher words exact; holes: '+', '.join(h))
    print(f'all: {tot-hol} of {tot} = {(tot-hol)/tot:.4f}')

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    out=run(); (H/'decryption.txt').write_text(out,encoding='utf8',newline='\n'); print(out); count()

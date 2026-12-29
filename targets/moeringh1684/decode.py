"""Moeringh to Fagel, 1681-1684.
python decode.py   writes decryption.txt (the unedited output of the key) and counts the words of the reading."""
import csv,pathlib,sys
H=pathlib.Path(__file__).resolve().parent
def rows(n): return list(csv.DictReader((H/n).open(encoding='utf8'),delimiter='\t'))

def run():
    W={};A={};S={}
    for r in rows('key.tsv'):
        if r['kind']=='switch': S[r['code']]=r['value']
        elif r['kind']=='word': W[r['code']]=r['value']
        else: A[r['alphabet'],r['code']]=r['value']
    out=[];last=None;alph='A20'
    for r in rows('transcription.tsv'):
        k=(r['letter'],r['line'])
        if k!=last: out.append([k,'',False]);last=k;alph='A20'
        t=r['sign']
        if t in S: alph=S[t];continue
        letter=(alph,t) in A
        v=A[alph,t] if letter else W.get(t,'{'+t+'}')
        o=out[-1]; o[1]+=('' if letter and o[2] else ' ')+v; o[2]=letter
    return ''.join(f'{a}  {b}\t{v.strip()}\n' for (a,b),v,_ in out)

def count():
    """Cipher words stand in « »; a word with [ ] in it is a hole."""
    import re
    tot=0;hol=0
    for name in ('reading_355-2.md', 'reading_355-101.md', 'reading_358-64.md'):
        t=(H/name).read_text(encoding='utf8'); w=[x for m in re.findall('«(.*?)»',t,flags=re.S) for x in re.findall(r'\S*\[[^\]]*\]\S*|\S+',m) if re.search(r'\w|\[',x)]
        h=[x for x in w if '[' in x]; tot+=len(w);hol+=len(h); print(f'{name}: {len(w)-len(h)} of {len(w)} cipher words exact; holes: '+', '.join(h))
    print(f'all: {tot-hol} of {tot} = {(tot-hol)/tot:.4f}')

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    out=run(); (H/'decryption.txt').write_text(out,encoding='utf8',newline='\n'); print(out); count()

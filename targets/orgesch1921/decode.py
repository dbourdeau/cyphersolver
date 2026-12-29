"""Orgesch 1921: columnar transposition with the key sentence of the file.
python decode.py   writes decryption.txt (the unedited output of the key) and counts the words of the reading."""
import csv,pathlib,sys
H=pathlib.Path(__file__).resolve().parent
def rows(n): return list(csv.DictReader((H/n).open(encoding='utf8'),delimiter='\t'))

ORDER=[int(r['order']) for r in rows('key.tsv')]
def plain(ct,n):
    w=len(ORDER);col=[None]*w;p=0
    for rank in range(1,w+1):
        c=ORDER.index(rank);l=n//w+(c<n%w);col[c]=ct[p:p+l];p+=l
    return ''.join(col[i%w][i//w] for i in range(n))
def run():
    out=''
    for r in rows('transcription.tsv'):
        ct=''.join(r['ciphertext'].split()).lower();n=int(r['letters_in_heading'])
        # Chi. 105: the heading says 105 letters, 95 are typed; ten places left empty after letter 50
        if len(ct)<n: ct=ct[:50]+'.'*(n-len(ct))+ct[50:]
        assert len(ct)==n
        out+=r['message']+'\t'+plain(ct,n)+'\n'
    return out

def count():
    """Cipher words stand in « »; a word with [ ] in it is a hole."""
    import re
    tot=0;hol=0
    for name in ('reading_chi196.md', 'reading_chi258.md', 'reading_chi105.md', 'reading_chi114.md'):
        t=(H/name).read_text(encoding='utf8'); w=[x for m in re.findall('«(.*?)»',t,flags=re.S) for x in re.findall(r'\S*\[[^\]]*\]\S*|\S+',m) if re.search(r'\w|\[',x)]
        h=[x for x in w if '[' in x]; tot+=len(w);hol+=len(h); print(f'{name}: {len(w)-len(h)} of {len(w)} cipher words exact; holes: '+', '.join(h))
    print(f'all: {tot-hol} of {tot} = {(tot-hol)/tot:.4f}')

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    out=run(); (H/'decryption.txt').write_text(out,encoding='utf8',newline='\n'); print(out); count()

"""Apply key.tsv to every transcription and count the words. python -X utf8 decode.py [--check]. Standard library only.
{..} = in clear, [..] = damaged or doubtful sign, ' and ` = marks without a letter value. words.tsv says which words count as read."""
import csv,pathlib,re,sys
H=pathlib.Path(__file__).resolve().parent
K=dict(l.split('\t')[:2] for l in (H/'key.tsv').read_text(encoding='utf8').splitlines() if l and l[0]!='#' and not l.startswith('sign\t'))
SEP='-'; MARKS=''
def sign(s): return ''.join(K[p] for p in s.split('+')) if '+' in s else K[s]
def word(w):
    w=re.sub(r'[\[\]'+MARKS+r']','',w).strip('.,:^') if not SEP else re.sub(r'[\[\]]','',w)
    return ''.join(sign(s) for s in (w.split(SEP) if SEP else w))
def words(t): return re.sub(r'\{.*?\}','',re.sub(r'(?m)^#.*$','',t)).split()
rows=list(csv.reader((H/'words.tsv').read_text(encoding='utf8').splitlines()[1:],delimiter='\t'))
N=R=0
for p in sorted(H.glob('transcription*.txt')):
    d=p.stem[14:]; w=words(p.read_text(encoding='utf8')); r=[x for x in rows if x[0]==(d or '-')]
    out='# Output of key.tsv for %s, not corrected.\n\n'%p.name+' '.join(map(word,w))+'\n'; q=H/('decryption%s.txt'%p.stem[13:])
    if '--check' in sys.argv: assert q.read_text(encoding='utf8')==out,q
    else: open(q,'w',encoding='utf8',newline='\n').write(out)
    assert [x[2] for x in r]==w and [x[3] for x in r]==[word(x) for x in w],(d,[(a[2],b) for a,b in zip(r,w) if a[2]!=b])
    ok=sum(x[5]=='read' for x in r); N+=len(r); R+=ok; print(f'{d or "text"}: {len(r)} cipher words, {len(r)-ok} holes, {ok/len(r):.4f}')
print(f'all: {R} of {N} cipher words, {R/N:.4f}')

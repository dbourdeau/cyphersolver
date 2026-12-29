"""Apply key.tsv to transcription.txt. python decode.py [--check]. Standard library only."""
import csv,pathlib,re,sys
H=pathlib.Path(__file__).resolve().parent
K=list(csv.DictReader(open(H/'key.tsv',encoding='utf8'),delimiter='\t'))
WORD={r['cipher']:r['form read'] for r in K if r['kind']=='word'}
PAIR={r['cipher']:r['cell'] for r in K if r['kind']=='letter'}
for r in K:
    g=r['cipher']
    if r['kind']=='word': assert (int(r['page']),int(r['line']),int(r['column']))==(int(g[:2])-1,int(g[2:4]),(int(g[4])+4)%10),g
def decode():
    t=re.sub(r'(?m)^#.*$|\{[^}]*\}','',(H/'transcription.txt').read_text(encoding='utf8'))
    out,run=[],''
    for g in re.findall(r'\d+',t)+['00000']:
        if len(g)<5: run+=g; continue
        if run: out.append(''.join(PAIR[run[i:i+2]] for i in range(0,len(run),2))); run=''
        if g!='00000': out.append(WORD[g])
    return out
if __name__=='__main__':
    o=decode(); s='# Output of key.tsv: one word for each five-figure group, and two words spelled in letter pairs.\n\n'+' '.join(o)+'\n'
    if '--check' in sys.argv: assert (H/'decryption.txt').read_text(encoding='utf8')==s; print(len(o),'words, 0 holes; decryption.txt same')
    else: open(H/'decryption.txt','w',encoding='utf8',newline='\n').write(s)

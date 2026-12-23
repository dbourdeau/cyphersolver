"""Final decisions = second reader's, with the changes stated here; writes lecture/final.tsv, lecture/reading.md, lecture/share.tsv"""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from eck import *
L=H+'/lecture/'
R=list(csv.DictReader(open(L+'tokens.tsv'),delimiter='\t')); B={(r['id'],r['pos']):r['decision'] for r in csv.DictReader(open(L+'pour_lecteur2/reader2.tsv'),delimiter='\t')}
CH={('21-43','abolishing'):'plain',('21-52','Anchor'):'hole',}
# Words corrected on the ledger images after the two readings (key word, meaning); both readers had marked the first two as holes
IMG={('21-74','gander'):('Gender','has (or have) not'),('20-13','Foster','38'):('Fowler','17th')}
TXT={'21-94':(' 2 grieve[',' V grieve['),'21-72':('] visions jingle[','] views jingle[')}
HEAD={'21-56':('Mar 30 1866','Nov 30 1866')}   # heading, see NOTES.md, Transcription doubts
F={}
with open(L+'final.tsv','w') as o:
    o.write('id\tpos\tword\tdecision\tmeaning\n')
    for r in R:
        k=(r['id'],r['pos']); d=CH.get((r['id'],r['word']),B.get(k,'code'))
        c=IMG.get((r['id'],r['word'])) or IMG.get((r['id'],r['word'],r['pos']))
        if c: d='code'; r=dict(r,word=c[0],meaning=c[1],suffix='')
        F[k]=(d,r)
        o.write('\t'.join([*k,r['word'],d,r['meaning']+('+'+r['suffix'] if r['suffix'] else '') if d=='code' else ''])+'\n')
P={'comma':',','semicolon':';','period':'.','interrogation':'?','quotation':'"','parenthesis':'()'}
sh=open(L+'share.tsv','w'); sh.write('id\tcode_words\tholes\tshare\n'); md=open(L+'reading.md','w'); tot=hol=0; low=[]
md.write("# Telegrams in Cipher Book No. 5, decoded\n\nOrdinary words are the ledger's. **Bold** = meaning of a code word in the book (mssEC 51); `+ed` = suffix written on the code word; [?word] = not resolved. Clerks' split words and puns are left as written (tooth = to the, Canby = can be, 'ment = -ment, Toby = to be). Words after the signature are padding.\n")
for b in open(L+'ledger_text.txt').read().strip().split('\n\n'):
    h,t=b.split('\n'); i=h.split()[1]
    if i in HEAD: assert HEAD[i][0] in h; h=h.replace(*HEAD[i])
    if i in TXT: assert TXT[i][0] in t; t=t.replace(*TXT[i])
    md.write(f"\n### {h[3:]}\n\n"); out=[]
    for w in t.split():
        m=re.match(r"(.*?)\[(\d+)\]$",w)
        if not m: out.append(w); continue
        d,r=F[i,m[2]]
        if d=='plain': out.append(m[1])
        elif d=='hole': out.append(f"[?{r['word']}]")
        else:
            x=r['meaning']; tail=re.search(r"[^A-Za-z']*$",m[1])[0]
            out.append(P[x] if x in P else '**'+x+('+'+r['suffix'] if r['suffix'] else '')+'**'+tail)
    md.write(re.sub(r' ([,;.?])(?= |$)',r'\1',' '.join(out))+'\n')
    c=sum(1 for k,(d,_) in F.items() if k[0]==i and d=='code'); z=sum(1 for k,(d,_) in F.items() if k[0]==i and d=='hole'); tot+=c+z; hol+=z
    s=c/(c+z); sh.write(f'{i}\t{c+z}\t{z}\t{s:.3f}\n')
    if s<.95: low.append((i,c+z,z,round(s,3)))
print(len(F),'numbered;',tot,'code words,',hol,'holes, share',round((tot-hol)/tot,4)); print('below .95',low)

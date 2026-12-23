"""verify_table.py: for every candidate (word, meaning) lists each BUILD occurrence as PROOF (meaning stands in the aligned print at that
place), AGAINST (aligned, but other words stand there), CLEAR (the same word stands in the print), or UNPLACED (no reliable alignment)."""
import sys,csv,re,difflib,collections; sys.path.insert(0,'output/cipher_no10_2026-12-22')
from ledger import *; import align
O='output/cipher_no10_2026-12-22/'
R={r['id']:r for r in csv.DictReader(open(O+'scores.tsv'),delimiter='\t')}; TT={t['id']:t for n in ('mssEC16','mssEC22') for t in telegrams(n)}
EX={l.split('\t')[0] for l in open(O+'excluded_copies_of_held.tsv')}
def segs(w,win):
    """for each ledger word position the printed words that stand there, or None"""
    bl=[b for b in difflib.SequenceMatcher(None,w,win,autojunk=False).get_matching_blocks()]
    big=[b for b in bl if b.size>=2]
    if not big: return [None]*len(w)
    f,l=big[0],big[-1]; keep=[b for b in bl if b.size and f.a<=b.a<=l.a]; out=[None]*len(w)
    for p in range(len(w)):
        if p<f.a: out[p]=('head',' '.join(win[max(0,f.b-24):f.b]))
        elif p>=l.a+l.size: out[p]=('tail',' '.join(win[l.b+l.size:l.b+l.size+12]))
        else:
            for i,b in enumerate(keep):
                if b.a<=p<b.a+b.size: out[p]=('same',w[p]); break
                if i+1<len(keep) and b.a+b.size<=p<keep[i+1].a:
                    s=win[b.b+b.size:keep[i+1].b]; out[p]=('mid',' '.join(s)) if len(s)<=14 else None; break
    return out
def date(t):
    m=re.search(r"\b(Jan|Feb|Ma?r?c?h|Mar|Apr|Apl|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|Novr|Decr)[a-z]*\W{0,3}(\d{1,2})",' '.join(t['text'].split('\n')[:4]),re.I); return m.group(0) if m else ''
C=[]
for l in open(O+'candidates.txt'):
    a=l.rstrip('\n').split('|',2)
    if len(a)==3: C.append((a[0].split(),a[1],re.compile(a[2])))
if __name__=='__main__':
    build=[i for i,r in R.items() if r['book']=='10' and r['set']!='held' and i not in EX and float(r['coverage'])>=.35]
    use=collections.defaultdict(list)
    for i in build:
        w=align.norm(TT[i]['text']); f=align.find(w)[0]
        for p,s in enumerate(segs(w,f[3])): use[w[p]].append((i,p,s,f[1],' '.join(w[max(0,p-2):p+3])))
    rows=[]
    for ws,mean,rx in C:
        for x in ws:
            pr,ag,cl,un=[],[],[],[]
            for i,p,s,v,ctx in use.get(x,()):
                if s is None: un.append(i)
                elif s[0]=='same': cl.append(i)
                elif rx.search(s[1]) : pr.append((i,s[0]))
                elif s[0]=='mid' and s[1]: ag.append(f'{i}[{ctx} > {s[1][:60]}]')
                else: un.append(i)
            rows.append((x,mean,len({i for i,_ in pr}),len(pr),' '.join(dict.fromkeys(i for i,_ in pr)),len(ag),' ; '.join(ag),len(cl),len(un)))
    csv.writer(open(O+'verify.tsv','w'),delimiter='\t').writerows([('word','meaning','telegrams','places','proof','against','against_text','clear','unplaced')]+rows)
    for r in rows: print(r[0],'|',r[1],'|',r[2],r[3],'| ag',r[5],r[6][:230],'| cl',r[7],'un',r[8])

"""Re-derive H1 on the same alignment (data/H_align_7150.tsv) with each group replaced by its settled reading
(data/settled_7150.tsv); unsettled groups dropped. Writes data/H1r_hong_key.tsv."""
import csv, collections
al=list(csv.DictReader(open('data/H_align_7150.tsv',encoding='utf8'),delimiter='\t'))
st={}
for r in csv.DictReader(open('data/settled_7150.tsv',encoding='utf8'),delimiter='\t'):
    if r['B_row']: st[(r['page'].lstrip('0'),r['B_row'],r['B_col'])]=r
votes=collections.defaultdict(collections.Counter)
for a in al:
    if not a['gi'] or a['char'] in ('-',''): continue
    s=st.get((a['page'].lstrip('0'),a['row'],a['col']))
    if not s or s['status']=='DIFF' or '?' in s['settled']: continue
    votes[a['char']][s['settled']]+=1
cc=collections.defaultdict(list)
for ch,c in votes.items():
    code,n=c.most_common(1)[0]; cc[code].append((n,ch,sum(c.values())))
H1={}
for l in open('frozen/H1_hong_key.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('char'): continue
    f=l.rstrip('\n').split('\t'); H1[f[1]]=f[0]
with open('data/H1r_hong_key.tsv','w',encoding='utf8') as f:
    f.write('# H1r (round 3): H1 re-derived on the SAME alignment as H1 (data/H_align_7150.tsv, clear text unchanged after the second transcription of the print) with each group replaced by its SETTLED reading (readers B and D, A on 7 disputes; hong/data/settled_7150.tsv); unsettled groups dropped. Grade A = the character has 2+ occurrences all giving this code, B = one occurrence. Column h1 = the frozen H1 entry for the code.\n')
    f.write('char\tcode\tgrade\toccurrences\tcollision\th1\n')
    for code,lst in sorted(cc.items()):
        lst.sort(reverse=True); n,ch,tot=lst[0]
        f.write(f"{ch}\t{code}\t{'A' if n>=2 and n==tot else 'B'}\t{n}\t{','.join(c for m,c,t in lst[1:])}\t{H1.get(code,'')}\n")
print(len(cc))

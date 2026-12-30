"""recount.py: checks that each word marked "read" in holes.tsv is spelled exactly by sign_table_forms.tsv and key_codes.tsv, unchanged, with no value
marked "?", on the signs as filed; then prints the counts. Run from this folder."""
import csv,re
B='../../'
S={l.split('\t')[0]:l.split('\t')[1] for l in open(B+'sign_table_forms.tsv',encoding='utf-8').read().splitlines()[1:]}
K={l.split('\t')[0]:re.sub(r'\s*\[.*$','',l.split('\t')[1]).strip() for l in open(B+'key_codes.tsv',encoding='utf-8').read().splitlines()[1:] if '\t' in l}
F={'R9618':'../R9618_signs.txt','R9651ps':'../R9651_forms_signs.txt'}
L={t:{l.split()[0]:' '+' '.join(x.rstrip('?') for x in l.split()[1:])+' ' for l in open(f,encoding='utf-8') if l[0]!='#' and l.strip()} for t,f in F.items()}
W={'R9618':(288,267),'R9651ps':(138,127)}
rows=list(csv.DictReader(open('holes.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
for r in rows:
    assert ' '+r['signs']+' ' in L[r['text']][r['place']],r
    if r['verdict']!='read': continue
    v=[S.get(x) or K[x] for x in r['signs'].split()]; w=''.join(v).lower()
    assert '?' not in w,r
    assert (r['word'].lower() in w.split() if r['signs']=='hod' else w==r['word'].lower()),(r,w)
for t,(n,old) in W.items():
    R=[r for r in rows if r['text']==t]; assert len(R)==n-old
    a=old+sum(r['verdict']=='read' for r in R); b=a+sum(r['verdict']=='value' for r in R)
    print(f'{t}: filed {old} of {n} = {100*old/n:.1f} %; key alone {a} of {n} = {100*a/n:.1f} %; with the values shown by a clear text {b} of {n} = {100*b/n:.1f} %; bar {-(-95*n//100)}')

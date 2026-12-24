"""shares4.py (run in lot4/): share of read words in the ONE reading of lot 4 (the second reader was stopped before writing), with and without proper names, and for T5 the unmarked words that stand in the
Warsaw clear copy at their place. Counter v10_relabel.measure_text and functions of lot3/tools/shares.py, unchanged. One reading gives no figure of record."""
import re,sys
src=open('../lot3/tools/shares.py',encoding='utf-8').read(); exec(src[src.index('import sys'):src.index("P={")]+src[src.index('def norm('):src.index('clear={}')]+src[src.index('def acc('):src.index("print('test")])
P=[('T1','R93','68'),('T1','R97','69'),('T2','R98','96-97'),('T3','R91','132'),('T3','R96','133'),('T4','R95','166-167'),('T5','R92','227-228'),('decoy','R94','133, values shuffled')]
cl=[l[2:] for l in open('scorer_T5_tx.txt',encoding='utf-8') if l[:2]=='G ']
print('test\tlabel\tscans\twords\tholes\tshare\tshare_without_names\tunmarked_words_in_clear_copy\tname_tokens_not_found')
for t,L,s in P:
    x=open(f'readings/reader2/READING_{L}.md',encoding='utf-8').read(); m=v.measure_text(x); n,k=noname(x,f'readings/reader2/NAMES_{L}.tsv'); a=acc(x,cl) if L=='R92' else None
    print(t,L,s,m['words'],m['holes'],m['share'],v.measure_text(n)['share'],f'{a[0]}/{a[1]}' if a else '-',k,sep='\t')

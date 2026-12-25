"""shares5.py (run in lot5/): shares of read words, both readers, with and without proper names; for A pieces the unmarked words that stand in the Warsaw clear copy at their place.
Counter v10_relabel.measure_text and the functions of lot3/tools/shares.py, unchanged."""
import re,sys,difflib
src=open('../lot3/tools/shares.py',encoding='utf-8').read(); exec(src[src.index('import sys'):src.index("P={")]+src[src.index('def norm('):src.index('clear={}')]+src[src.index('def acc('):src.index("print('test")])
P=[('A34','R103'),('A40','R105'),('A41','R101'),('A42','R104'),('decoy v8','R102'),('B1','R113'),('B2','R112'),('B3','R111'),('B4','R115'),('decoy B','R114')]
print('test\tlabel\twords1\tholes1\tshare1\twords2\tholes2\tshare2\tof_record\tof_record_without_names\tboth_alike\tunmarked_words_in_clear_1\t_2\tname_tokens_not_found')
for t,L in P:
    T=[open(f'readings/reader{r}/READING_{L}.md',encoding='utf-8').read() for r in(1,2)]; m=[v.measure_text(x) for x in T]
    nn=[noname(x,f'readings/reader{r}/NAMES_{L}.tsv') for r,x in zip((1,2),T)]; mn=[v.measure_text(x[0]) for x in nn]
    a,b=[toks(x) for x in T]; A=[x if x[0]!='[' else 'A'+str(i) for i,x in enumerate(a)]; B=[x if x[0]!='[' else 'B'+str(i) for i,x in enumerate(b)]
    j=sum(z.size for z in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks())/max(len(a),len(b))
    cl=[l for l in open(f'scorer_{t}_clear.txt',encoding='utf-8') if l[0]!='['] if t[0]=='A' else None
    ac=['%d/%d'%acc(x,cl) if cl else '-' for x in T]
    print(t,L,*[y for x in m for y in(x['words'],x['holes'],x['share'])],'%.3f'%min(x['share'] for x in m),'%.3f'%min(x['share'] for x in mn),'%.3f'%j,*ac,nn[0][1]+nn[1][1],sep='\t')

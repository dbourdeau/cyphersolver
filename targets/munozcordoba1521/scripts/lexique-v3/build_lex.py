import re
F=[l.split('\t') for l in open('corpus_freq.tsv').read().split('\n') if l]
W=set()
for w,n in F:
    n=int(n)
    if len(w)==1 and w not in 'aeoy': continue
    if n>=2 or len(w)>=4: W.add(w)
# abréviations usuelles de la chancellerie castillane (q̃ = que, v.s. = vuestra señoría…), écrites sans signe d'abréviation
ABR='q qe qn qs vs vss vm vmd vmt vra vro vras vros sr sra sa pa pr pq porq qdo qto qta mrd mdo dho dha dhos dhas ntro ntra nro nra xpo xpianos sto sta mag magd md cto ql qles'.split()
W|=set(ABR)
open('lexique_corpus_1500_1530.txt','w').write('\n'.join(sorted(W))+'\n'); print(len(W))

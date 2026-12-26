# Merge every no*-alignment.tsv into one key: number, value(s), conf, letters and positions. Writes karlsruhe-key.tsv.
import glob, os, collections
D=os.path.dirname(os.path.abspath(__file__))
K=collections.defaultdict(lambda: {'v':collections.Counter(),'c':set(),'w':[]})
for f in [os.path.join(D,x) for x in ('no1807-alignment.tsv','no4-alignment.tsv','no7-alignment.tsv')]:   # the three Karlsruhe letters (was a glob, which now also finds A and B)
    let=os.path.basename(f).split('-')[0]
    for l in open(f):
        if l.startswith('#') or not l.strip(): continue
        i,nums,word,conf=l.rstrip('\n').split('\t'); n=nums.split()
        if len(n)==1 and conf in 'sl':
            k=int(n[0].rstrip('-?')); K[k]['v'][word.split(' (')[0]]+=1; K[k]['c'].add(conf); K[k]['w'].append(f"{let}@{i}")
        elif len(n)>1 and conf in 'sl':
            for j,x in enumerate(n):
                k=int(x.rstrip('-?'))
                if k not in K: K[k]['w'].append(f"{let}@{int(i)+j} in '{word}'")
out=['# Karlsruhe legation code (Gronovius, 1808): values from the hand alignments of the typed letters with the ministry\'s decipherments.',
     '# number <tab> value(s) <tab> conf (s/l, from the alignments) <tab> where (letter@group index). Numbers seen only inside a multi-group word are listed with that word and no value.']
for k in sorted(K):
    e=K[k]; out.append(f"{k}\t{' / '.join(w for w,_ in e['v'].most_common())}\t{''.join(sorted(e['c']))}\t{', '.join(e['w'])}")
open(os.path.join(D,'karlsruhe-key.tsv'),'w').write('\n'.join(out)+'\n')
print(sum(1 for k in K if K[k]['v']),'numbers with a value;',sum(1 for k in K if not K[k]['v']),'only inside multi-group words')

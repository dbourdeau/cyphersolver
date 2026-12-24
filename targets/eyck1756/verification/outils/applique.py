# usage : applique.py key.tsv transcription.txt nom > decryption ; key.tsv groupe par groupe, rien corrige
import sys
K={}
for l in open(sys.argv[1],encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if c[0].isdigit(): K[c[0]]=(c[1],c[2])
print(f"# key.tsv applied group by group to transcription/{sys.argv[2].split('/')[-1]}, nothing corrected. | between groups; (b) after a value = grade B; [n] = no value; / = group without letters.")
for l in open(sys.argv[2],encoding='utf-8'):
    if l.startswith('# BayHStA') or l.startswith('# Bayer'): continue
    if l[0]=='#': print(l.rstrip()); continue
    o=[]
    for n in l.split():
        if n not in K: o.append(f'[{n}]'); continue
        g,v=K[n]; o.append(('/' if v=='(nul)' else v)+(' (b)' if g=='B' else ''))
    print(' | '.join(o))

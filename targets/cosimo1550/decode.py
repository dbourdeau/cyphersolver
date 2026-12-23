import os
d=os.path.dirname(os.path.abspath(__file__))
K=dict(l.split('\t')[:2] for l in open(d+'/key.tsv',encoding='utf-8').read().splitlines()[1:])
for l in open(d+'/transcription.txt',encoding='utf-8'):
    if l[0]!='#':
        n,*g=l.split(); print(n+'  '+' '.join('·' if x.endswith('*') else x if x=='[..]' else K[x.rstrip('?')].replace(' ?','') for x in g))

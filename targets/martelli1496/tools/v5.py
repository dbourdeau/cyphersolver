import re
T=open('trans5.txt',encoding='utf8').read()
# corrections: (line, old, new); % = joined o-o as ONE sign; G = figure-eight, g = epsilon shape
C=[(4,'f#qQwkl','f#Qqwkl'),(4,'wgoOLqQWE','wGoOLQqWE'),(5,'BTqy+CREvvh','BTQy+CRE%h'),(6,'hdqLWqwvvz','hdQLWqw%z'),
(9,'CREvvh','CRE%h'),(11,'8Lwvvo','8Lw%o'),(11,'oMq+','oMQ+'),(11,'yEvvhh','yE%hh'),(11,'HyhvvEE','Hyh%EE'),(12,'MqLwM','MQLwM'),
(16,'CREvvh','CRE%h'),(18,'iMqh','iMQh'),(19,'8+qL','8+QL'),(20,'iMqhrL','iMQhrL'),(20,'n8+qL','n8+QL'),(20,'dO8iMq','dOoiMq'),
(23,'EnkTqoW','EnxTQoW'),(24,'qkzS','qgzS'),(26,'dqTMl','dQTMl')]
L=[]
for ln in T.splitlines():
    n=int(ln.split('.')[0])
    for a,o,w in C:
        if a==n and o in ln: ln=ln.replace(o,w,1)
        elif a==n and o not in ln: print('NOT FOUND',a,o)
    L.append(ln)
open('trans6.txt','w',encoding='utf8').write('\n'.join(L)+'\n')
K=dict(zip('#+8BCEHLMOQRTVWadfgGhiklnopqrvwxyz%',"oalpbioethrreudqcmtzisdomalepunpfac")); K.update(A='tt',S='·',u='·',Y='?')
tot=0
for ln in L:
    out=''
    for t in re.split(r'(\[[^\]]*\])',ln[ln.index('.')+1:]):
        out+= t if t.startswith('[') else ''.join(K.get(c,c) for c in t)
    print(ln.split('.')[0]+'.',out.strip())
open('key5.tsv','w',encoding='utf8').write('sign\tletter\n'+''.join(f'{a}\t{b}\n' for a,b in sorted(K.items())))

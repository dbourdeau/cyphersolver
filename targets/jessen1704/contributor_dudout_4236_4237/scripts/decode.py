"""Apply key_jessen1704.tsv unedited to prereg/transcription_consensus.txt. [n]=no value, ?=transcribers disagree."""
import re
key={}
for l in open('t_key_jessen1704.tsv'):
    if l.startswith('#') or l.startswith('code\t') or not l.strip(): continue
    c,v,lat,src=l.rstrip('\n').split('\t'); key[c]=v
out=[]
for l in open('prereg/transcription_consensus.txt'):
    if l.startswith('#'): continue
    img,pg,t=l.rstrip('\n').split('|',2); o=[]
    for g in t.split():
        if g.startswith('[bar'): continue
        o.append(key.get(g,'?' if g=='?' else '['+g+']'))
    out.append(f'{img} {pg}: '+' '.join(o))
open('decryption_4236_4237.txt','w').write('\n'.join(out)+'\n')

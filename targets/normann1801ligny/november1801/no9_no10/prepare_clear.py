"""Mechanical preparation of a clear copy for measure3.py: every line gets a number and a tab, struck text (~~..~~) and the marks ^ (?) are dropped,
'=' at a line end or line start (word division) is dropped. Headings (##) stay headings. The parts of page 39D are the clear of the enclosure (view 40).
usage: python3 prepare_clear.py in.txt out.txt [only|without]   only / without = only page 39D / all but page 39D"""
import re,sys,unicodedata
t=unicodedata.normalize('NFC',open(sys.argv[1],encoding='utf8').read()); t=re.sub(r'~~.*?~~','',t,flags=re.S).replace('^','').replace('(?)','')
mode=sys.argv[3] if len(sys.argv)>3 else ''; o=[];page='';n=0
for l in t.split('\n'):
    if l.startswith('##'): page=l
    if mode=='only' and '39D' not in page or mode=='without' and '39D' in page: continue
    if l.startswith('#') : o.append(l); continue
    if l.strip(): n+=1; o.append(f'{n}\t{l.strip().strip("=")}')
open(sys.argv[2],'w',encoding='utf8').write('\n'.join(o)+'\n')

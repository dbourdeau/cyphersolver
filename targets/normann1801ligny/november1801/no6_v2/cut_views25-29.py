"""Cuts the first copy of the cipher and the clear to views 25-29 for ../no3_test/measure3.py (needs no reading: speaker at N6-02.22 to the end of N6-11.3).
usage, from this folder: python3 cut_views25-29.py cipher_out.txt clear_out.txt"""
import re,sys
out=[];page='';n=0;on=False
for l in open('../no6_no7/frozen/Nr6-chiffre.txt',encoding='utf8').read().splitlines():
    if l.startswith('## '): page=l.split()[2];n=0
    elif l.strip() and l[0]!='#':
        n+=1
        if (page,n)==('N6-02',22): on=True
        if (page,n)==('N6-11',4): break
        if on: out.append(re.sub(r'\{clair:([^}]*)\}',r'{\1}',l))
open(sys.argv[1],'w',encoding='utf8').write('\n'.join(out)+'\n')
c=open('clear_views24-30.txt',encoding='utf8').read(); c=c[c.index('## 25G'):c.index('## 30G')]
c=re.sub('~~.*?~~','',c)
open(sys.argv[2],'w',encoding='utf8').write(''.join(f'c\t{l}\n' for l in c.splitlines() if l and l[0]!='#'))

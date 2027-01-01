"""Applies key.tsv to a prepared cipher copy, line by line, unedited. The clear of the sheet stays, in braces. Code words in capitals.
<x?> group without a value; <x:0> group without a value of the null classes ba. bb. ca. ql. rs.
usage: python3 decode_copy.py key.tsv cipher.txt"""
import re,sys
k={l.split('\t')[0]:l.split('\t')[2] for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:]}
tot=known=0
for l in open(sys.argv[2],encoding='utf8').read().splitlines():
    if not l.strip() or l[0]=='#': print(l); continue
    o=''
    for x in re.findall(r'\{[^}]*\}|[^\s;/:,]+',l.replace('[?]','')) :
        if x[0]=='{': o+=' '+x+' '; continue
        y=x.strip('.').lower(); y={'iii':'111'}.get(y,y)
        if not re.search('[a-z0-9]',y): continue
        tot+=1
        if y in k: known+=1; o+=k[y] if y.isdigit() else f' {k[y].upper()} ' if k[y] else ' '
        else: o+=f' <{y}:0> ' if re.fullmatch('(ba|bb|ca|ql|rs).',y) else f' <{y}?> '
    print(re.sub(' +',' ',o).strip())
print(f'# groups {tot}, in the key {known} ({known/tot:.1%})')

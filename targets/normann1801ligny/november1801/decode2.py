"""Apply key.tsv to a cipher copy of the later dispatches; one output line per line of the copy.
usage: python3 decode2.py key.tsv cipher.txt     {..} = words in clear on the sheet, not copied; <x?> = group not in the key; WORDS from codes in capitals; [?] of the copy is dropped"""
import re,sys
k={}
for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:]:
    c,kd,v=l.split('\t')[:3]; k[c]=v
known=tot=0
for l in open(sys.argv[2],encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    o=''
    for x in re.findall(r'\[[^\]]*\]|[^\s;/:,]+',l.replace('[?]','')):
        if x[0]=='[': o+=' {..} ' if x.startswith('[clair') else ' '; continue
        y=x.strip('.').rstrip('.')
        if not re.search('[A-Za-z0-9]',y): continue
        y=y if y.isdigit() else y.lower().replace('ij','y') if y.lower().replace('ij','y') in k and y not in k else y; tot+=1
        if y in k: known+=1; o+=k[y] if y.isdigit() else (' '+k[y].upper()+' ' if k[y] else ' ')
        else: o+=f' <{y}?> '
    print(re.sub(' +',' ',o).strip())
print(f'# groups {tot}, in the key {known} ({known/tot:.1%})')

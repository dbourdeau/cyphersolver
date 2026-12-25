"""Apply key.tsv to a cipher copy that keeps the words in clear. usage: python3 decode4.py key.tsv cipher.txt
one line per line of the copy; {..} words in clear as copied; CAPITALS words from codes; <x> group not in the key; code groups in ba. bb. ca. ql. rs. without a value are taken as nulls;
y copied as ij is accepted; iii = 111; [?] of the copy is dropped; u and v are one letter in the cipher (written w or u as in the key)"""
import re,sys
k={l.split('\t')[0]:l.split('\t')[2] for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:]}
n=v=0; nul=0
for l in open(sys.argv[2],encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('## '): print('\n'+l); continue
    if l[:1]=='#' or not l.strip(): continue
    o=''
    for x in re.findall(r'\{(?:[^{}])*\}|\[[^\]]*\]|[^\s;/:,]+',l.replace('[?]','')):
        if x[0]=='{': o+=' {'+x.strip('{}').replace('clair:','').strip()+'} '; continue
        if x[0]=='[': continue
        y=x.strip('.').lower();
        if not re.search('[a-z0-9]',y): continue
        if y=='iii': y='111'
        if y not in k and y.replace('ij','y') in k: y=y.replace('ij','y')
        n+=1
        if y in k: v+=1; o+=k[y] if y.isdigit() else (' '+k[y].upper()+' ' if k[y] else '')
        elif re.fullmatch('(ba|bb|ca|ql|rs).',y): nul+=1
        else: o+=f' <{y}> '
    print(re.sub(' +',' ',o).strip())
print(f'# groups {n}, in the key {v} ({v/n:.1%}), taken as class nulls {nul}')

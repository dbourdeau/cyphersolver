"""own.py OWN.tsv LETTER... : the sealed key with our own values (numbers solved from the cipher alone) -> words as the writer's commas divide them"""
import sys,re,csv
K={r['code']:(r['value'],r['series']) for r in csv.DictReader(open('freeze/key.tsv',encoding='utf-8'),delimiter='\t')}
O=dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[1],encoding='utf-8') if l.strip())
for k in sys.argv[2:]:
    for l in open(f'settled/{k}.txt',encoding='utf-8'):
        m=re.match(r'(\S+\.\d\d): (.*)$',l)
        if not m: continue
        o=''
        for t in re.findall(r'"[^"]*"|\S+',m[2]):
            if t[0]=='"': o+=' {'+t.strip('"')+'} '; continue
            s=t.strip('.,;:'); p=t[len(s):] if t.startswith(s) else ''
            if s in O: o+=O[s]
            elif s in K: o+=K[s][0] if K[s][1]=='letter' else f' {K[s][0]} '
            else: o+=f'({s})'
            if ',' in p or ':' in p or ';' in p: o+=' '
        print(m[1]+': '+re.sub(' +',' ',o).strip())

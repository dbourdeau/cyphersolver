"""usage: decode.py KEY CIPHER : remplace chaque nombre par sa valeur ; <n> = sans valeur ; [ ] = clair"""
import sys,re
key={p[0]:p[1] for p in (l.rstrip('\n').split('\t') for l in open(sys.argv[1])) if p[0].isdigit()}
for l in open(sys.argv[2]):
    if l[0]=='#': print(l,end=''); continue
    o='';d=0
    for t in re.findall(r'\[|\]|[^\s\[\]]+',l):
        if t.isdigit() and not d: o+=key.get(t,'?') if key.get(t,'?')!='?' else f'<{t}>'
        elif t=='[': d=1; o+=' ['
        elif t==']': d=0; o=o.rstrip()+'] '
        else: d=1; o+=t+' '
    print(o)

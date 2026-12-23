"""Sign by sign: blind_shapes.txt (shape names, no values) against ../A_signs_reader1.txt (WAINUT's names)."""
import re,collections
old=[l.split('\t')[1].split() for l in open('../A_signs_reader1.txt',encoding='utf8') if re.match(r'A\d\d\t',l)]
new=[re.sub(r'(^| )n -o( |$)',r'\1n-o\2',' '.join(l.split()[1:])).split() for l in open('blind_shapes.txt',encoding='utf8') if l[0]!='#']
assert [len(a) for a in old]==[len(b) for b in new]
m=collections.defaultdict(lambda:collections.defaultdict(list));inv=collections.defaultdict(set);n=s=0
for i,(a,b) in enumerate(zip(old,new),1):
    for j,(x,y) in enumerate(zip(a,b),1):
        assert (x=='/')==(y=='/')
        if x=='/':s+=1;continue
        n+=1;m[y][x].append(f'A{i:02}.{j}');inv[x].add(y)
print('signs',n,'sentence strokes',s,'| sign types: first reader',len(inv),'blind',len(m))
print('blind shapes that cover two names of the first reader:')
for y,v in m.items():
    if len(v)>1:print(' ',y,{x:p if len(p)<6 else len(p) for x,p in v.items()})
print('names of the first reader split by the blind reader:')
for x,v in inv.items():
    if len(v)>1:print(' ',x,{y:m[y][x] if len(m[y][x])<6 else len(m[y][x]) for y in v})

"""python scripts/words.py   -> decode.txt (key output, sign by sign) and the count of cipher words; checks words.tsv against runs.tsv and reading.md"""
import pathlib,re,collections
H=pathlib.Path(__file__).resolve().parent.parent
rd=lambda f:[l.rstrip('\n').split('\t') for l in open(H/f,encoding='utf8') if l[0]!='#']
runs={r[0]:[t.split('=') for t in r[2].split()] for r in rd('runs.tsv')}
words=[(r,w,int(n),s,b) for r,w,n,s,b in rd('words.tsv')]
used=collections.Counter()
for r,w,n,s,b in words: used[r]+=n
assert all(used[r]==len(t) for r,t in runs.items()),'words.tsv does not cover every sign once'
# the cipher words of reading.md, in order, against words.tsv
text=open(H/'reading.md',encoding='utf8').read().split('## Text')[1].split('## Translation')[0]
flat=lambda s:re.sub(r'[^\w?\[\]]','',s.lower())
a=flat(re.sub(r'\{[^}]*\}','',''.join(re.findall(r'\*\*(.+?)\*\*',text))))
b=flat(''.join({'read':w,'doubtful':f'[?{w}]','open':'[?]'}[s] for r,w,n,s,_ in words))
assert a==b,'reading.md and words.tsv differ'
with open(H/'decode.txt','w',encoding='utf8',newline='\n') as f:
    f.write('# value of every sign, from runs.tsv; [?x] = value not sure; [n] = number n without a value\n')
    for r,t in runs.items(): f.write(r+'\t'+' '.join(f'[{n}]' if v=='.' else f'[?{v[:-1]}]' if v[-1]=='?' else v for n,v in t)+'\n')
c=collections.Counter(); g=collections.Counter()
for r,w,n,s,b in words: c[s,b]+=1; g[s]+=n
print('words of the old translation: read',c['read','gloss'])
print('new: read',c['read','new'],'; doubtful',c['doubtful','new'])
print('open places:',c['open','-'],'(number of words not known)')
print('signs in these words: read',g['read'],'; doubtful',g['doubtful'],'; open',g['open'],'; all',sum(g.values()))
print('distinct numbers',len({n for t in runs.values() for n,v in t}))

"""usage: words.py key.tsv no3_cipher.tsv : the cipher words of No 3, one per line, with their groups.
A code group is one word; a run of numbers is cut by the list below (made after decoding), which must use up every letter."""
import re,sys
K={l.split('\t')[0]:l.split('\t')[2] for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:]}
S='er bereit kommissarien wiederholung rastat volzihung reguliren gibt oesterreich ikel erb koenig von ungarn boehmen gefangenen geniest abhaengt'.split()
HID={'volzihung':'probable: one figure (125, or 25) half hidden by the pointer of the capture'}
o=[];cur='';g=[]
for l in open(sys.argv[2],encoding='utf8').read().splitlines():
    if l[0]=='#': continue
    a,t=l.split('\t')
    for x in re.findall(r'\{[^}]*\}|\S+',t):
        if x[0]=='{': continue
        y=x.strip('?'); v=K[y]
        if y.isdigit():
            if not v and not cur and not S: continue
            cur+=v; g.append(y)
            assert S[0].startswith(cur),(a,cur,S[0])
            if cur==S[0]:
                w=S.pop(0)
                if w=='ikel': p=o.pop(); assert p[1]=='Art'; o.append((p[0],'Artikel',p[2]+' '+' '.join(g),'sure'))
                else: o.append((a,w,' '.join(g),HID.get(w,'sure')))
                cur='';g=[]
        else:
            assert not cur; g=[]; assert v; o.append((a,v,y,'sure'))
assert not S
print('line\tword\tgroups\tgrade')
for r in o: print('\t'.join(r))
print(f'# {len(o)} cipher words, {sum(r[3]=="sure" for r in o)} sure')

# After the test. Writes key_june.tsv, transcription/june.txt, decryption/june.txt; checks reading/june.md; compares the two copies of the clear text.
import re,sys,unicodedata,difflib,collections
T=sys.argv[1]+'/'; V=T+'verification/june/'
rd=lambda f:open(f,encoding='utf-8').read().splitlines()
A=[l for l in rd(V+'copy_numbers.txt')]; B=[l for l in rd(V+'copy_letters.txt')]
def flat(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
nz=lambda s:flat(s).replace('v','u').replace('j','i')
def segs(L):
    p='';o=[]
    for l in L:
        if l[:1]=='@': p=l[1:].strip()
        else: o+=[(p,s) for s in re.findall(r'\{([^}]*)\}',l)]
    return o
# the two copies do not always break the runs at the same place: the letters are laid on the numbers page by page
a=segs(A); b=segs(B); by=collections.defaultdict(str)
for p,s in b: by[p]+=''.join(re.findall(r'[a-z.-]\??',flat(s).replace(' ','')))
let={p:re.findall(r'[a-z.-]\??',s) for p,s in by.items()}; n=collections.Counter()
for p,s in a: n[p]+=len(s.split())
for p in n: assert n[p]==len(let[p]),(p,n[p],len(let[p]))
key={l.split('\t')[0]:l.split('\t')[1] for l in rd(V+'key_may.tsv')[1:]}
new={'62':('-','proposed','a dash stands above it; the word (fran-ois) asks for c, 62 is then a slip for 32 or 65, or a number without letter'),'68':('f','firm','twice; f also in the plan of the key (65 c, 66 d, 67 e, 68 f, 69 g)'),'78':('q','proposed','once; q also in the plan of the key (77 p, 78 q, 79 r)')}
key.update({k:v[0] for k,v in new.items()})
pos=collections.Counter(); above=collections.defaultdict(collections.Counter); out=[]; dec=[]; dis=[]
p=''
for l in A:
    if l[:1]=='@': p=l[1:].strip(); out.append(l); dec.append(l); continue
    def f(m):
        x=m.group(1).split(); q=let[p][pos[p]:pos[p]+len(x)]; pos[p]+=len(x)
        for i,(u,v) in enumerate(zip(x,q)):
            above[u.rstrip('?')][nz(v[0])]+=1
            if key[u.rstrip('?')]!=nz(v[0]): dis.append((p,u,key[u.rstrip('?')],v,''.join(key[t.rstrip('?')] for t in x)))
        return '{'+' '.join(x)+' = '+''.join(q)+'}'
    out.append(re.sub(r'\{([^}]*)\}',f,l)); dec.append(re.sub(r'\{([^}]*)\}',lambda m:'{'+''.join(key[t.rstrip('?')] for t in m.group(1).split())+'}',l))
h='# BayHStA, Gesandtschaft Wien 115, images 112-116 left. Madrid, 5 June 1698.\n'
open(T+'transcription/june.txt','w',encoding='utf-8').write(h+'# {numbers = letters written above them at the time}: numbers and clear text from copy A, letters from copy B, both as frozen (verification/june).\n# "-" = dash above; "?" = doubtful. The c of the decipherer often looks like an e and is given as copied.\n'+'\n'.join(out)+'\n')
open(T+'decryption/june.txt','w',encoding='utf-8').write(h+'# {output of key_june.tsv}; "-" = number without a letter. u/v and i/j not told apart.\n'+'\n'.join(dec)+'\n')
may={l.split('\t')[0]:l.split('\t') for l in rd(V+'key_may.tsv')[1:]}
with open(T+'key_june.tsv','w',encoding='utf-8') as g:
    g.write('number\tletter\tplaces_june\tother_letters_above_june\tgrade\tnote\n')
    for k in sorted(key,key=int):
        c=above.get(k,{}); o=' '.join(f'{x}:{y}' for x,y in sorted(c.items(),key=lambda t:-t[1]) if x!=key[k])
        g.write(f"{k}\t{key[k]}\t{sum(c.values())}\t{o}\t{new[k][1] if k in new else may[k][4]}\t{'new in June: '+new[k][2] if k in new else ''}\n")
print('numbers',sum(n.values()),'distinct',len(above)); print('key against letters above, all letters counted:',sum(n.values())-len(dis),'of',sum(n.values()))
for d in dis: print('  differs',*d)
d=''.join(''.join(re.findall(r'\{([^}]*)\}',l)) for l in dec if l).replace('-','')
r=open(T+'reading/june.md',encoding='utf-8').read().split('Madrid Le 5',1)[1]
w=re.findall(r'\*([^*]*)\*',r); it=''.join(re.sub(r'\{\+.\}','',x) for x in w); it=re.sub('[^a-z]','',flat(it))
print('key output',len(d),'letters in italics',len(it),'enciphered words',sum(len(re.findall(r"[^\s'.]+",x)) for x in w),'supplied letters',len(re.findall(r'\{\+',r)))
for o,i,j,x,y in difflib.SequenceMatcher(None,d,it,autojunk=False).get_opcodes():
    if o!='equal': print('  ',o,repr(d[max(0,i-10):i]),'key',repr(d[i:j]),'reading',repr(it[x:y]))
def clear(L): return re.sub('[^a-z]','',nz(re.sub(r'\[later hand[^\]]*\]|\[[^\]]*\]|\{[^}]*\}','',' '.join(l for l in L if l[:1]!='@'))))
x,y=clear(A),clear(B); ops=[o for o in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if o[0]!='equal']
print('clear text: letters',len(x),len(y),'places where the copies differ',len(ops))
for o,i,j,k,m in ops: print('  ',repr(x[max(0,i-12):i]),repr(x[i:j]),repr(y[k:m]))

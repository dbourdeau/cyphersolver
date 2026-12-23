# cuts the decoded text into the words of words.txt and counts them; checks that both agree letter by letter
import re
R=[r for r in (l.rstrip('\n').split('\t') for l in open('../key.tsv')) if r[0]!='code' and not r[3].startswith('1602')]  # code, value, n_learning, status, note
K={r[0]:r[1] for r in R if not r[3].startswith('proposed')};Q={r[0]:r[1] for r in R if r[3].startswith('proposed')};n=lambda s:re.sub('[^a-zç]','',s.lower())
S={'A':[], 'B':[]}
for l in open('cipher.txt'):
    if l[0]=='#':continue
    r,_,b=l.strip().partition(' ')
    for g in re.sub(r'\{.*?\}','',b).split():
        d='?' in g;c=re.sub('[_?]','',g)
        if c in K:S[r[0]]+=[(x,'d' if d else 's') for x in n(K[c])]
        elif c in Q:S[r[0]]+=[(x,'d' if d else 'p') for x in n(Q[c])]
        else:S[r[0]].append((c,'o'))
W={};cur=None
for l in open('words.txt'):
    l=l.strip()
    if l in('A','B'):cur=l;W[l]=[];continue
    W[cur].append(l.split())
out=[]
for L in 'AB':
    i=0;C=dict(s=0,p=0,o=0);tot=0;out.append('## '+L)
    for p in W[L]:
        o=[]
        for w in p:
            st=[]
            for t in re.findall(r'\[[^\]]*\]|.',w):
                t=t.strip('[]') if len(t)>1 else t
                assert S[L][i][0]==t,(L,w,t,S[L][i:i+12])
                st.append(S[L][i][1]);i+=1
            k='o' if 'o' in st else 'p' if ('p' in st or 'd' in st) else 's'
            C[k]+=1;tot+=1;o.append(w if k=='s' else '*'+w+'*' if k=='p' else w)
        out.append(' '.join(o))
    assert i==len(S[L]),S[L][i:]
    print(L,'words',tot,'sure',C['s'],'with a proposed or doubtful group',C['p'],'open',C['o'],'strict %.3f with proposals %.3f'%(C['s']/tot,(C['s']+C['p'])/tot))
open('text_words.txt','w').write('\n'.join(out)+'\n')

"""Strict count of READING.md (cipher words inside {..} only).
hole: [?], letter dumps [a b c], unvalued codes [441]/[310..]/[z6z], ellipses, words with supplied letters [x],
words marked (?) ; editorial notes [the ...]/[underlined ...] dropped; [315] read."""
import re,sys
t=open(sys.argv[1],encoding='utf8').read()
secs=re.split(r'\n## f\. ',t)
verbose='-v' in sys.argv
T=dict(w=0,h=0)
rows=[]
for s in secs[1:]:
    name=s.split('\n',1)[0].strip()
    st=' '.join(re.findall(r'\{(.*?)\}',s,re.S))
    st=st.replace('\n',' ')
    st=re.sub(r'‖C\d+','',st)
    st=re.sub(r'\[(the |underlined)[^\]]*\]','',st)
    # protect bracket groups
    groups=[]
    def prot(m):
        groups.append(m.group(0)); return f'\x00{len(groups)-1}\x00'
    st=re.sub(r'\[[^\]]*\]',prot,st)
    st=re.sub(r'\s+\(\?\)','(?)',st)
    toks=re.findall(r'[^\s,.;:!]+|…|\.\.\.',st)
    w=h=0; cnt=dict(q=0,dump=0,code=0,ell=0,sup=0,dbt=0)
    for tk in toks:
        if tk in ('…','...'): w+=1;h+=1;cnt['ell']+=1; continue
        ids=[int(x) for x in re.findall(r'\x00(\d+)\x00',tk)]
        rest=re.sub(r'\x00\d+\x00','',tk).replace('(?)','')
        gs=[groups[i] for i in ids]
        if gs and not rest.strip("'’()"):
            g=gs[0][1:-1]
            if len(gs)==1 and g=='315': w+=1; continue
            if g=='?': w+=1;h+=1;cnt['q']+=1; continue
            if re.fullmatch(r'(\S ){1,}\S',g) : w+=1;h+=1;cnt['dump']+=1; continue
            if re.match(r'\d',g) or g.replace(' ','')=='z6z': w+=1;h+=1;cnt['code']+=1; continue  # [z6z] = unvalued code group
            n=len(g.split()); w+=n;h+=n;cnt['sup']+=n; continue
        w+=1
        if gs:
            h+=1;cnt['sup']+=1
        elif '(?)' in tk: h+=1;cnt['dbt']+=1
    rows.append((name,w,h,cnt)); T['w']+=w;T['h']+=h
    print(name,w,h,round(1-h/w,3),cnt)
print('TOTAL',T,round(1-T['h']/T['w'],4),'holes allowed at 95%:',int(T['w']*0.05))

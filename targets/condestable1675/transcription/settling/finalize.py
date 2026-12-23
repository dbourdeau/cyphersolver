"""finalize.py: apply SETTLE_ADDENDUM_2.md to the settled drafts of 0828, 1120, 0619; join the end pages (T and L). Writes <letter>_final.tsv, <letter>_final_decisions.tsv"""
import re, difflib, compare_lib as c
FL = {'#open','#sbar','#endmark','#knot','#wave','#crossloop','#Abar','#Ax','#Aix','#Aoz','hx','hix','hoz','~#sbar','#hook'}
def name(t):
    i = t.startswith('\\') and t.endswith('/'); u = t[1:-1] if i else t
    u = '#sbar' if u in FL else ('tres' if u=='tris' else u)
    return '\\' + u + '/' if i else u
LEAD = {'0828-19':'71 9','0828-25':'tris','1120-02':'tris or','1120-10':'ix \\#cbar/','1120-30':'z \\#cbar/','1120-40':'20','1120-41':'y am',
 '0619-02':'-','0619-35':'41 5 up','0619-67':'-','0619-80':'-','0619-63':'-','0619-65':'-','0619-72':'-'}
END_ = {'080L2:\\#cbar/|-':'\\#cbar/','080L6:\\#cbar/|#cbar':'\\#cbar/','080R10:#sbar|-':'-','307L1:\\~6/|\\#bbar/':'\\~6/','307L4:76|78':'??','307L6:p|6':'6',
 '307L11:#soz|soz':'soz','307L12:z|#zt':'z','307L14:57|5':'??','307L18:36|56':'??','307L20:~z|z':'~z','307L23:#dur|dan':'??','307R10:ol|el':'??','307R11:\\#sbar/|#sbar':'#sbar'}
for L in ('0828','1120','0619'):
    dec=[l.rstrip('\n').split('\t') for l in open(f'{L}_decisions.tsv')]; body=open(f'{L}_settled.tsv').read(); out=[dec[0]]; pend=[]
    lines=body.rstrip('\n').split('\n'); st={'two readers':0,'third call':0,'naming':0,'lead':0,'open':0}
    opens=[d for d in dec[1:] if d[6].startswith('[?')]
    for d in dec[1:]:
        if not d[6].startswith('[?'): st['third call']+=1; d[6]=' '.join(name(x) for x in d[6].split()); out.append(d+['third call']); continue
        key=d[6]; T=' '.join(name(x) for x in d[5].split()); A=' '.join(name(x) for x in d[3].split()); B=' '.join(name(x) for x in d[4].split())
        f=lambda s: re.sub(r'(?<!\S)(\\?)(t|e|~e|#cbar)(/?)(?!\S)', r'\1#cbar\3', s)
        if d[0] in LEAD: v,how=LEAD[d[0]],'lead'
        elif '#cbar' in T and f(T) in (f(A),f(B)): v,how=T,'naming'
        elif T in (A,B): v,how=T,'naming'
        elif re.fullmatch(r'(\\#(sbar|cbar)/ ?)+',T): v,how=T,'naming'
        elif re.fullmatch(r'((\\?)#(sbar|cbar)/? ?)+',T): v,how=T,'naming'
        elif T=='\\~6/': v,how=T,'naming'
        else: v,how=None,'open'
        st[how]+=1
        # replace the first remaining occurrence of this token on its page/line
        n=0
        for k,l in enumerate(lines):
            f4=l.split('\t')
            if f4[0]+f4[1]==d[1] and key in f4[3].split():
                toks=f4[3].split(); j=toks.index(key)
                toks[j:j+1]= ([v] if v is not None and v!='-' else ([] if v=='-' else ['??']))
                f4[3]=' '.join(toks); lines[k]='\t'.join(f4); n=1; break
        assert n,(d)
        d[6]=v if v is not None else '??'; out.append(d+[how])
    new=[lines[0]]
    for l in lines[1:]:
        f4=l.split('\t'); f4[3]=' '.join(name(x) for x in f4[3].split()); new.append('\t'.join(f4))
    # end pages
    if L!='0828':
        T_=[l.rstrip('\n').split('\t') for l in open(f'../../blind/helper_T/{L}end_cipher.tsv')][1:]; L_=[l.rstrip('\n').split('\t') for l in open(f'../../lead/{L}end_L_cipher.tsv')][1:]
        for t,l in zip(T_,L_):
            assert t[1:3]==l[1:3]
            g=lambda s:[name(c.norm(x)) for x in re.sub(r'\{[^}]*\}',' ',s).replace('tris','tris').split() if x.replace('?','') not in ('','.',':') or x=='??']
            a,b=g(t[3]),g(l[3]); r=[]
            for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
                if op=='equal': r+=a[i1:i2]; continue
                x,y=' '.join(a[i1:i2]) or '-',' '.join(b[j1:j2]) or '-'; pid=f'{l[0]}{l[1]}{l[2]}:{x}|{y}'
                v=END.get(pid) if (END:=globals().get('END_',{})) else None
                if v is None: print('END', pid)
                st['lead' if v and v!='??' else 'open']+=1; out.append([pid.split(':')[0],l[0]+l[1],l[2],x,y,'',v or '??','T, L','lead']); r+= (v or '??').split() if v!='-' else []
            new.append(f'{l[0]}\t{l[1]}\t{l[2]}\t{" ".join(r)}')
    open(f'{L}_final.tsv','w').write('\n'.join(new)+'\n'); open(f'{L}_final_decisions.tsv','w').write('\n'.join('\t'.join(x) for x in out)+'\n'); print(L,st,sum(len(l.split('\t')[3].split()) for l in new[1:]))

"""doublons.py DUDOUT NEW_DIR: share of decoded letters aligned (difflib, autojunk off) between each new letter and every letter copied by form.
ratio = 2 x matched / (length 1 + length 2); 'inside' = share of the shorter text matched in blocks of 12 letters or more (finds a shared passage)."""
import re,sys,glob,os,difflib
D,N=sys.argv[1:3]
def t(p): return re.sub('[^a-z]','',''.join(re.sub(r'<[^>]*>|«[^»]*»|…|\|','',l.split(' ',1)[1]).lower() for l in open(p,encoding='utf-8') if ' ' in l))
new={u:t('%s/%s/%s_decode.txt'%(N,u,u)) for u in('R9638','R9643','R9655')}
old={re.sub(r'(_forms)?_decode.txt','',os.path.basename(p)):t(p) for p in sorted(glob.glob(D+'/R*_decode.txt'))}
for u in new:
    r=[]
    for k,v in list(old.items())+[(k,v) for k,v in new.items() if k>u]:
        if k==u: continue
        m=difflib.SequenceMatcher(None,new[u],v,False).get_matching_blocks()
        r.append((sum(b.size for b in m)*2/(len(new[u])+len(v)),sum(b.size for b in m if b.size>=12)/min(len(new[u]),len(v)),k))
    print(u,len(new[u]),'letters; compared with',len(r),'decodes')
    for a,b,k in sorted(r,reverse=True)[:4]: print('   %-14s ratio %.1f %%  inside %.1f %%'%(k,100*a,100*b))
    print('   highest inside:','%s %.1f %%'%max(((k,100*b) for a,b,k in r),key=lambda z:z[1]))

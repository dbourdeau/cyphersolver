import cmp,glob,os,difflib,json,re
D=cmp.D
SEL={'r43':['p6_054','p6_075'],'r64':['p6_109'],'r71':['p7_051']}   # one reception for the test
def groups_pages(body,pages=None):
    g=[];cur=None
    for t,x in body:
        if t=='PAGE': cur=x.split()[0]
        elif pages is None or cur in pages: g+=x.split()
    return g
def merge(a,b):
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False); out=[];test=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': out.append(a[i1:i2]); test.append(a[i1:i2])
        else:
            out.append('['+a[i1:i2]+'|'+b[j1:j2]+']')
            test.append('?'*(i2-i1))
    return ''.join(out),''.join(test)
if __name__=='__main__':
    res={}
    for fa in sorted(glob.glob(D+'r*.passA.txt')):
        st=os.path.basename(fa).split('.')[0]
        ha,ba,_=cmp.parse(fa); hb,bb,_=cmp.parse(D+st+'.passB.txt')
        pg=SEL.get(st)
        ga=groups_pages(ba,pg); gb=groups_pages(bb,pg)
        A=' '.join(ga); B=' '.join(gb)
        m,t=merge(A,B)
        t=t.replace(' ','')
        letters=re.sub('[^a-zäöü]','',t)
        res[st]=dict(merged=m,test=t,groupsA=len(ga),groupsB=len(gb),cells=len(t),agree=round(sum(c!='?' for c in t)/max(1,len(t)),3))
        with open(D+st+'.merged.txt','w',encoding='utf8') as f:
            f.write(f'# {st}: passes A and B compared letter by letter. [A|B] = the passes differ. Pages used: {pg or "all"}\n')
            f.write(f'# groups A {len(ga)}, B {len(gb)}; cells {len(t)}; letters agreed {res[st]["agree"]}\n')
            f.write(m+'\n')
    json.dump(res,open('merged.json','w',encoding='utf8'),ensure_ascii=False)
    for k,v in res.items(): print(k,v['groupsA'],v['groupsB'],v['cells'],v['agree'])
    
import sys
from sift import *
from rapidfuzz import fuzz
lo=float(sys.argv[1]);hi=float(sys.argv[2]) if len(sys.argv)>2 else 101
def best(x,pad=4):
    with open(D%x['file'],'rb') as f:f.seek(x['off']);d=json.loads(f.readline())
    ls=str(d[x['part']]).split('\n');N=[norm(l) for l in ls];t=L[x['id']]
    c=0;st=[]
    for n in N:st.append(c);c+=len(n)
    b=(0,0,0)
    for i in range(len(ls)):
        if abs(st[i]-x['pos'])>6000:continue
        j=i;s=''
        while j<len(ls) and len(s)<len(t)+25:s+=N[j];j+=1
        r=fuzz.partial_ratio(t,s) if len(s)>=len(t)*.8 else 0
        if r>b[0]+.5:b=(r,i,j)
    r,i,j=b
    return d,ls,i,j
if __name__=='__main__':
    for x in sorted((x for x in json.load(open('unusual.json',encoding='utf8')) if lo<=x['score']<hi),key=lambda x:-x['score']):
        d,ls,i,j=best(x)
        print('=====',x['score'],x['id'],'|',x['ms'],'|',d.get('notBefore'),'| lines',i,j,'of',len(ls));print('\n'.join(ls[max(0,i-6):i])+'\n>>>\n'+'\n'.join(ls[i:j])+'\n<<<\n'+'\n'.join(ls[j:j+6]))
        print('START OF BOOK:',' / '.join(ls[:14])[:450])

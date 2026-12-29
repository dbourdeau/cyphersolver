from pick import *
from rd import *
def show(tag,npos=3,L=520):
    for i,v in G.items():
        if str(i)!=tag and not (v[0]['ms'].endswith(tag) and not tag.isdigit()):continue
        print('=====',i,sh(v[0]),v[0]['nb'],v[0]['na'],[(x['start'],x['len'],x['of']) for x in v][:8],str(v[0]['man'])[-60:])
        b=max(v,key=lambda x:x['len'])
        for f in ([.02,.5,.9][:npos]):
            q,r=raw(i,int((b['start']+b['len']*f)*4000),int((b['start']+b['len']*f)*4000)+L);print('  [%d]'%(q or 0),' '.join(r))
if __name__=='__main__':
    for t in sys.argv[1:]:show(t)

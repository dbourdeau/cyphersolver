import sys,json;from rd import *
for a in sys.argv[2:]:
    t,b=a.rsplit(':',1);i=next(k for k,x in enumerate(ms) if x['ms'].endswith(t) );p=int(float(b)*4000);q,o=raw(i,p,p+int(sys.argv[1]));print('\n##',ms[i]['ms'][-40:],b,'/',ms[i]['nw'],'\n',' / '.join(o))

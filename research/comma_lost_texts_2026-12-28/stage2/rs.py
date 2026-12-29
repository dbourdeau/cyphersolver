from rd import *
i=int(sys.argv[1])
for a,b in zip(sys.argv[2::2],sys.argv[3::2]):
    q,r=raw(i,int(a),int(a)+int(b));print('\n---- line',q,'pos',a);print('\n'.join(r))

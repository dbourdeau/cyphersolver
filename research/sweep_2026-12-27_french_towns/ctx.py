import sys,re
t=open(sys.argv[1],encoding='utf8').read(); a,b=int(sys.argv[2]),int(sys.argv[3]); print(re.sub(r'[ \t]+',' ',re.sub(r'\s*\n\s*','\n',t[a:b]))); print('=====')

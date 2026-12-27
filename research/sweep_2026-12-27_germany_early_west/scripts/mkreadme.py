# mkreadme.py template books whole state out
import sys
t,b,w,s,o=sys.argv[1:6]; r=lambda p:open(p,encoding='utf-8').read().rstrip('\n')
import textwrap
bk='\n'.join(textwrap.fill(l,120,subsequent_indent='  ',break_long_words=False,break_on_hyphens=False) for l in r(b).split('\n'))
open(o,'w',encoding='utf-8',newline='\n').write(r(t).replace('@@STATE@@\n\n',s+'\n\n' if s else '').replace('@@BOOKS@@',bk).replace('@@WHOLE@@',r(w))+'\n')

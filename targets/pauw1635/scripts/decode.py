import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key import *
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
def words(margin=False,f='cipher_4563_reader_B.txt'):
    s=''
    for l in open(os.path.join(D,f)):
        if not l.strip() or l[0]=='#': continue
        i,t=l.rstrip('\n').split(' ',1)
        if i.startswith('270M')!=margin: continue
        t=re.sub(r'CLEAR\[.*?\]','',t); t=re.sub(r'\{[^}]*\}\??','',t).replace('[flourish].','').replace('?','').replace('*','').replace('+','').replace(':','.')
        s+=t.strip()+('' if t.strip().endswith('/') else '.')
    return [w for w in ([g for g in re.split(r'[.\s]+',p) if g] for p in s.split('/')) if w]
if __name__=='__main__':
    for m in (False,True):
        print('\n[margin 270M]' if m else '[main text]'); print(' '.join(dec(w,rule()) for w in words(m)))

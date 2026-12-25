"""Decode a sign-by-sign file of no. 63 f. 115r with the key unchanged (KEY.md; nulls, z and the second f form (dl) as in no66_reread_log.md).
usage: python decode_blind.py FILE"""
import sys,re
K={'V':'a','u':'a','PI':'a','3':'a','tau':'b','tri':'c','ne':'cc','d':'d','n':'e','k':'e','Gm':'e','Rg':'e','L':'f','s':'g',
'E':'h','Y':'i','o':'i','p':'i','4':'i','sq':'ll','9':'l','m':'m','pi':'n','U':'o','i':'o','To':'o','6':'p','nab':'q','Q':'r',
'ZZ':'s','hk':'s','x':'t','T':'u','al':'u','y':'u','H':'u','X':'x','B':'z','f':'','h':'','fx':'','hx':'','dl':'f'}
def lines(path):
    for l in open(path,encoding='utf-8'):
        m=re.match(r'(\d+): (.*)',l.strip())
        if m: yield int(m[1]),m[2]
def dec(s):
    out=[]
    for part in re.split(r'(\[[^\]]*\])',s):
        if part.startswith('['): out.append(' '+part+' ');continue
        out.append(''.join(K[t.rstrip('?')] for t in part.split()))
    return ''.join(out).strip()
if __name__=='__main__':
    n=0
    for i,s in lines(sys.argv[1]):
        print(i,dec(s)); n+=len(re.sub(r'\[[^\]]*\]','',s).split())
    print('signs',n)

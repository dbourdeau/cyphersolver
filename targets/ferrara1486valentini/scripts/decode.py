# MIT licence. Frozen decoder of CMP-FER-01 (result/decode.py, sha256 7b7a20eb67277d2d...), unchanged except this header and the key.tsv check at the end.
# Run from the target folder: python scripts/decode.py transcription/R1119_transcription_v1.0.txt
import re,sys
KEY={'L':'a','sg':'a','z':'b','8':'c','Yh':'c','d6':'d','7':'d','i1':'e','t':'e','H':'e','f4':'f','m':'g','k':'h',
 'v':'i','h':'i','sl':'i','bv':'i','I1':'l','Bl':'l','T':'m','xi':'m','zn':'n','p':'n','y':'o','3':'o','c':'p','q9':'p','zh':'p',
 'lt':'q','qo':'q','q':'r','gl':'r','b':'s','Lam':'ss','pi':'t','S5':'t','o':'u','s':'u','dot':'u','E3':'x','f':'z',
 'lam':'&','ii':'&','psi':'CON'}
def toks(path):
    out=[]
    for ln in open(path):
        if ln.startswith('#') or ':' not in ln: continue
        lab,body=ln.split(':',1)
        out.append((lab,[t for t in body.split() if t not in('|',)]))
    return out
def dec(ts,key=KEY):
    return ''.join(' / ' if t=='CLEAR' else key.get(t,'['+t+']') for t in ts)
if __name__=='__main__':
    for lab,ts in toks(sys.argv[1]):
        n=[t for t in ts if t!='CLEAR']; unk=[t for t in n if t not in KEY]
        print(lab,len(n),'in key',len(n)-len(unk),'not in key',len(unk),unk); print('  ',dec(ts))

def check_tsv(path='key.tsv'):
    """key.tsv must give the same letter values as KEY (u/v written u here)."""
    bad=[]
    for ln in open(path,encoding='utf-8'):
        if ln.startswith('#') or ln.startswith('sign\t'): continue
        s,v,kind=ln.split('\t')[:3]
        if kind=='letter' and KEY.get(s)!=v.replace('u/v','u'): bad.append((s,v,KEY.get(s)))
    return bad

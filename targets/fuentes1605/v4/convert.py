"""Second transcription of N4, N7, N23 (retranscription/, untouched) -> the token conventions of this folder (transcriptions/).
Usage, from the target folder: python3 v4/convert.py . Nothing is added: [...] stays a gap, struck-out text {..} is dropped."""
import re
R='v4/retranscription/'; O='v4/transcriptions/'
def lines(f):
    for l in open(R+f,encoding='utf-8'):
        l=l.rstrip('\n')
        if l and l[0]!='#': yield l[3:]
def tok(t):
    t=t.replace('?','').rstrip('.')
    if not t or t in('/','—','1[...]','[...]') or '[...]' in t: return '?' if t and t not in('/','—') else ''
    t={'♃':'E','∇':'V','v':'V','ʒ':'Zz','l':'L'}.get(t,t).replace('ſis','lis').replace('ſ','J')
    if t[-1] in '°+': return t[:-1]+'@'               # small o or cross above: null
    if t[-1]=='~': return 'clo' if t=='clo~' else t[:-1]+'^'   # loop above: null
    t=t.replace('¨',':').replace('ˇ','~')
    if t[-1]=='#': t=t[:-1]+('x' if t[0].isdigit() else '_')
    return t
AB={'fran^a':'francia','fr^a':'francia','p^a':'para','man^ra':'manera','q^to':'quanto','seru^o':'seruicio','nezess^d':'necessidad','ning^a':'ninguna','alg^os':'algunos'}
def cipher(n):
    out=[]
    for l in lines(n+'-chiffre.txt'):
        l=re.sub(r'\{[^}]*\}','',l).replace('<','').replace('>','')
        l=re.sub(r'\bb (7[0-4])([¨ˇ]?)(?= |$)',r'b\1\2',l)
        out.append(' '.join(x for x in map(tok,l.split()) if x)+' /')
    open(O+n+'_cipher.txt','w').write('\n'.join(out)+'\n')
def clear(n):
    s=''
    for l in lines(n+'-clair.txt'):
        l=re.sub(r'\{[^}]*\}','',l).replace('[blanc]','').strip()
        l=l.replace('q̃','que')
        for a,b in sorted(AB.items(),key=lambda x:-len(x[0])): l=l.replace(a,b)
        l=re.sub(r'\S*\^\S*','[...]',l)
        l=re.sub(r'[()<>?,;.](?!\.)(?<!\.\.)',lambda m:'' ,l) if '...' not in l else re.sub(r'[()<>?,;]','',l)
        s+= l[:-1].rstrip() if re.search(r'\w/$',l) else l.rstrip(' /')+' '
    open(O+n+'_clear.txt','w').write(re.sub(r'\s+',' ',s).strip()+'\n')
for n in('N4','N7','N23'): cipher(n); clear(n)

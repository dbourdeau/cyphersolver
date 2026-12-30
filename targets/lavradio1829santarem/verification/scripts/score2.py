"""Couverture lexicale d'une suite de lettres sans separation de mots.
Lexique: texte clair OCR du vol. II, SANS les zones autour des deux lettres ni la zone de calibrage."""
import re,unicodedata,collections
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if not unicodedata.combining(c))
SHORT=set('a o e as os ao da de do em na no se me te lhe um ha he que por com nao dos das aos nos nas sua seu mas foi sem ser ter tem sao rei rey'.split())
def lexicon(path):
    L=open(path,encoding='utf8',errors='replace').read().split('\n')
    keep=[l for i,l in enumerate(L) if not(9100<=i<=9400 or 18900<=i<=19200 or 30000<=i<=32000)]
    t=norm(re.sub(r'-\s*\n\s*','','\n'.join(keep)))
    c=collections.Counter(re.findall(r'[a-z]+',t))
    return {w for w,n in c.items() if len(w)>=4 or (len(w)==3 and n>=5)}|SHORT
def cover(s,lex,maxw=18):
    """s: a-z, '#' = signe sans valeur. Nombre max. de lettres couvertes; un mot court (<4)
    ne compte que s'il touche, directement ou par d'autres courts, un mot de 4 lettres ou plus."""
    n=len(s); NEG=-10**9
    # 0 = apres trou ; 1 = apres long (ou court rattache) ; 2 = apres court(s) en attente d'un long
    best=[[NEG]*3 for _ in range(n+1)]; best[0][0]=0
    for i in range(n):
        for st in range(3):
            v=best[i][st]
            if v<0: continue
            if st!=2: best[i+1][0]=max(best[i+1][0],v)
            for k in range(1,min(maxw,n-i)+1):
                w=s[i:i+k]
                if '#' in w: break
                if w in lex:
                    t=1 if (k>=4 or st==1) else 2
                    best[i+k][t]=max(best[i+k][t],v+k)
    return max(best[n][0],best[n][1])
def score(runs,lex):
    return sum(cover(r,lex) for r in runs)/sum(len(r) for r in runs)

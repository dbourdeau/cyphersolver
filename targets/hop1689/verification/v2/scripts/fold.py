"""Regle de graphie fixee avant toute recherche d'une piece soeur. La meme fonction s'applique a la cle et au clair."""
import re
ABBR={'mayt':'mayt','majt':'mayt','maj':'mayt','may':'mayt','mat':'mayt','maiesteyt':'mayt','majesteyt':'mayt','keys':'keyserlycke','keysl':'keyserlycke','keyserl':'keyserlycke','keyserlyke':'keyserlycke',
 'ho':'hoogh','h':'hoogh','mo':'mog','m':'mog','mogende':'mog','hooge':'hooge','voorsz':'voors','voorsch':'voors','voorsr':'voors','vsz':'voors','voorn':'voors','voorñ':'voors','voorschreven':'voors','eñ':'ende','envoye':'envoye',
 'gem':'gemelte','hooghstged':'hooghstgedachte','hooghstgede':'hooghstgedachte','hooghged':'hooghgedachte','hooghgede':'hooghgedachte','exts':'extraordinaris','extr':'extraordinaris'}
def words(s):
    s=re.sub(r'\[x:[^\]]*\]','',s).replace('^',' ').replace('(?)','').replace('[...]',' ').lower()
    s=s.replace('ÿ','y').replace('ij','y').replace('é','e').replace('è','e').replace('ë','e').replace('æ','ae').replace('ñ','ñ')
    s=re.sub(r"[^a-zñ\s]",' ',s); out=[]
    for w in s.split():
        w=ABBR.get(w,w); w=w.replace('ñ','n'); out.append(w)
    return out
def fold(x):
    """forme commune d'un mot ou d'un segment : u/v, i/j/y, c/k, gh/g, dt/t, d final/t, ae/a, z/s, doubles, ti+voyelle/ci"""
    x=x.lower().replace('ij','i').replace('y','i').replace('j','i').replace('v','u')
    x=x.replace('ph','f').replace('gh','g').replace('ck','k').replace('dt','t').replace('ae','a').replace('z','s')
    x=re.sub(r'ti(?=[aeou])','ci',x); x=re.sub(r'c(?=[aoulrtk]|$)','k',x)
    x=re.sub(r'(.)\1+',r'\1',x); x=re.sub(r'd$','t',x)
    return x

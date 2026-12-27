# finds cipher wording in Latin / English / German / French catalogue texts
import re,sys,os
R=re.compile(r"(?i)\bcipher|\bcypher(?!n)|cryptogra|kryptogra|secret (?:writing|alphabet|charact|script|letters)|undecipher|not deciphered|geheimschri|chiffr[ei]|in ziffern|literis (?:arcanis|secretis|occultis|ignotis)|litteris (?:arcanis|secretis|occultis|ignotis)|characteribus (?:arcanis|secretis|occultis|ignotis)|charactere (?:arcano|secreto|occulto|ignoto)|notis (?:arcanis|secretis|occultis|cryptogr)|steganogr|occulte script|[ée]criture (?:secr[eè]te|conventionnelle)|alphabet (?:secret|conventionnel|inconnu)|unknown (?:characters|alphabet|script)|invented (?:alphabet|characters|letters)|strange characters|cifra")
N=re.compile(r"(?i)decipher(?:ed)? with|chiffres? arabes|chiffres? romains|en chiffres?\b|chiffres? d[eu']|cipher of (?:the )?(?:king|queen|louis)|royal cypher|crowned cipher")
for f in sys.argv[1:]:
    if not os.path.exists(f): print('MISSING',f); continue
    t=open(f,encoding='utf8',errors='replace').read(); t=re.sub(r'-\s*\n+\s*','',t); t=re.sub(r'\s+',' ',t); o=[]; last=-999
    for m in R.finditer(t):
        if m.start()-last<220: continue
        c=t[max(0,m.start()-230):m.end()+170]
        if N.search(t[max(0,m.start()-25):m.end()+25]): continue
        last=m.start(); o.append((m.group(0),m.start(),c))
    print('=====',os.path.basename(f)[:58],len(t),len(o))
    for g,p,c in o: print('  [%s @%d] %s'%(g,p,c))

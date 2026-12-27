import re,glob,os,sys
sys.stdout.reconfigure(encoding='utf8')
P=re.compile(r"(cryptographi(?:e|que)\w*|assemblage\s+de\s+lettres|lettres\s+sans\s+(?:suite|signification)|(?:signes|caract[èe]res|lettres|[ée]criture)\s+(?:bizarres?|myst[ée]rieu\w+|[ée]nigmatiques?|ind[ée]chiffrables?|cabalistiques|magiques|conventionnels?|de\s+convention|inexpliqu\w+)|ind[ée]chiffrable\w*|(?:pas|pu|peux)\s+d[ée]chiffrer|(?:lettres|voyelles)\s+(?:sont\s+)?remplac[ée]es|voyelles\s+[^.]{0,60}(?:points|consonnes?)|voces\s+arcan\w*|arcan\w*\s+(?:notis|signis|modo)|vocalibus\s+[^.]{0,50}(?:consonant|punct)\w*|nescio\s+qu\w+\s+(?:signis|litteris|notis)|litteris\s+(?:barbaris|peregrinis|inusitatis|mysticis)|quae\s+(?:legere|explicare|enucleare|intelligere)\s+non\s+(?:pot\w+|val\w+|qu\w+)|legere\s+(?:non|nequ)\w*|lettere\s+(?:arcane|strane|misteriose)|segni\s+(?:strani|misteriosi|convenzionali|incomprensibili)|indecifrabil\w*|non\s+(?:decifrat\w+|ho\s+potuto\s+(?:leggere|decifrare))|r[äa]tselhafte\s+(?:Zeichen|Schrift|Buchstaben)|unverst[äa]ndliche\s+(?:Zeichen|Schrift|Buchstaben|Worte)|unbekannte[rn]?\s+(?:Zeichen|Schrift|Buchstaben|Charakteren?)|sinnlose\w*\s+(?:Zeichen|Buchstaben)|unknown\s+(?:characters|signs|alphabet)|strange\s+(?:characters|signs)|undeciphered|cannot\s+(?:read|decipher)|unintelligible\s+(?:letters|signs|characters)|meaningless\s+letters|cryptic)",re.I)
S=set(l.strip() for l in open('seen_rem.txt',encoding='utf8')) if os.path.exists('seen_rem.txt') else set()
n=0
for f in sorted(glob.glob('tx/*.txt')):
    b=os.path.basename(f)[:-4]
    if b in S or re.match(r'(7312037c|st_|ja_|dictionary|MN400|nordby|n$|p$|sto|v2010|tuerk)',b): continue
    S.add(b); t=open(f,encoding='utf8',errors='replace').read(); last=-999
    for m in P.finditer(t):
        if m.start()-last<300: continue
        last=m.start(); n+=1; print('@@',b[:26],'|',re.sub(r'\s+',' ',t[max(0,m.start()-190):m.end()+210]))
open('seen_rem.txt','w',encoding='utf8').write('\n'.join(S)); print(n,len(S),file=sys.stderr)

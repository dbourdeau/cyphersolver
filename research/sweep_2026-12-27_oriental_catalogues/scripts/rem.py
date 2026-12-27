import re,glob,os,sys
sys.stdout.reconfigure(encoding='utf8')
P=re.compile(r"(cryptogra\w*|kryptogra\w*|geheimschrift\w*|geheimsch\w*|chiffr\w*|secret (?:char|alph|writ|script|cip)\w*|cipher\w*|cypher\w*|charact\w* (?:secret|arcan|occult|ignot|mystic)\w*|(?:litter|char|script|not)\w* (?:quibusdam )?(?:arcan|occult|ignot|secret|mystic|furtiv)\w*|(?:arcan|occult|ignot|furtiv|secret)\w* (?:litter|char|scriptur|notis|script|alphabet)\w*|(?:caract|[ée]criture|alphabet|lettres)\w* (?:secr|inconnu|myst|bizar|cabal|conven|énigm)\w*|[Bb]ar[- ]?[Dd]ai?[sz]an\w*|zahlen\w*schrift\w*|unbekannt\w* (?:schrift|zeichen|buchst|alphab)\w*|unknown (?:char|script|alph|writ)\w*|ind[ée]chiff\w*|undecipher\w*|unentziff\w*|segreta|cifra\w*)",re.I)
S=set(open('seen.txt',encoding='utf8').read().split('\n')) if os.path.exists('seen.txt') else set()
for f in sorted(glob.glob('tx/*.txt')):
    b=os.path.basename(f)[:-4]
    if b in S: continue
    t=re.sub(r'\s+',' ',open(f,encoding='utf8',errors='replace').read()); S.add(b); last=-999
    for m in P.finditer(t):
        if m.start()-last<250: continue
        last=m.start(); print('@@',b[:28],'%d%%'%(100*m.start()/len(t)),'|',t[max(0,m.start()-220):m.end()+230])
open('seen.txt','w',encoding='utf8').write('\n'.join(S))

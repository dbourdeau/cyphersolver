import zipfile,re,sys,html
sys.stdout.reconfigure(encoding='utf8')
z=zipfile.ZipFile(sys.argv[1])
P=re.compile(r'cryptogr|crypto-|\bcipher|\bcypher|\bcoded?\b (?:text|writ|message|letter)|secret (?:writ|script|charact|alphab|language|code)|undecipher|unidentified (?:script|writing|language|alphabet|charact)|unknown (?:script|writing|alphabet|charact)|Geheimschrift|Geheimzeichen|Chiffr|verschl[uü]ssel|unentziffer|nicht entziffer|écriture (?:secrète|inconnue|non identifi)|chiffré|indéchiffr|indecifr|scrittura (?:segreta|ignota|sconosciuta)|crittogr|cifrat|pseudo-?(?:script|writing)|meaningless (?:letters|series)|(?:series|string|row) of letters|isopsephi|undefinierbare',re.I)
n=0
for i in z.infolist():
    if not i.filename.endswith('.xml') or '/Biblio/' in i.filename: continue
    t=z.read(i).decode('utf8','replace'); n+=1
    if not P.search(t): continue
    s=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
    h=[m for m in P.finditer(s)]
    if not h: continue
    ti=re.search(r'<title[^>]*>(.*?)</title>',t,re.S); d=re.search(r'<origDate[^>]*>(.*?)</origDate>',t,re.S)
    print(i.filename.split('master/')[-1],'|',re.sub(r'<[^>]+>|\s+',' ',ti[1])[:90] if ti else '','|',re.sub(r'<[^>]+>|\s+',' ',d[1])[:40] if d else '','|',' ## '.join(s[max(0,m.start()-90):m.end()+110] for m in h[:2]))
print('files',n)

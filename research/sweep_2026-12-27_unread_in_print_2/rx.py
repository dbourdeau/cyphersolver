import re,sys,glob,os
P=[r'litter\w* (arcan|secret|occult|ignot|fict|cryptogr|furtiv)\w*',r'(not|character|charact|caracter|sign)\w* (arcan|secret|occult|ignot|cryptogr|fict)\w*',r'scriptur\w* (arcan|secret|occult|ignot|cryptogr)\w*',r'cr[yv]ptograph',r'k?cr[yv]ptogram',r'kryptogra',r'geheim-?schrift|geheimschr',r'κρυπτογρ|χρυπτογρ|συνθηματικ',r'secret (writ|charact|alphab|script|cipher)',r'in cyph?er|in ciph?er|cipher|cypher',r'тайнопис|тарабар|криптограм|tainopis|tajnopis',r'(legere|intellig\w+|explicare|extricare|enucleare|interpretari|enodare) (non|haud|nequ|ne)\w*',r'(non|haud|nequ\w*) (legere|intellig\w+|explicare|extricare|enucleare|enodare|interpretari)',r'unknown (character|script|alphabet)|unidentified (character|script|alphabet)|undeciphered|not (been )?deciphered|cannot decipher',r'in cifra|scrittura cifrat|cifrat[oa]',r'chiffr[ée]|écriture secr|cryptogr']
R=re.compile('|'.join('(?:%s)'%p for p in P),re.I)
U=re.compile(r'(?i)undeciph|not (been )?deciph|nicht (entziff|gelös|gelesen|aufgel|deut|erkl)|legere non|non legere|nequ|non déchiff|illisib|cannot|unread|obscur|haud|non intellig|unentz|non (potui|licuit)|enucleare|ignot|fugit|ненрочит|не проч|не разга|unknown|unidentif')
mode=sys.argv[1]
for f in sys.argv[2:]:
    t=open(f,encoding='utf8',errors='replace').read(); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'-\n+ ?','',t); t=re.sub(r'\s*\n\s*',' / ',t)
    last=-1000;n=0; out=[]
    for m in R.finditer(t):
        if m.start()-last<300: continue
        last=m.start(); c=t[max(0,m.start()-260):m.end()+320]
        n+=1
        if mode=='all' or U.search(c): out.append((m.start(),m.group(0),c))
    print('=====',os.path.basename(f)[:60],'hits',n,'kept',len(out),'len',len(t))
    if mode!='count':
        for o in out: print('  @%d [%s] %s'%o)

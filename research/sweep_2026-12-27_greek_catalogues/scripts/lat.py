import sys,re
sys.stdout.reconfigure(encoding='utf8')
P=r'cryptogr|crittogr|kryptogr|arcanis|arcana[em]? (scri|litt|not)|occultis (litt|char|not|sig|nob)|secret(is|a|iori\w*) (litt|char|not)|(litter|character|not|sign)\w* (arcan|occult|secret|ignot|incognit|mystic|barbar)\w*|ignot\w+ (litter|character|sign)\w*|quae legere (non|nequ)|legere (non pot|nequ|haud)|non intell[ei]g|enodar|aenigma\w* (scri|litt)|zif[ef]r|cifr|geheimschr|тайнопис|unbekannt\w* (schrift|zeich)'
for f in sys.argv[1:]:
    t=open(f,encoding='utf8',errors='replace').read(); u=re.sub(r'\s+',' ',t)
    ms=list(re.finditer(P,u,re.I)); print('=====',f,len(u),len(ms))
    last=-999
    for m in ms:
        if m.start()-last<150: continue
        last=m.start(); print(' *',m.start(),'|',u[max(0,m.start()-170):m.end()+190])

import re,sys,os
R=re.compile(r"(?i)cr[iy]ttograf|cr[iy]ttogram|criptogra|in cifra\b|in cifre (segret|arc)|scrittura (cifrat|segret|arcan|convenz|enigm|misterios|ignot)|cifrat[oa]\b|cifrari|caratter\w+ (segret|arcan|ignot|misterios|cabal|convenz|strani|sconosc|cifr|occult|magic|incogn)|alfabet\w+ (segret|arcan|ignot|misterios|cabal|convenz|strani|sconosc|cifr|occult|magic|incogn|fantast|immagin|fittiz)|lettere (segret|occult|convenz|cifr)|litter\w+ (arcan|secret|occult)|segni (convenz|cabal|segret|misterios|ignot|sconosc|indecif)|indecifr|non decifr|gergo")
for f in sys.argv[1:]:
    t=open(f,encoding='utf8',errors='replace').read(); t=re.sub(r'-\s*\n+\s*','',t); t=re.sub(r'\s+',' ',t); last=-999
    out=[]
    for m in R.finditer(t):
        if m.start()-last<250: continue
        last=m.start(); out.append((m.group(0),t[max(0,last-220):m.end()+230]))
    print('=====',os.path.basename(f)[:60],len(t),len(out))
    for g,c in out: print('  [%s] %s'%(g,c))

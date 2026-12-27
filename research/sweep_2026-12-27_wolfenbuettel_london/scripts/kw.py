import re,glob,sys
K=re.compile(r'(?:cipher|cypher|geheimschr|kryptogr|cryptogr|cryptic|\brun(?:e|en|ic|enalphabet)\b|pen.?trial|federprob|federüb|alphabet(?!ic|isch)|tironi|tiron\.|ungedeutet|unleserlich|unidentified (?:text|inscription|note)|undecipher|illegible|encoded|neum(?:s|es|en)?\b|griech\w* buchst|greek (?:letters|characters|alphabet)|hebr\w* (?:buchst|letters|alphab)|magic|zauber|charm|segen|kritzel|scribbl|nachtr[äa]ge)',re.I)
for f in sorted(glob.glob(sys.argv[1]+'/*.txt')):
    t=re.sub(r'\s+',' ',open(f,encoding='utf8').read()); sh=open(f,encoding='utf8').readline().strip() if 'blrec' in f else f[4:]
    h=[(m.start(),t[max(0,m.start()-90):m.end()+110]) for m in K.finditer(t)]; last=-999; o=[]
    for p,x in h:
        if p-last>150: o.append(x); last=p
    if o: print('##',sh); [print('   -',x) for x in o[:12]]

import re,sys,os
R=re.compile(r"(?i)r[äa]th?[sſ]elhaft|geheim[sſ]chr|kr[yi]ptogr|[sſ]inn[lI]o[sſ]|ohne [sſ]inn|keinen [sſ]inn|unver[sſ]t[äa]ndlich|nicht (ge|er|zu )?(deut|ent[rz]i|entziff|gel[öo][sſ]t|erkl[äa]r|gele[sſ]en|le[sſ]bar)\w*|unentziff|unerkl[äa]r|uner?deut|alphabet|undeciph|unintelligib|illegib|jumble|meaningless|ununderstand|unle[sſ]bar|unleserl|willk[üu]rlich|r[üu]ckw[äa]rts|verkehrt")
for f in sys.argv[1:]:
    t=open(f,encoding='utf8',errors='replace').read(); t=re.sub(r'-\s*\n+\s*','',t); t=re.sub(r'\s+',' ',t); last=-999
    out=[]
    for m in R.finditer(t):
        if m.start()-last<250: continue
        last=m.start(); out.append((m.start(),m.group(0),t[max(0,last-250):m.end()+300]))
    print('=====',os.path.basename(f)[:60],len(t),len(out))
    for p,g,c in out: print('  @%d [%s] %s'%(p,g,c))

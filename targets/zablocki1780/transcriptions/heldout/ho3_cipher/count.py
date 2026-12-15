import re,sys
for f in sys.argv[1:]:
    pages={}; lines=groups=doubt=cw=clearonly=mixed=0; under=0
    for l in open(f):
        l=l.rstrip('\n')
        if not l or l.startswith('#'): continue
        tag,_,rest=l.partition(' ')
        if tag.endswith('CW'): cw+=1; continue
        lines+=1; pages[tag[:5]]=pages.get(tag[:5],0)+1
        hasclear='{' in rest
        g=re.sub(r'\{[^}]*\}',' ',rest).split()
        bad=[x for x in g if not re.fullmatch(r'[\^~]?(\d\??)+(_[a-z])?',x)]
        assert not bad,(tag,bad)
        if not g: clearonly+=1
        elif hasclear: mixed+=1
        groups+=len(g); doubt+=sum('?' in x for x in g); under+=sum('_' in x for x in g)
    print(f,'pages',pages,'lines',lines,'(clear-only',clearonly,'mixed',mixed,') groups',groups,'doubtful',doubt,'with under-letter',under,'catchword lines',cw)

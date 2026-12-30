"""Scan the eBL export: live_scan.py EXPORTDIR OLD_DUMP. Prints fragments not in the 2023 dump unless flagged CONTROL.
W editors' words for cipher; N lines with >=4 bare numbers in a row or >=60% numbers, in texts that also hold words; R refrains (same sign >=4 in a row).
Controls that must be found: K.14974 (W,R), BM.92685 (W,N), IM.76937 (W)."""
import json,re,sys,glob
old=set(re.findall(r'"_id": "([^"]+)"',open(sys.argv[2],encoding='utf8').read()))
W=re.compile(r"crypt|krypt|cipher\b|cypher|geheimschrift|number.?syllab|undecipherable|unidentified script|unknown script|unintelligible|pseudo.?(script|inscr|cun)|gibberish|forger|esoteric writ|numerical writ|rebus|playful writ",re.I)
num=re.compile(r'^\d+(\.\d+)*$'); ctl={'K.14974','BM.92685','IM.76937'}; seen=0; hit=set()
for p in sorted(glob.glob(sys.argv[1]+'/p_*.json')):
    for f in json.load(open(p,encoding='utf8'))['fragments']:
        i=f.get('_id'); seen+=1
        if i in old and i not in ctl: continue
        atf=f.get('atf') or ''; g=[' > '.join(x.get('category',[])) for x in f.get('genres') or []]
        txt=' '.join([f.get('description') or '',(f.get('notes') or {}).get('text') or '',(f.get('introduction') or {}).get('text') or '',f.get('publication') if isinstance(f.get('publication'),str) else '']+[l for l in atf.split('\n') if l.startswith('#')]+[(r.get('notes') or '') for r in f.get('references') or []])
        m=W.search(txt)
        if m: print('W',i,g[:1],'|',txt[max(0,m.start()-110):m.end()+130].replace('\n',' ')); hit.add(i)
        n=[];words=0;rep=''
        for l in atf.split('\n'):
            k=re.match(r"^\S*\d+['’]?[a-z]?\. (.*)",l)
            if not k: continue
            w=[re.sub(r'[\[\]#?!*°\\<>]','',x) for x in k.group(1).split()]; w=[x for x in w if x and x not in('...','x','X','|','&')]
            run=best=0
            for x in w: run=run+1 if num.match(x) else 0; best=max(best,run)
            words+=sum(not num.match(x) for x in w)
            if best>=4: n.append(k.group(1)[:110])
            r=re.search(r'(?:^|[\s\[(])(?!x\b)([A-ZŠṢṬḪa-zšṣṭḫ₀-₉]+)(?:[. -]\1){3,}(?![\w₀-₉])',k.group(1))
            if r: rep=k.group(1)[:110]
        if n and words>=8 and not any(z in ' '.join(g) for z in('ARCHIVAL','Mathematics','Astronomical')): print('N',i,len(n),g[:1],(f.get('description') or '')[:60].replace('\n',' '),'|',n[:2]); hit.add(i)
        if rep: print('R',i,g[:1],'|',rep); hit.add(i)
print('fragments',seen,'controls found',sorted(ctl&hit),'missing',sorted(ctl-hit))

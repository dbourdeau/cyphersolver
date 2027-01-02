"""Where do the ciphers already known in CoMMA land? usage: known.py finds.json vocab/docs.tsv out/all/rk out/a/lines.tsv out/b/lines.tsv"""
import sys,json,re,collections
fj,docs,rk,*fs=sys.argv[1:];F=json.load(open(fj,encoding='utf8'));norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
B=[l.rstrip('\n').split('\t') for l in open(rk+'_books.tsv',encoding='utf8')];L=[l.rstrip('\n').split('\t') for l in open(rk+'_lines.tsv',encoding='utf8')]
ids={}
for f in fs:
    for l in open(f,encoding='utf8'):
        a=l.split('\t',4);ids.setdefault(a[3],a[0])
for x in F:
    s=x['shelfmark'];num=re.sub(r'\s*\(.*','',s.split(',')[-1]).strip();city=norm(s.split(',')[0])[:6];lk=x.get('link') or '';ark=re.search(r'(btv1b\w+|63955/\w+|bsb\d+)',lk)
    M=[m for m in ids if (ark and ark[1] in m)] or [m for m,i in ids.items() if city in norm(i) and re.search(r'(?<!\d)'+re.escape(num)+r'$',i)]
    br=next(((i+1,b[4],b[0]) for i,b in enumerate(B) if b[9] in M),None);lr=next(((i+1,r[23][:45]) for i,r in enumerate(L) if r[4] in M),None)
    print(s,'| in set',bool(M),'| book rank',br,'| line rank',lr)

import json,re,collections,pathlib,sys
R=pathlib.Path('.');out=pathlib.Path(sys.argv[1])
L=json.load(open('catalogue.json',encoding='utf8'))['entries']
urls={};pages=collections.defaultdict(lambda:collections.defaultdict(list));idx=collections.defaultdict(set)
def scan(t,name):
    for u in re.findall(r'https://web\.archive\.org/web/\d+(?:id_)?/https?://wbh[^\s"\'<>)#\\]+\.pdf(?:#page=\d+)?',t):
        m=re.search(r'I_301_8_(\d+)(?:_(\d+))?\.pdf(?:#page=(\d+))?',u)
        if m:
            k=m[1]+'_'+(m[2] or '0');urls.setdefault(k,u.split('#')[0])
            if m[3]:pages[k][int(m[3])].append(name)
    for g in re.findall(r'(?<![\w/.])(?:\d{4,6}|[A-ZА-Я]{3,6})(?![\w/])',t): idx[g].add(name)
for e in L:
    t=json.dumps(e,ensure_ascii=False)
    if re.search(r'I[._ ]301[._ ]8',t): scan(t,e['id'])
for l in open(out/'files.txt',encoding='utf8'):
    p=R/l.strip()
    if p.stat().st_size<5e6: scan(p.read_text(encoding='utf8',errors='ignore'),p.as_posix())
json.dump(urls,open(out/'urls.json','w'),indent=0)
json.dump({k:{p:sorted(set(map(str,v))) for p,v in sorted(d.items())} for k,d in pages.items()},open(out/'pages.json','w'),indent=0)
json.dump({g:sorted(map(str,v)) for g,v in idx.items() if len(v)<40},open(out/'groups.json','w',encoding='utf8'),ensure_ascii=False)
for k in sorted(urls):
    if 654<=int(k[:3])<=672 and k[:3]!='660':print(k,len(pages[k]),'pages cited;',urls[k])
print(len(idx),'groups')

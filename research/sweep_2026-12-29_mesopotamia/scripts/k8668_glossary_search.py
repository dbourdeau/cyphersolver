"""Search eBL's Oct 2023 fragment export (fragments.json, path as argument) for the left-column spellings of K.8668."""
import json,re,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
K=[('šar₂ ib','tim-x','396 535'),('AN še hu','?','13 367 78'),('du₃ gir₂ gid₂','?','230 10 371'),('hul ab₂','ab-..','449 575 420'),('u₄ hum tu','qa-šir?','381 565 58'),('gir₂ pa','kupītu','10 295'),('hur giš gi','uršānu','401 296 85'),
('edin e₂','tukurru','168 324'),('ba na₂','harbaqānu','5 431'),('lu₂ dili šu₂ ugu','hah..','330 1 545 411'),('lu₂ dili šu₂','','330 1 545'),('ir uraš','e-..','232 535'),('ti tag še₃','ma-a-..','73 126 536'),('kir ku₆ gi','kir..','346 589 85')]
def rows(f):
    s=[l for l in (f.get('signs') or '').split('\n')]
    a=[l for l in f['atf'].split('\n') if re.match(r"^\s*(\S+\+|[a-z]\+)?(col\. )?[\w'’+\-. ]*?\d+['′]?[a-z]?\.? ",l) or re.match(r"^\S*\d+\S*\. ",l)]
    return s,a
cnt=0
for f in d: cnt+=len(re.findall(r'ABZ',f.get('signs') or ''))
print(len(d),'tablets',cnt,'signs')
for n,m,c in K:
    pat=re.compile(r'(?<!\S)'+' '.join(r'(?:\S+/)?ABZ%s(?:/\S+)?'%x for x in c.split())+r'(?!\S)')
    h=[]
    for f in d:
        if f['_id']=='K.8668': continue
        s,a=rows(f)
        for i,l in enumerate(s):
            if pat.search(l): h.append((f['_id'],f['script']['period'],a[i] if len(a)==len(s) else '#'+l, (f['description'] or '')[:60], 'ABZ78' in l))
    print(f'\n## {n} = {m}: {len(h)} lines on {len({x[0] for x in h})} tablets')
    for x in h[:14]: print('  ',x[0],'|',x[2][:150],'|',x[3])
print('\n## right-hand words elsewhere')
for w in ('ku-pi-t','ur-ša₂-nu','ur-ša-nu','tu-kur₂-r','har-ba-q','har-ba-qa'):
    for f in d:
        for l in f['atf'].split('\n'):
            if w in re.sub(r'[\[\]#?!⸢⸣]','',l): print('  ',w,'|',f['_id'],'|',l[:150])

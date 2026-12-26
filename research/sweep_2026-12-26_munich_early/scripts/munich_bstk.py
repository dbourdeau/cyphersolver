"""Parse fetched BStK records: shelfmark, bsb number, date phrase, cipher terms. Writes bstk.json"""
import re,html,glob,json,sys
sys.stdout.reconfigure(encoding='utf-8')
nm=dict(l.rstrip('\n').split('\t') for l in open('munich_bstk.txt',encoding='utf8'))
RX={'Geheimschrift':r'Geheimschrift|geheimschriftlich','bfk/cgl':r'\b(bfk|cgl)\b','Runen':r'(?i)\bRunen','Kryptogr':r'(?i)kryptogr','griech. Schrift':r'(?i)griechische[rn]? (Schrift|Buchstaben|Alphabet)','tironisch':r'(?i)tironi','Neumen(schrift)':r'(?i)neumenge|neumen','Alphabet':r'Alphabet','Zeichen':r'(?i)(unbekannte|ungedeutete|unverständliche)\w* ','unediert':r'(?i)unediert|unveröffentlicht','nicht entziffert/unklar':r'(?i)nicht (entziff|gedeut|lesbar|identif)|unentziff|ungedeutet|unlesbar|unklar','Federprobe':r'Federprobe'}
O={}
for f in glob.glob('bstk/m*.html'):
    raw=html.unescape(open(f,encoding='utf8').read()); a=re.search(r'm(\d+)\.html',f)[1]
    t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',raw)); i=t.find('Signatur'); j=t.find('Kontakt Impressum'); t=t[i:j]
    O[nm[a]]={'bsb':sorted(set(re.findall(r'bsb\d{8}',raw))),'text':t}
json.dump(O,open('bstk.json','w',encoding='utf8'),ensure_ascii=False)
if __name__=='__main__':
    print(len(O),'records;',sum(1 for v in O.values() if v['bsb']),'with bsb link')
    show=sys.argv[1:]
    for k,r in RX.items():
        h=[(n,m) for n,v in sorted(O.items()) for m in re.finditer(r,v['text'])]
        print(f'## {k}: {len(h)} hits in {len({n for n,_ in h})} records')
        if k in show:
            for n,m in h: print('  ',n.split('Clm')[-1],'|',O[n]['text'][max(0,m.start()-110):m.end()+130])

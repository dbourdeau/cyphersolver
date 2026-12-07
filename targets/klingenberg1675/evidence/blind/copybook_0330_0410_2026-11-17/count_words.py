"""count8.py: strict count for the C08 Klingenberg letters. Decode = decode_once.py (upstream dec1/SIGN, v4 frozen);
a word (gloss span, intended word written after decoding) is SURE only if its groups decode letter for letter to it."""
import importlib.util,sys
spec=importlib.util.spec_from_file_location('d','decode_once.py'); d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
table=d.load('_key_frozen/maps_table_M3.json'); words=d.load('_key_frozen/maps_words_v4.json')
TW=TS=WW=WS=0
for ID in sys.argv[1:]:
    rows=[l.rstrip('\n').split('\t') for l in open(ID+'/BLIND.tsv',encoding='utf-8') if l.strip()][1:]
    dec=[]
    for img,ln,toks,cw in rows:
        for kind,raw in d.parse(toks):
            if kind!='T': continue
            t=raw.rstrip('~'); core=t.replace('"','')
            dec.append('[?]' if '?' in core else d.dec1('N' if core.isdigit() else 'L',core,table,words))
    G=[l.split() for l in open(ID+'/gloss.tsv',encoding='utf-8') if l.strip()]
    used=[]; ws=0; ts=0; lines=[]
    for a,b,w in G:
        a=int(a); b=int(b); used+=range(a,b+1); dd=''.join(dec[a:b+1]).lower(); ok=dd==w
        ws+=ok; ts+=(b-a+1)*ok; lines.append('%d-%d\t%s\t%s\t%s'%(a,b,dd,w,'S' if ok else 'N'))
    assert sorted(used)==list(range(len(dec))),'gloss does not cover every token once'
    open(ID+'/judging.tsv','w',encoding='utf-8').write('span\tdecode\tintended\tclass\n'+'\n'.join(lines)+'\n')
    print('%s: words %d sure %d = %.3f ; tokens %d strict %d = %.3f'%(ID,len(G),ws,ws/len(G),len(dec),ts,ts/len(dec)))
    TW+=len(G);WS+=ws;TS+=len(dec);WW+=ts
print('all: words %d sure %d = %.3f ; tokens %d strict %d = %.3f'%(TW,WS,WS/TW,TS,WW,WW/TS))

import json,urllib.request,urllib.parse,time,os,re,sys
def G(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=120).read()
Q=['title:(bagawat)', 'title:(christian documents nubia)', 'title:(temples nubie kalabchah)', 'title:(debod bis bab kalabsche)', 'title:(philae inscriptions)', 'title:(faras)', 'title:(churches lower nubia)', 'title:(gebel barkal OR ghazali)', 'title:(kellia)', 'title:(MIFAO)', 'title:(FIFAO)', 'title:(BdE) AND egypt', 'title:(BIFAO)', 'title:(cASAE)', 'title:(ASAE)', 'title:(theban graffiti)', 'title:(rock drawings upper egypt)', 'title:(graffiti deir el bahari)', 'title:(deir el bahari coptic)', 'title:(medinet habu)', 'title:(christian egypt)', 'title:(coptic monasteries)', 'title:(couvents pres de sohag)', 'title:(coptic egypt)', 'title:(egypt exploration fund archaeological report)', 'title:(oxyrhynchus papyri)', 'title:(greek papyri coptic)', 'title:(papyri michaelidae)', 'title:(coptic magical texts)', 'title:(ausgewahlte koptische zaubertexte)', 'title:(coptic studies)', 'title:(coptica)', 'title:(crum memorial)', 'title:(old nubian)', 'title:(qasr ibrim)', 'title:(wadi sarga)', 'title:(wadi natrun)', 'title:(st anthony red sea monastery)', 'title:(st paul monastery red sea)', 'title:(esna coptic)', 'title:(antinoe)', 'title:(gizeh rifeh)', 'title:(ten years excavations OR beni hasan coptic)', 'title:(sinai inscriptions)', 'title:(coptic grammar)', 'title:(coptic palaeography)', 'title:(album paleographie copte)', 'title:(koptische palaographie)', 'title:(dictionnaire archeologie chretienne)', 'title:(griechische palaeographie gardthausen)', 'title:(paleographie grecque)', 'title:(greek palaeography)', 'title:(monumenta ad copticam)', 'title:(fragmenta copto-sahidica)', 'title:(zoega)', 'title:(bibliotheca bodleiana coptic)', 'title:(coptic biblical texts)', 'title:(coptic psalter)', 'title:(papyrus codex gospel coptic)']
pat=re.compile(r'(?i)cryptogr|kryptogr|crittogr|geheimschr|geheimalph|geheimbuch|secret (?:writing|alphabet|characters|script)|\bcipher|\bcypher|chiffrier|en chiffre|écriture secrète|ecriture secrete|litteris arcanis|occultis')
cop=re.compile(r'(?i)copt|kopt|monk|moine|mönch|nubi|egypt|ägypt')
seen=set(l.split('\t')[0] for l in open('done.tsv',encoding='utf-8')) if os.path.exists('done.tsv') else set()
log=open('done.tsv','a',encoding='utf-8'); hits=open('hits2.txt','a',encoding='utf-8')
for q in Q:
    try: d=json.loads(G('https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q+' AND mediatype:texts','fl[]':'identifier','rows':60,'output':'json'})))['response']['docs']
    except Exception as e: print(q,e); continue
    for x in d:
        i=x['identifier']
        if i in seen: continue
        seen.add(i)
        try:
            m=json.loads(G('https://archive.org/metadata/'+i)); f=[y['name'] for y in m['files'] if y['name'].endswith('_djvu.txt')]
            if not f or m['metadata'].get('access-restricted-item'): log.write(i+'\tno\n'); continue
            t=G('https://archive.org/download/%s/%s'%(i,urllib.parse.quote(f[0]))).decode('utf8','replace')
        except Exception as e: log.write(i+'\terr %s\n'%str(e)[:40]); log.flush(); continue
        L=t.split('\n'); n=0
        for k,l in enumerate(L):
            if pat.search(l):
                c=' '.join(L[max(0,k-5):k+6]); c=re.sub(r'\s+',' ',c)
                if cop.search(c) or len(re.findall(pat,t))<25: hits.write('%s:%d | %s\n'%(i,k+1,c[:700])); n+=1
        log.write('%s\t%s\t%d\t%d\n'%(i,str(m['metadata'].get('title'))[:80],len(t),n)); log.flush(); hits.flush(); time.sleep(.4)
print('finished')

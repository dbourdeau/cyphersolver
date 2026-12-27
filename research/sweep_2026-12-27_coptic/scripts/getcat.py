import json,urllib.request,urllib.parse,time,os,re,sys
def G(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=120).read()
Q=['title:(coptic version new testament northern dialect)','title:(coptic version new testament southern dialect)','title:(monasteries wadi natrun)','title:(new coptic texts monastery macarius)','title:(coptic ostraca)','title:(coptic texts christian period hall)','title:(coptic monuments crum)','title:(coptic manuscripts brought from the fayyum)','title:(theological texts from coptic papyri)','title:(varia coptica)','title:(catalogus codicum copticorum)','title:(codices coptici vaticani)','title:(koptische texte)','title:(corpus papyrorum raineri)','title:(manuscrits coptes)','title:(monuments coptes)','title:(monastere necropole baouit)','title:(baouit)','title:(coptic texts university michigan)','title:(coptic inscriptions)','title:(koptische rechtsurkunden)','title:(koptische miscellen)','title:(koptische studien)','title:(manuscrits coptes musee leide)','title:(bibliotheca pierpont morgan coptic)','title:(coptic manuscripts pierpont morgan)','title:(actes des martyrs copte)','title:(coptic martyrdoms)','title:(coptic homilies)','title:(coptic apocrypha)','title:(saqqara monastery apa jeremias)','title:(koptische urkunden)','title:(koptische inschriften)','title:(catalogue general antiquites coptic)','title:(revue egyptologique)','title:(recueil de travaux philologie archeologie egyptiennes)','title:(oriens christianus)','title:(bulletin institut francais archeologie orientale)','title:(proceedings society biblical archaeology)','title:(zeitschrift agyptische sprache)','title:(aegyptus rivista papirologia)','title:(bulletin societe archeologie copte)','title:(annales service antiquites egypte)','title:(journal egyptian archaeology)','title:(le museon)']
pat=re.compile(r'(?i)cryptogr|kryptogr|crittogr|geheimschr|geheimalph|geheimbuch|secret (?:writing|alphabet|characters|script)|\bcipher|\bcypher|chiffrier|en chiffre|écriture secrète|ecriture secrete|litteris arcanis|occultis')
cop=re.compile(r'(?i)copt|kopt|monk|moine|mönch|nubi|egypt|ägypt')
seen=set(l.split('\t')[0] for l in open('done.tsv',encoding='utf-8')) if os.path.exists('done.tsv') else set()
log=open('done.tsv','a',encoding='utf-8'); hits=open('hits.txt','a',encoding='utf-8')
for q in Q:
    try: d=json.loads(G('https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q+' AND mediatype:texts','fl[]':'identifier','rows':40,'output':'json'})))['response']['docs']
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

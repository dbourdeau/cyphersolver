import urllib.request,urllib.error,re,time,html,os,sys
done={l.split('\t')[0] for l in open('bdl_rec.tsv',encoding='utf8')} if os.path.exists('bdl_rec.tsv') else set()
out=open('bdl_rec.tsv','a',encoding='utf8')
L=[l.rstrip('\n').split('\t') for l in open('bdl_all.tsv',encoding='utf8')]
L=[l for l in L if re.search('Queriniana|Angelo Mai|Teresiana|Laudense',l[4])]
L.sort(key=lambda l:0 if 'Queriniana' in l[4] else 1 if 'Teresiana' in l[4] else 2)
for l in L:
    if l[0] in done: continue
    for a in range(2):
        try:
            t=urllib.request.urlopen(urllib.request.Request('https://www.bdl.servizirl.it/vufind/Record/'+l[0],headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=60).read().decode('utf8','replace'); break
        except urllib.error.HTTPError as e:
            print(e.code,l[0],flush=True); t=''
            if e.code in (403,429): sys.exit()
            break
        except Exception as e: print(e,l[0],flush=True); t=''; time.sleep(60)
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]*>',' ',re.sub(r'(?s)<script.*?</script>','',t))))
    d=(re.search(r' Data: (.*?) (?:Contenuto|Collezione|Lingua|Descri|Materia|Autore|Titolo|Istituto|Tipo)',t) or [0,''])[1]
    c=(re.search(r'Contenuto manoscritto: (.*?) Collezione',t) or [0,''])[1]
    out.write('\t'.join([l[0],l[1],l[4],d,c[:200]])+'\n'); out.flush(); time.sleep(3)
print('DONE')

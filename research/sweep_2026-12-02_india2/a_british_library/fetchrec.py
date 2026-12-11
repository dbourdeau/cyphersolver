import json,re,html,urllib.request,time,sys,glob
def clean(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()
D={}
for fn in glob.glob('raw/*.jsonl'):
    for l in open(fn,encoding='utf8'):
        r=json.loads(l);D[r['reference_ssi']]=r
pat=re.compile(sys.argv[1])
for ref,r in D.items():
    if not pat.match(ref): continue
    fn='raw/records/'+re.sub(r'\W+','_',ref)+'.html'
    try: t=open(fn,encoding='utf8').read()
    except:
        try:
            t=urllib.request.urlopen(urllib.request.Request('https://searcharchives.bl.uk/catalog/'+r['id'],headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf8','replace')
        except Exception as e:
            print('FAIL',ref,e); time.sleep(3); continue
        open(fn,'w',encoding='utf8').write(t); time.sleep(1.1)
    f=dict((k,clean(v)) for k,v in re.findall(r'<dt class="blacklight-(\w+)[^"]*">.*?</dt>\s*<dd class="[^"]*">(.*?)</dd>',t,re.S))
    s=f.get('title_tsi','')+' || '+f.get('scope_and_content_tsi','')
    print('##',ref,r.get('date_range_tsi'),'len',len(s))
    for m in list(re.finditer(r'.{0,330}(cypher|cipher|in code|decipher|decypher).{0,330}',s,re.I))[:3]: print('   >',m.group(0))

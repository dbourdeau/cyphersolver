# Modena, Archivio Capitolare: page images linked from the category pages (mo_*.html). args: ends|all  book...
import re,glob,sys,os,time,urllib.request,urllib.error,urllib.parse

mode=sys.argv[1]; B={}
for f in sorted(glob.glob('mo_*.html'),key=lambda f:(f.split('_')[1],len(f),f)):
    for m in re.finditer(r'/images/ACMo_Codici/thumbnails/\d+x\d+/([^/"]+)/([^"]+\.jpg)',open(f,encoding='utf8',errors='replace').read()):
        B.setdefault(m[1],[]).append(m[2]) if m[2] not in B.get(m[1],[]) else 0
if len(sys.argv)<3: print({k:(len(v),v[0],v[-1]) for k,v in B.items()}); sys.exit()
for k in sys.argv[2:]:
    v=sorted(B[k]); S=v if mode=='all' else v[:7]+v[-8:]
    os.makedirs('mod/'+k,exist_ok=True)
    for x in S:
        o='mod/%s/%s'%(k,x)
        if os.path.exists(o): continue
        try: b=urllib.request.urlopen(urllib.request.Request('https://www.archiviodiocesano.mo.it/images/ACMo_Codici/%s/%s'%(k,urllib.parse.quote(x)),headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=60).read(); open(o,'wb').write(b)
        except urllib.error.HTTPError as e:
            print(e.code,o,flush=True)
            if e.code in (403,429): sys.exit()
        except Exception as e: print(e,o,flush=True)
        time.sleep(2)
    print(k,len(S),flush=True)

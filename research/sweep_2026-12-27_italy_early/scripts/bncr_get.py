# end leaves of BNC Rome books dated to 1150 or before; stops at the first 403/429
import urllib.request,urllib.error,re,time,html,os,sys
B='http://digitale.bnc.roma.sbn.it/tecadigitale/'
H={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}
def get(u,n=0):
    try: return urllib.request.urlopen(urllib.request.Request(u.replace(' ','%20'),headers=H),timeout=90).read()
    except urllib.error.HTTPError as e:
        if e.code in (403,429): print('STOP',e.code,u,flush=True); sys.exit()
        return b''
    except Exception as e:
        if n<1: time.sleep(20); return get(u,n+1)
        print('ERR',u,e,flush=True); return b''
    finally: time.sleep(2)
ids=[l.strip() for l in open('bncr_list.tsv',encoding='utf8') if l.strip()]
def rank(i): return 0 if re.search('SESS|FARF',i) else 1 if re.search('GR_|GRECI|Subiaco|VALLE|GREG|CLAUS|EBOR',i) else 2
ids.sort(key=rank)
os.makedirs('bncr',exist_ok=True)
log=open('bncr_books.tsv','a',encoding='utf8')
done={l.split('\t')[0] for l in open('bncr_books.tsv',encoding='utf8')}
for i in ids:
    k=i.split('/')[0]
    if k in done: continue
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]*>',' ',re.sub(r'(?s)<script.*?</script>','',get(B+'manoscrittoantico/'+i+'/1').decode('utf8','replace')))))
    g=lambda p:(re.search(p,t) or [None,''])[1].strip()
    ti=g(r'Titolo: (.*?) (?:Datazione|Nomenclatura|Autore)'); d=g(r'Datazione: (.*?) (?:Nomenclatura|Dimensioni|Luogo)'); n=g(r'Totale immagini: ([\d.]+)').replace('.',''); s=g(r'Segnatura: (.*?) (?:Manus|Identificativo)')
    y=[int(x) for x in re.findall(r'\d{3,4}',d)]
    use=bool(n) and (not y or min(y)<=1150)
    if use:
        n=int(n); P=sorted(set(list(range(3,9))+list(range(max(2,n-11),n-3))))
        os.makedirs('bncr/'+k,exist_ok=True)
        for p in P:
            f='bncr/%s/%04d.jpg'%(k,p)
            if not os.path.exists(f):
                b=get(B+'img/manoscrittoantico/%s/%d/full'%(i,p))
                if b: open(f,'wb').write(b)
    log.write('\t'.join([k,s,ti[:90],d,str(n),'seen' if use else 'later'])+'\n'); log.flush()
print('DONE')

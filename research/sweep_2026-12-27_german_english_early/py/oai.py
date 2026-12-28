import subprocess,re,time,sys,urllib.parse
base='https://digital.dombibliothek-koeln.de/oai?'; q='verb=ListRecords&metadataPrefix=oai_dc&set=ddbkha'; n=0
while q:
    p=f'dl/k_rec_{n:03d}.xml'
    c=subprocess.run(['curl','-s','-L','-m','90','-A','Mozilla/5.0','-o',p,'-w','%{http_code}',base+q],capture_output=True,text=True).stdout
    t=open(p,encoding='utf8').read(); print(n,c,len(t),t.count('<record>'),flush=True)
    if c!='200' or 'Verifying your browser' in t: break
    m=re.search(r'<resumptionToken[^>]*>([^<]+)<',t); q='verb=ListRecords&resumptionToken='+urllib.parse.quote(m[1]) if m else None
    n+=1; time.sleep(2)

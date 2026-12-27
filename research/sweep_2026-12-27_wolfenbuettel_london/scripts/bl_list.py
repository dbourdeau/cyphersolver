# bl_list.py : every BL item with date range <=1100 and images back online (facet iiif.bl.uk) -> bl.json
import re,html,json,subprocess,time
R=[];p=1
while True:
    u=f"https://searcharchives.bl.uk/?f%5Burl_stub_si%5D%5B%5D=iiif.bl.uk&per_page=100&date_range%5Bfrom%5D=-500&date_range%5Bto%5D=1100&page={p}"
    t=subprocess.run(['curl','-s','-m','90','-A','manuscript-research-script/1.0',u],capture_output=True).stdout.decode('utf8','replace')
    A=re.findall(r'<article data-document-id="([^"]+)".*?</article>',t,re.S); B=re.findall(r'<article data-document-id=.*?</article>',t,re.S)
    for i,b in zip(A,B):
        d={'id':i}
        for k,v in re.findall(r'<dt class="blacklight-(\w+?)_[a-z]+ [^>]*>.*?</dt>\s*<dd[^>]*>(.*?)</dd>',b,re.S): d[k]=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',v))).strip()
        d['man']=re.findall(r'manifest=([^"]+)"',b); R.append(d)
    m=re.search(r'of <strong>([\d,]+)',t); print(p,len(B),m and m.group(1),flush=True)
    if len(B)<100: break
    p+=1; time.sleep(2.5)
json.dump(R,open('bl.json','w',encoding='utf8'),ensure_ascii=False,indent=0)

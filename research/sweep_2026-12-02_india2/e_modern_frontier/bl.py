import re,sys,time,urllib.parse,urllib.request,html
q=sys.argv[1]; pages=int(sys.argv[2]) if len(sys.argv)>2 else 1
for p in range(1,pages+1):
    u='https://searcharchives.bl.uk/?'+urllib.parse.urlencode(dict(search_field='all_fields',q=q,per_page=100,page=p))
    try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf8','replace')
    except Exception as e: print('ERR',e); break
    m=re.search(r'([\d,]+)\s+(?:results|entries|items)',t); 
    if p==1: print('##',q,m.group(0) if m else '?')
    docs=re.findall(r'<a[^>]*href="(/catalog/[^"]+)"[^>]*>(.*?)</a>',t,re.S)
    for h,x in docs:
        x=re.sub(r'<[^>]+>','',x); x=html.unescape(re.sub(r'\s+',' ',x)).strip()
        if x: print(h,'|',x[:200])
    time.sleep(1)

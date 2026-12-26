"""OPAC advanced search on the Date field: shelfmark, digitised flag and the items' text. Args: outfile date-term ..."""
import http.cookiejar,urllib.request,urllib.parse,re,sys,time,html,json
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
op.addheaders=[('User-Agent',UA),('Referer','https://opac.vatlib.it/mss/'),('Accept-Language','en')]
clean=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
op.open('https://opac.vatlib.it/mss/',timeout=60).read()
out=open(sys.argv[1],'a',encoding='utf8')
for term in sys.argv[2:]:
    p=1
    while True:
        q=[('sm','oa')]+[('rt[]',x) for x in('01','02','03','04')]+[('f_j[]',0),('f_v[]',term),('f_f[]',4),('f_l[]',0),('f_o[]',0),('r',100),('p',p)]
        t=op.open('https://opac.vatlib.it/mss/search?'+urllib.parse.urlencode(q),timeout=90).read().decode('utf8','replace')
        m=re.search(r'([\d.,]+)\s*results? found',clean(t)); n=int(re.sub(r'\D','',m[1])) if m else 0
        B=t.split('<div class="result">')[1:]
        for b in B:
            s=re.search(r'<a href="/mss/detail/([^"]+)">',b)
            if s: out.write(json.dumps({'term':term,'sm':s[1],'dig':'document-not-digitised' not in b,'text':clean(b)[:600]},ensure_ascii=False)+'\n')
        out.flush(); print(term,p,n,len(B),flush=True); time.sleep(3)
        if p*100>=n or not B: break
        p+=1

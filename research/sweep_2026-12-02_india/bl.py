import urllib.request,urllib.parse,re,time,html
Q=['Mahanubhava','Mahānubhāva','mahanubhav','cipher Sanskrit','cipher Hindi','cipher Marathi','secret script','secret writing manuscript India','"secret code" Sanskrit','cryptic script','unknown script','undeciphered','unidentified script','cipher Persian letter India','coded language manuscript','Śaṇmukhakalpa','aṅkapallavī','sakala lipi']
for q in Q:
    for f in ('&f%5Bcollection_area_ssi%5D%5B%5D=Endangered+Archives+Programme',''):
        if not f and not re.search('Mah|mah|ciph|cipher|lipi',q): continue
        u='https://searcharchives.bl.uk/?search_field=all_fields&per_page=20&q='+urllib.parse.quote(q)+f
        try:t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=50).read().decode()
        except Exception as e: print(q,e);continue
        n=re.search(r'of <strong>([\d,]+)|numberOfItems" content="(\d+)',t) ; n=(n.group(1) or n.group(2)) if n else '?'
        tt=[html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in re.findall(r'<h3[^>]*>(.*?)</h3>',t,re.S)]
        print('##',q,'EAP' if f else 'all',n,' | '.join(re.sub(r'\s+',' ',x)[:75] for x in tt[:8]),flush=True); time.sleep(1.5)

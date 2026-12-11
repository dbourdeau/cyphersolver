import json,re,time,urllib.parse,urllib.request
Q=['"mughal" "in cipher" murad aurangzib letter key','"cipher" "Faiyaz-ul-Qawanin" murad','"cipher" "Adab-i-Alamgiri"','"cipher" "Haft Anjuman"','"letters in cipher" rajput jaipur records','"in cipher" jaipur vakil report','"cypher" "Jaipur Records" hindi letter','"cipher" "Marwari" letter 18th century archives','"in cipher" peshwa daftar letter','"code words" maratha spies letters peshwa','"cipher" hingne daftar','"cipher" nizam persian news-letter','"in cypher" Persian letter Tippoo intercepted','"in cypher" Mahratta vakeel letter intercepted','"cypher" Sindia letter Persian intercepted 1803','"cypher" Holkar Runjeet Sing letter intercepted','"cypher" Nepal rajah letter intercepted 1814','"in cipher" mahratta Nagpur raja letter 1817 intercepted','"secret cypher" Baroda OR Poona native letter','"undeciphered" cipher letter Indian raja','"secret characters" Oriya copper plate OR manuscript','"cipher" mutiny 1857 letter native code','"secret writing" Sikh Gurmukhi letters cipher','"Muladeviya" inscription cipher','"Muladeviya" script inscription Mysore','"cryptic inscription" kannada cipher','"cryptogram" inscription sanskrit Hoysala OR Vijayanagara','"secret alphabet" thugs OR traders India script cipher','"mercantile cipher" India traders secret numerals script','"secret script" Ceylon Sinhalese manuscript cipher','"cipher" pali manuscript Burma secret letters','"secret script" Nepal manuscript sanskrit cipher colophon','"secret script" Kashmir sarada manuscript cipher','"cipher" Assamese OR Ahom manuscript secret script','"sandhya-bhasha" cipher alphabet manuscript tantric "secret alphabet"','"Simhala" "sankhya" cipher ola manuscript secret','"charms" Sinhalese secret cipher letters manuscripts','"cipher" Balinese OR Javanese manuscript secret script','"secret code" Goa Konkani OR Saraswat letters cipher']
out=open('raw/fts2_hits.jsonl','w',encoding='utf8'); seen=set()
for q in Q:
    u='https://archive.org/services/search/beta/page_production/?'+urllib.parse.urlencode(dict(service_backend='fts',user_query=q,hits_per_page=15,page=1))
    try:
        h=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))['response']['body']['hits']
    except Exception as e: print('##',q,e);continue
    print('##',q,h['total'])
    for x in h['hits']:
        f=x['fields'];s=re.sub(r'\s+',' ',' / '.join(x.get('highlight',{}).get('text',[''])).replace('{{{','').replace('}}}',''))
        out.write(json.dumps([q,f.get('identifier'),f.get('title'),f.get('page_num'),s],ensure_ascii=False)+'\n')
        m=re.search(r'.{0,90}(cipher|cypher|secret (script|alph|char|writ|code)|cryptic insc|cryptogr|uladev|code words).{0,130}',s,re.I)
        k=s[:60]
        if m and k not in seen: seen.add(k); print('  ',f.get('identifier')[:40],'|',m.group(0))
    time.sleep(1)

import json,re,time,urllib.parse,urllib.request
Q=['"code language" vakil report Jaipur','"in code language" arzdasht','"code language" arzdashts rulers of Jaipur','"coded" vakil reports Amber Mughal court','"code words" Rajasthani letter Jodhpur vakil','"written in code" Rajasthani document','"in code" Rajasthani letters rulers of Amber','"descriptive list" "vakil reports" rulers of Amber code','"Jaipur records" "secret code" Jai Singh','"secret code" Durgadas letter','"secret code" Ajit Singh letter Mughal','"cipher" Mewar Maharana letter Persian','"secret code" Maratha vakil Delhi Hingane','"सांकेतिक भाषा" पत्र जयपुर','"गुप्त लिपि" पत्र जयपुर राजस्थान','"अंकों में" गुप्त लिपि पत्र','"सांकेतिक" वकील रिपोर्ट','"गुप्त भाषा" पेशवा पत्र','"गुप्तलिपी" मराठी पत्र','"सांकेतिक लिपी" पेशवे दप्तर']
for q in Q:
    u='https://archive.org/services/search/beta/page_production/?'+urllib.parse.urlencode(dict(service_backend='fts',user_query=q,hits_per_page=15,page=1))
    try:h=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))['response']['body']['hits']
    except Exception as e: print('##',q,e);continue
    print('##',q,h['total'])
    for x in h['hits']:
        s=re.sub(r'\s+',' ',' / '.join(x.get('highlight',{}).get('text',[''])).replace('{{{','').replace('}}}',''))
        m=re.search(r'.{0,110}(code language|in code|coded|secret code|cipher|सांकेतिक|गुप्त ?लिप|गुप्त भाषा|अंकों).{0,130}',s)
        if m: print('  ',x['fields']['identifier'][:40],'|',m.group(0))
    time.sleep(1)

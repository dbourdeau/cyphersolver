import json,re,time,urllib.parse,urllib.request,sys
Q=['"written in cipher" sanskrit manuscript','"secret script" mahanubhava','"secret script" mahanubhav manuscript','"cipher" mahanubhava manuscript','"sakala lipi" mahanubhava','"sundari lipi"','"sundari script" mahanubhava','"cryptic script" sanskrit manuscript','"secret writing" mlecchita vikalpa manuscript','"secret alphabet" jain manuscript','"secret characters" sanskrit manuscript','"ankapallavi"','"anka pallavi"','"ankapalli"','"muladevi" script manuscript','"muladeviya" cipher','"cipher writing" india manuscript','"cryptographic" sanskrit manuscript catalogue','"cryptography" ancient india manuscript','"cipher code" mahanubhava','"gudha lekhya"','"moolabhadri"','"mulabhadra" secret language','"secret code" malayalam palm leaf','"script not identified" manuscript sanskrit','"unknown characters" sanskrit manuscript catalogue palm-leaf','"undeciphered script" manuscript nepal','"letters in cipher" maratha','"cipher letters" peshwa','"secret cipher" nana fadnavis','"cipher" tipu sultan letters','"cipher" persian letter holkar','"cipher" hyder ali letter','"cipher" ranjit singh letter','"letter in cipher" nepal durbar','"secret script" bengal tantra manuscript','"secret script" tibetan tantric manuscript','"cryptic characters" manuscript orissa','"secret script" orissa palm leaf','"secret writing" tamil siddha palm leaf','"code language" sanskrit manuscript catalogue','"katapayadi" cipher manuscript "secret"','"अंकपल्लवी"','"गुप्तलिपि" हस्तलिखित','"सकळ लिपी"','"सुंदरी लिपी"','"सांकेतिक लिपी" महानुभाव','"सांकेतिक लिपि" हस्तलिखित','"મૂળદેવી" લિપિ','"અંકપલ્લવી"']
out=open('raw/fts_hits.jsonl','a',encoding='utf8')
for q in Q:
    u='https://archive.org/services/search/beta/page_production/?'+urllib.parse.urlencode(dict(service_backend='fts',user_query=q,hits_per_page=15,page=1))
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
        h=d['response']['body']['hits']; print('##',q,h['total'])
        for x in h['hits']:
            f=x['fields'];s=x.get('highlight',{}).get('text',[''])
            s=re.sub(r'\s+',' ',' / '.join(s))[:330]
            out.write(json.dumps([q,f.get('identifier'),f.get('title'),f.get('page_num'),s],ensure_ascii=False)+'\n')
            print('  ',f.get('identifier'),'|',str(f.get('title'))[:50],'|',f.get('page_num'),'|',s[:230])
    except Exception as e: print('##',q,'ERR',e)
    time.sleep(1)

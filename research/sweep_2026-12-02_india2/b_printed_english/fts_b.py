import json,re,time,urllib.parse,urllib.request,sys
Q=['"in cypher" "persian correspondence"','"written in cypher" resident durbar','"letter in cypher" nana farnavis','"letter in cypher" peshwa','"in cipher" peshwa letter','"letters in cipher" nizam','"cypher letter" governor general','"cipher letter" resident','"in cypher" residency correspondence poona','"cipher" "secret correspondence" mahratta','"in cypher" tippoo','"cypher" scindia letter','"cipher" "ranjit singh" letter','"in cypher" "fort st. george" despatch','"in cypher" "fort william" secret consultations','"not deciphered" letter india','"could not be deciphered" letter cypher','"in code" letter "resident at"','"secret language" letter durbar','"code language" "national register of private records"','"cypher" "national register of private records"','"cipher" "historical records commission" exhibits','"letters in cypher" mysore','"cipher letters" hyderabad','"letters in cipher" hastings','"in cypher" "select committee" bengal','"cypher" "nepal" resident hodgson letter','"cipher" lahore durbar vakil letter','"in cipher" mutiny delhi letter','"cipher message" mutiny delhi 1857','"in cypher" "wellesley" despatches','"cypher" "malcolm" letter','"cypher" "elphinstone" letter','"cypher" "metcalfe" letter','"in cipher" "kirkpatrick"','"cypher" "jonathan duncan" bombay','"in cypher" "bombay" secret department 18th century','"cypher" "carnatic" nawab letter english','"in cypher" "dutch" ceylon letter','"cipher" "portuguese" goa viceroy letter english calendar','"letters written in cipher" india company','"private correspondence" "in cypher" india','"cypher" "tanjore" raja letter','"cypher" "travancore" resident letter','"cypher" "baroda" resident letter','"letter in cypher" "agra"','"cypher" "jodhpur" OR "jaipur" resident letter','"in cypher" "calendar of" india office','"descriptive list" "cypher"','"cypher" "anglo-sikh"','"in cipher" "afghan" letter kabul','"cipher" "shuja" letter kabul','"cypher" "burnes" letter','"cypher" "macnaghten"']
out=open('raw/fts_b.jsonl','a',encoding='utf8')
for q in Q:
    for pg in (1,2):
        u='https://archive.org/services/search/beta/page_production/?'+urllib.parse.urlencode(dict(service_backend='fts',user_query=q,hits_per_page=20,page=pg))
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
            h=d['response']['body']['hits']
            if pg==1: print('##',q,h['total'],flush=True)
            for x in h['hits']:
                f=x['fields'];s=x.get('highlight',{}).get('text',[''])
                s=re.sub(r'\s+',' ',' / '.join(s))
                out.write(json.dumps([q,f.get('identifier'),f.get('title'),f.get('page_num'),s],ensure_ascii=False)+'\n')
            out.flush()
            if len(h['hits'])<20: break
        except Exception as e: print('##',q,'ERR',e,flush=True)
        time.sleep(1)

import json,urllib.parse,urllib.request,time,re,glob,os
Q=['title:"Hodgson" AND (nepal OR "brian houghton")','title:"Nepal" AND (resident OR correspondence OR "political relations")','title:"Punjab government records"','title:"Lahore political diaries"','title:"Punjab past and present"','title:"Punjab records"','title:"Mutiny" AND (selections OR "foreign department" OR narrative OR "letters despatches")','title:"Forrest" AND ("state papers" OR selections OR mutiny)','title:"Wellesley" AND (despatches OR correspondence OR "notes relative")','title:"Cornwallis" AND correspondence','title:"Warren Hastings" AND (letters OR memoirs OR correspondence)','title:"Malcolm" AND ("life and correspondence" OR "political history" OR "life of")','title:"Metcalfe" AND (papers OR correspondence OR "selections")','title:"Kaye" AND (mutiny OR "sepoy war" OR "administration of the east india")','title:"Delhi" AND (residency OR "agency" OR "chronicle" OR "mutiny")','title:"Private correspondence"  AND india','title:"hyderabad" AND (archives OR "records" OR "report")','title:"Baroda" AND (records OR archives)','title:"Mysore" AND (records OR "archaeological" OR "report")','title:"Travancore" AND (records OR archives OR "state manual")','title:"Rajasthan history congress"','title:"Regional records survey"','title:"records survey committee"','title:"Journal of Indian History" AND mediatype:texts','title:"Calendar of Madras" OR title:"Madras despatches" OR title:"Madras records"','title:"home miscellaneous" AND india','title:"Selections from the records" AND (bombay OR madras OR bengal OR "government of india")','title:"Fort St. George" AND (despatches OR diary OR letters)','title:"Anglo-Sikh" OR title:"Sikh" AND (correspondence OR documents OR "english records")','title:"Tipu" OR title:"Tippoo" AND (letters OR despatches OR records)','title:"Peshwa" AND (records OR diaries OR letters)','title:"Maratha" AND (letters OR "english records" OR "records")','title:"Bengal secret" OR title:"secret consultations" OR title:"secret proceedings"','title:"Imperial Record Department" OR title:"National Archives of India" AND (list OR catalogue OR calendar)','title:"press list"','title:"calendar of" AND (india OR persian OR "indian state")']
done=set()
for g in glob.glob('raw/grab_done*.txt'): done|=set(open(g).read().split())
ids={}
for q in Q:
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode(dict(q='('+q+') AND mediatype:texts',rows=60,output='json'))+'&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year'
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
        print(d['response']['numFound'],q[:70],flush=True)
        for x in d['response']['docs']:
            t=x.get('title'); t=' '.join(t) if isinstance(t,list) else str(t)
            ids[x['identifier']]=t
    except Exception as e: print('ERR',q[:50],e,flush=True)
    time.sleep(1)
json.dump(ids,open('raw/extra_ids.json','w'),ensure_ascii=False)
print(len(ids))

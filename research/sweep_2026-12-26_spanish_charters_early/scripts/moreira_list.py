import json,urllib.request,time,re,collections
H={'User-Agent':'Mozilla/5.0'};A='https://digitarq.arquivos.pt/api/rdigital/'
rid=[r['id'] for r in json.load(open('tt.json',encoding='utf8')) if r['id'].startswith('1afc02b7')][0]
def g(u): b=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=50).read());time.sleep(3);return b
L=[tuple(x) for x in json.load(open('m01.json'))] if 0 else []
good=None
for q in ('fromIndex','offset','start','page'):
    r=g(A+rid+f'?{q}='+('100' if q!='page' else '1')+('&max=100'));print(q,r['fromIndex'],r['results'][0]['name'])
    if not r['results'][0]['name'].endswith('M01-02_m0001.jpg'): good=q;break
print(good)
if good:
    for k in ((0,100,200) if good!='page' else (0,1,2)):
        for x in g(A+rid+f'?{good}={k}&max=100')['results']:
            if (x['id'],x['name']) not in L: L.append((x['id'],x['name']))
    json.dump(L,open('m01.json','w'));c=collections.Counter(re.search(r'M01-(\w+?)_m',n).group(1) if re.search(r'M01-(\w+?)_m',n) else n for _,n in L);print(len(L),c)

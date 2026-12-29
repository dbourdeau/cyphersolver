import json,urllib.request,concurrent.futures as cf,http.client,urllib.parse
r=json.load(urllib.request.urlopen('https://huggingface.co/api/datasets/PleIAs/French-PD-Newspapers/tree/main?recursive=true&limit=1000',timeout=40))
fs=[(x['path'],x['size']) for x in r if x['path'].endswith('.parquet')];print(len(fs),sum(s for _,s in fs)/1e9,'GB',fs[:2])
def loc(p):
    c=http.client.HTTPSConnection('huggingface.co',timeout=30);c.request('HEAD','/datasets/PleIAs/French-PD-Newspapers/resolve/main/'+urllib.parse.quote(p));q=c.getresponse();return p,q.status,q.getheader('Location')
with cf.ThreadPoolExecutor(8) as ex:o=list(ex.map(loc,[p for p,_ in fs]))
json.dump(o,open('cdn.json','w'));print(sum(1 for x in o if x[1]==302),o[0][2][:80])

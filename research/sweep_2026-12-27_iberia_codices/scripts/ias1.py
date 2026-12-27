import urllib.request,urllib.parse,json,sys
sys.stdout.reconfigure(encoding='utf-8')
u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':sys.argv[1],'rows':20,'output':'json'})+'&fl[]=identifier&fl[]=title&fl[]=year'
for d in json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'manuscript-research-script/1.0'}),timeout=60))['response']['docs']: print(d['identifier'],'|',str(d.get('title'))[:100],d.get('year'))

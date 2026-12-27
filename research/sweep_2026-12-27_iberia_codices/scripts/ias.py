import urllib.request,urllib.parse,json,time,sys
sys.stdout.reconfigure(encoding='utf-8')
Q=['title:(Collectanea Hispanica) AND creator:Clark','title:(bibliotheca patrum latinorum hispaniensis)','title:(catalogo AND codices AND latinos AND Escorial)','title:(codices AND catedral AND Leon) AND creator:Garcia Villada','title:(Boletin AND Academia AND Historia) AND year:1908','title:(Los manuscritos AND Silos)','title:(histoire AND abbaye AND Silos)','title:(liber mozarabicus sacramentorum)','title:(codices notables) AND creator:Eguren','title:(handschriftenschatze spaniens)','title:(palaeographia iberica)','title:(viage literario) AND creator:Villanueva','title:(codices visigoticos)','title:(paleografia española) AND creator:Millares','title:(escuela paleographica)','title:(manuscritos AND "San Isidoro" AND Leon)','title:(Toledo AND manuscritos AND catedral AND catalogo)','title:(iglesias mozarabes)','title:(inventario AND codices AND alcobacenses)']
for q in Q:
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q+' AND mediatype:texts','rows':14,'output':'json'})+'&fl[]=identifier&fl[]=title&fl[]=year&fl[]=volume'
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'manuscript-research-script/1.0'}),timeout=60))
        print('##',q,r['response']['numFound'])
        for d in r['response']['docs']: print('  ',d['identifier'],'|',str(d.get('title'))[:90],'|',d.get('year'),d.get('volume'))
    except Exception as e: print('##',q,e); 
    sys.stdout.flush(); time.sleep(10)

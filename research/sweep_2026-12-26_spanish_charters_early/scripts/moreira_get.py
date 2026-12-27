import json,urllib.request,time,re,sys
H={'User-Agent':'Mozilla/5.0'};A='https://digitarq.arquivos.pt/api/rdigital/'
L=json.load(open('m01.json'));m=int(sys.argv[1])
for it in sys.argv[2:]:
    f=[x for x in L if re.search(rf'M01-{it}_m0*{m}\.jpg',x[1])]
    if not f: print(it,'none');continue
    try: b=urllib.request.urlopen(urllib.request.Request(A+'dissemination?fileId='+f[0][0],headers=H),timeout=50).read()
    except urllib.error.HTTPError as e: print('HTTP',e.code);sys.exit()
    open(f'tt/m{it}_{m}.jpg','wb').write(b);time.sleep(3)

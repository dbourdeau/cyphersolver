import json,subprocess,time,sys
C=json.load(open('man/168520.json',encoding='utf8'))['sequences'][0]['canvases']
for k in map(int,sys.argv[1:]):
    s=C[k]['images'][0]['resource']['service']['@id']
    print(k,subprocess.run(['curl','-s','-m','60','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',f'im2/K83II_{k:04d}.jpg',f'{s}/full/!1200,1200/0/default.jpg'],capture_output=True,text=True).stdout);time.sleep(3)

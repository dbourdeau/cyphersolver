"""python -I kbig.py <vlid> <label> <x0,y0,w,h pct> <out>: enlarged region of a Cologne page"""
import sys,json,subprocess
i,l,r,o=sys.argv[1:5]
c=json.load(open(f'k/{i}/m.json',encoding='utf8'))['sequences'][0]['canvases']
s=[x['images'][0]['resource']['service']['@id'] for x in c if x['label']==l][0]
print(subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',o,'-w','%{http_code}',f'{s}/pct:{r}/1600,/0/default.jpg'],capture_output=True,text=True).stdout)

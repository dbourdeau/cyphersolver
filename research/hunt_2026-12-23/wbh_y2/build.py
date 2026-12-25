raise SystemExit('Superseded: the JSON files were corrected by hand by the second reader. Running this would undo that.')
import json,os
H=os.path.dirname(os.path.abspath(__file__))
U='https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_%s.pdf#page=%d'
S='CAW-WBH, NDWP Division II, I.301.8.%s, PDF p%s'
def w(n,x): open(os.path.join(H,n),'w',encoding='utf8',newline='\n').write(json.dumps(x,ensure_ascii=False,indent=1)+'\n')
exec(open(os.path.join(H,'data.py'),encoding='utf8').read())
w('ready.json',ready); w('attach.json',attach); w('held.json',held); w('cribs.json',cribs)
print(len(ready),len(attach),len(held),len(cribs))

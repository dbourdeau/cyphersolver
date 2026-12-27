# tei.sh "<shelfmark>" regex : Handschriftenportal description, grep
S="C:/Users/dbour/AppData/Local/Temp/claude/s/525473020022/scratchpad"; cd $S/w3_mu; mkdir -p tei
id=$(PYTHONUTF8=1 python -c "
import json,sys
O=json.load(open('../w3_hsp/early.json',encoding='utf-8'))
print(next((i for i,o in O.items() if o['sh']==sys.argv[1]),''))" "$1"); echo $id
[ -s tei/$id.xml ] || { sleep 2; curl -s -L -m 60 -A "manuscript-research-script/1.0" -o tei/$id.xml -w "%{http_code} %{size_download}\n" "https://handschriftenportal.de/api/tei/$id"; }
PYTHONUTF8=1 python -c "
import re,sys,html
t=open('tei/'+sys.argv[1]+'.xml',encoding='utf-8').read(); t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))); print(len(t))
for m in re.finditer(sys.argv[2],t): print('..',t[max(0,m.start()-160):m.end()+240])" $id "$2"

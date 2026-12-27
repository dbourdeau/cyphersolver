mkdir -p cat
while read id; do id=${id%$'\r'}; [ -s "cat/$id.txt" ] && continue
c=$(curl -sL -m 90 -A "manuscript-research-script/1.0" -o "cat/$id.txt" -w "%{http_code}" "https://archive.org/download/$id/${id}_djvu.txt")
if [ "$c" = 429 ]; then echo STOP $id; rm -f "cat/$id.txt"; exit; fi
if [ "$c" != 200 ]; then rm -f "cat/$id.txt"; sleep 2
n=$(curl -s -m 60 -A "manuscript-research-script/1.0" "https://archive.org/metadata/$id/files" | python -X utf8 -I -c "
import json,sys,urllib.parse
try: F=json.load(sys.stdin)['result']
except Exception: F=[]
print('\n'.join(urllib.parse.quote(f['name']) for f in F if f['name'].endswith('_djvu.txt')))" | tr -d '\r' | head -4)
sleep 2
for m in $n; do curl -sL -m 90 -A "manuscript-research-script/1.0" "https://archive.org/download/$id/$m" >> "cat/$id.txt"; sleep 2; done; fi
echo $id $c $(wc -c < "cat/$id.txt" 2>/dev/null); sleep 2
done
echo ALLDONE

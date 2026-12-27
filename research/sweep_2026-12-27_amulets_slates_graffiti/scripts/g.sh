#!/bin/bash
# g.sh <url> <name>: fetch then make .txt
D="C:/Users/dbour/AppData/Local/Temp/claude/s/525473020022/scratchpad/w4_amulets"
S="$(dirname "$0")"
python "$S/get.py" "$D/dl" "$1" "$2"
f="$D/dl/$2"
case "$(head -c 5 "$f" 2>/dev/null)" in
 %PDF-) pdftotext -layout "$f" "$f.txt";;
 *) python -I -c "import sys,re,html;t=open(sys.argv[1],encoding='utf-8',errors='replace').read();t=re.sub(r'(?is)<(script|style).*?</\1>','',t);t=re.sub(r'(?i)<(br|/p|/div|/li|/tr|/h\d)[^>]*>','\n',t);t=re.sub(r'<[^>]+>','',t);open(sys.argv[1]+'.txt','w',encoding='utf-8').write(re.sub(r'\n\s*\n+','\n',html.unescape(t)))" "$f";;
esac
wc "$f.txt"

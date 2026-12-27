"""txt.py FILE [regex] : strip HTML to text; with a regex print hits in context, else print head. -l lists links."""
import re,sys,html
sys.stdout.reconfigure(encoding='utf8')
a=sys.argv[1:]; links='-l' in a; a=[x for x in a if x!='-l']
n=int(a.pop()) if a[-1].isdigit() else 2500
t=open(a[0],'rb').read()
try:t=t.decode('utf8')
except:t=t.decode('cp1251','replace')
if links:
    for m in re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>',t,re.S): print(m[0],'|',re.sub(r'<[^>]+>|\s+',' ',m[1]).strip()[:90])
    sys.exit()
if '<' in t[:500]: t=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',t,flags=re.S)))
t=re.sub(r'[ \t]+',' ',re.sub(r'\s*\n\s*','\n',t))
if len(a)>1:
    for m in re.finditer(a[1],t,re.I): print('@',m.start(),t[max(0,m.start()-n//2):m.end()+n//2].replace('\n',' / '));print()
else: print(len(t));print(t[:n])

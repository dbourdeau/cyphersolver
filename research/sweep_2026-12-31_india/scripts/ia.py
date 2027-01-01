#!/usr/bin/env python3
"""ia.py ID... : OCR text through metadata -> /stream/; saves ID.txt (pre block only)"""
import sys,json,re,html,urllib.parse; sys.path.insert(0,'/tmp/claude-0/s/285542918479/scratchpad/tool'); from pf import get
for i in sys.argv[1:]:
    p=get(f'https://archive.org/metadata/{i}/files')
    if not p: print(i,'nometa'); continue
    fs=[f['name'] for f in json.load(open(p)).get('result',[]) if f['name'].endswith('_djvu.txt')]
    if not fs: print(i,'NO TEXT'); continue
    for k,f in enumerate(fs):
        q=get(f'https://archive.org/stream/{i}/'+urllib.parse.quote(f),tmo=110)
        if not q: print(i,'fail',f); continue
        t=open(q,encoding='utf8',errors='replace').read(); m=re.search(r'<pre>(.*?)</pre>',t,re.S)
        t=html.unescape(m.group(1) if m else ''); o=f'{i}{"_%d"%k if k else ""}.txt'; open(o,'w').write(t); print(i,f[:60],len(t),o)

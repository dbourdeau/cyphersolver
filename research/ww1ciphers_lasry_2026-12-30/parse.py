"""Split George Lasry's 30 Dec 2026 credit-request list (requests.md) into records.json.
One record per message (a heading followed by a ww1ciphers link), with its part, section,
section request text, fields ("- Name: value") and the raw markdown."""
import json, re, sys, pathlib
here = pathlib.Path(__file__).parent
lines = (here / 'requests.md').read_text(encoding='utf8').splitlines()
heads = [i for i, l in enumerate(lines) if re.match(r'#{1,4} ', l)]
heads.append(len(lines))
part = section = None; section_req = ''
recs = []
for a, b in zip(heads, heads[1:]):
    h = lines[a]; body = lines[a + 1:b]
    lvl = len(h) - len(h.lstrip('#')); title = h.lstrip('#').strip()
    if lvl == 1:
        m = re.match(r'Part (\d+)', title); part = int(m.group(1)) if m else part; section = None; continue
    link = None
    for l in [h] + body[:12]:
        m = re.search(r'https://www\.ww1ciphers\.com/\S+', l)
        if m and (l is h or l.startswith('- ww1ciphers') or 'ww1ciphers: http' in l):
            link = m.group(0); break
    if lvl == 2:
        section = title; section_req = '\n'.join(l for l in body if l.startswith('**What')).strip()
    if not link:
        continue
    f = {}
    for l in body:
        m = re.match(r'- ([A-Z][^:]{1,60}): (.*)', l)
        if m and m.group(1) not in f: f[m.group(1)] = m.group(2).strip()
    m = re.search(r'/m/(\d+)', link)
    recs.append(dict(part=part, section=section, section_request=section_req, title=title,
                     ww1=link.rstrip('.,;)'), mid=m.group(1) if m else None, fields=f,
                     raw='\n'.join(body).strip()))
(here / 'records.json').write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding='utf8')
print(len(recs), 'records')

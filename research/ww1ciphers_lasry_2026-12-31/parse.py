"""Split George Lasry's requests.md of 31 Dec 2026 into records.json (one record per request)."""
import json, re
from pathlib import Path
H = Path(__file__).parent
txt = (H / 'requests.md').read_text(encoding='utf-8').split('\n## Appendix')[0]
parts = re.split(r'^### (R\d{3})\. ', txt, flags=re.M)
out = []
def sec(b, name):
    m = re.search(r'^\*\*' + re.escape(name) + r'[^\n]*\*\*[^\n]*\n\n?(.*?)(?=^\*\*|^####|\Z)', b, re.S | re.M)
    return m.group(1).strip() if m else ''
def line(b, name):
    m = re.search(r'^- ' + re.escape(name) + r': (.*)$', b, re.M)
    return m.group(1).strip() if m else ''
for rid, body in zip(parts[1::2], parts[2::2]):
    head, _, rec = body.partition('\n#### ')
    cs = line(head, 'Cyphersolver')
    r = dict(id=rid, title=head.split('\n')[0].strip(), type=line(head, 'Request type'), cyphersolver=cs,
             targets=list(dict.fromkeys(re.findall(r'\[targets/([\w-]+)\]', cs))),
             catalogue=[int(x) for x in dict.fromkeys(re.findall(r'solve/(\d+)\.html', cs))],
             ww1=list(dict.fromkeys(re.findall(r'ww1ciphers\.com/m/(\d+)', line(head, 'ww1ciphers.com')))),
             date=line(head, 'Date'), archive=line(head, 'Archive reference'),
             now=sec(head, 'What Cyphersolver has now'), change=sec(head, 'Change requested'),
             evidence=sec(head, 'Evidence and dates'), details=sec(head, 'Details'),
             credit=line(rec, 'Credit on ww1ciphers.com'), read=line(rec, 'Code groups read on ww1ciphers.com') or line(rec, 'Reading on ww1ciphers.com'),
             key=line(rec, 'Key / code'), first=line(rec, 'Record first published on ww1ciphers.com'),
             record='#### ' + rec.strip() if rec else '')
    out.append(r)
(H / 'records.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    from collections import Counter
    print(len(out), Counter(r['type'] for r in out))
    for k in ('targets', 'catalogue', 'ww1', 'change', 'credit', 'read', 'now', 'record'):
        print(k, 'missing', sum(not r[k] for r in out))

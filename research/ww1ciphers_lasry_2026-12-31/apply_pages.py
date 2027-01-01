"""Links and credit lines of the copied records on the page of each target, as for his list of 30 December. No reading is printed."""
import html, collections
from common import *
C = json.loads((HERE / 'copied.json').read_text(encoding='utf-8')); R = {r['id']: r for r in json.loads((HERE / 'records.json').read_text(encoding='utf-8'))}
SEC = 'ww1ciphers-readings'; by = collections.OrderedDict()
for i, d in C.items(): by.setdefault(d['target'], []).append(R[i])
E = lambda s: html.escape(' '.join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s).split()))
for t, rs in by.items():
    f = f'docs/{t}.html'
    if not (ROOT / f).exists(): continue
    s = rd(f); have = set(re.findall(r'ww1ciphers\.com/m/(\d+)', s))
    if 'requests of 31 December 2026' in s: continue
    n = len(rs); li = '\n'.join(f'<li><a href="{W}{r["ww1"][0]}" rel="noopener">{E(r["title"])}</a>. Credit there: {E(r["credit"]).rstrip(".")}.</li>' for r in rs)
    p = (f'<p>His requests of 31 December 2026 name {"this message" if n == 1 else f"these {n} messages"}. The {"record is" if n == 1 else "records are"} copied, with the credit '
         f'{"line" if n == 1 else "lines"}, in <a href="https://github.com/dbourdeau/cyphersolver/blob/main/targets/{t}/ww1ciphers_lasry.md">ww1ciphers_lasry.md</a>, and NOTES.md there says how far our own key confirms {"it" if n == 1 else "them"}.</p>\n<ul>\n{li}\n</ul>\n')
    if f'id="{SEC}"' in s:
        a = s.index(f'id="{SEC}"'); b = s.index('</ul>', a) + 6; s = s[:b] + p + s[b:]
    else:
        m = re.search(r'<h2 id="sources"', s)
        if not m: print('no Sources heading:', t); continue
        s = s[:m.start()] + f'<h2 id="{SEC}">Readings on the WWI Cipher Repository</h2>\n<p>George Lasry publishes readings of messages of this group on the WWI Cipher Repository (ww1ciphers.com).</p>\n' + p + '\n' + s[m.start():]
        s = s.replace('<a href="#sources">Sources</a>', f'<a href="#{SEC}">WWI Cipher Repository</a><a href="#sources">Sources</a>', 1)
    wr(f, s); print(t, n, 'section' if have else 'new', end='; ')

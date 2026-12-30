"""Add a 'Readings on the WWI Cipher Repository' section, before Sources, to the page of each target
that apply_targets.py touched. Links and credit lines only; the readings themselves are in the target folder."""
import json, re, html, collections
from common import ROOT, HERE
from apply_targets import by, counts, credit_line   # noqa: E402  (re-runs apply_targets: idempotent)

SEC = 'ww1ciphers-readings'
for t, xs in by.items():
    f = ROOT / 'docs' / f'{t}.html'
    if not f.exists():
        continue
    s = f.read_text(encoding='utf8')
    if f'id="{SEC}"' in s:
        continue
    items = []
    for x in xs:
        c = counts(x['fields'])
        cr = credit_line(x['fields'])
        cr = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'\1', cr)            # markdown links to text
        items.append(f'<li><a href="{html.escape(x["ww1"])}" rel="noopener">{html.escape(x["title"])}</a>'
                     + (f'. {html.escape(c)}' if c else '') + (f'. Credit: {html.escape(cr)}' if cr else '') + '</li>')
    n = len(xs)
    block = (f'<h2 id="{SEC}">Readings on the WWI Cipher Repository</h2>\n'
             f'<p>George Lasry reads {"this message" if n == 1 else f"these {n} messages"} further on the WWI Cipher Repository '
             f'(ww1ciphers.com) than this page does, or reads {"it" if n == 1 else "them"} where this page had no reading. '
             f'He asked on 30 December 2026 for {"it" if n == 1 else "them"} to be recorded here with his credit. '
             f'His readings are copied, with the credit lines, in '
             f'<a href="https://github.com/dbourdeau/cyphersolver/blob/main/targets/{t}/ww1ciphers_lasry.md">ww1ciphers_lasry.md</a>; '
             f'the counts are his. The share read given on this page is still that of our own reading.</p>\n'
             f'<ul>\n' + '\n'.join(items) + '\n</ul>\n\n')
    m = re.search(r'<h2 id="sources"', s)
    if not m:
        print('no Sources heading:', t); continue
    s = s[:m.start()] + block + s[m.start():]
    s = s.replace('<a href="#sources">Sources</a>', f'<a href="#{SEC}">WWI Cipher Repository</a><a href="#sources">Sources</a>', 1)
    f.write_text(s, encoding='utf8', newline='\n')
    print('page', t, n)

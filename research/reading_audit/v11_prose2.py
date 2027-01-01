"""Second pass after v11_prose.py: sentences that draw a conclusion from the old 95% bar, on pages now classed read.

    python research/reading_audit/v11_prose2.py [--write]      prints every changed sentence, before and after
"""
import collections, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v11_prose as V, _methods as M
ROOT = V.ROOT
P = r'95(?:\.0)?(?:\s|&nbsp;)?(?:%|per cent)'
RULE = 'the 95% rule used until 1 January 2027 (the bar is now 75%)'
PAST = {'is': 'was', 'are': 'were', 'stays': 'stayed', 'stay': 'stayed', 'remains': 'remained', 'remain': 'remained',
        'counts': 'counted', 'count': 'counted', 'keeps': 'kept', 'falls': 'fell', 'calls': 'called'}
# a conclusion drawn from the old bar is dated, not turned round: "so the extent is partial" -> "so the extent was partial by the 95% rule ..."
CONC = re.compile(r'(\bso\b(?! that)(?:(?!\bkey\b)[^.;:<]){0,70}?)\b(is|are|stays?|remains?|counts?)\b((?: (?:still|left|marked|classed|counted|both|only))*(?: as| at)?(?: deciphered| read)? )(partial|in part|PARTIAL)\b(?! key)')
BAR = re.compile(rf'(\b(?:under|below|over|above|reach(?:es)?|meets?|pass(?:es)?) (?:the |our )(?:project(?:&rsquo;|’)s )?(?:bar of )?{P}(?: (?:bar|threshold|line))?)(?! (?:of (?:sure|words|the)|needed|the|that|a ))')
# labels: kickers, glance boxes, "Extent"
LAB = [(re.compile(a), b) for a, b in [
    (r'(?:,| &middot;| ·) (?:(?:one )?texts? |telegrams |deciphered )?(?:partial|in part)(?=\s*(?:</p>|</span>|</div>|</h\d>|</b>|</strong>|</dd>|$))', ''),
    (r'(?:,| &middot;| ·) (?:partial|in part)(?=(?:,| &middot;| ·| \() ?\(?[\d(])', ''),
    (r'\b(?:[Dd]eciphered|[Rr]ead) in part(?=:| &middot; [\d,]+ of)', lambda m: m.group(0).split()[0]),
    (r'(?<=Extent: )[Pp]artial\b(?=[.:])', 'read'),
    (r'(?<=Extent</dt><dd>)[Pp]artial &middot; ', ''),
]]


def main(write):
    moved = json.loads((HERE / 'v11_classes.json').read_text(encoding='utf-8'))
    cls = {p.parent.name: (json.loads(p.read_text(encoding='utf-8')).get('outcome') or {}).get('class') for p in (ROOT / 'targets').glob('*/profile.json')}
    of = collections.defaultdict(set)
    for sec in json.loads((ROOT / 'results.json').read_text(encoding='utf-8'))['sections']:
        for r in sec['rows']:
            for s in re.findall(r'cyphersolver\.com/([\w-]+)\.html', r.get('where', '')): of[s] |= V.folders(r)
    for s, p in M.profile_paths().items(): of[s].add(pathlib.Path(p).parent.name)
    keep = r'(?s)(<head>.*?</head>|<!-- site:nav.*?<!-- /site:nav -->|<p class="outcome">.*?<!-- /outcome -->|<!-- texts -->.*?<!-- /texts -->|<h2[^>]*>(?:<[^>]+>[^<]*</[^>]+>\s*)*Full texts.*?(?=<h2|<!-- site:footer)|<pre.*?</pre>|<!-- site:footer.*$)'
    n = 0
    for s, fs in sorted(of.items()):
        p = ROOT / 'docs' / f'{s}.html'
        if not p.exists() or not any(moved.get(f) == 'read' for f in fs) or not all(cls.get(f) in ('read', 'already solved') for f in fs): continue
        h = p.read_bytes().decode('utf-8')
        bits = re.split(keep, h)
        for i in range(0, len(bits), 2):
            sents = re.split(r'(?<=[.!?])(?=\s|<)|(?<=</p>)|(?<=</div>)|(?<=</h1>)|(?<=</li>)|(?<=</td>)', bits[i])
            for j, x in enumerate(sents):
                y = x
                for a, b in LAB: y = a.sub(b, y)
                if not re.search(r'(?:Until|until|then|first|earlier) (?:\d|1|the)', x) and 'contributor kept' not in x:
                    if not re.search(r'2026[^.]{0,60}$', x[:0]) and '1 January 2027' not in y:
                        y, k = CONC.subn(lambda m: m[1] + PAST[m[2]] + m[3] + m[4] + ' by ' + RULE, y, count=1)
                        if not k: y = BAR.sub(lambda m: m[1] + ' used until 1 January 2027' if re.search('bar|threshold|line', m[1]) else m[1] + ', the bar used until 1 January 2027', y, count=1)
                if y != x:
                    n += 1; sents[j] = y
                    c = lambda t: re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', t)).strip()[-300:]
                    print(f'{s}\n  - {c(x)}\n  + {c(y)}')
            bits[i] = ''.join(sents)
        if write and ''.join(bits) != h: p.write_bytes(''.join(bits).encode('utf-8'))
    print('changed', n)


if __name__ == '__main__': main('--write' in sys.argv)

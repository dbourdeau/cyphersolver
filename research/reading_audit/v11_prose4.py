"""Fourth pass: every mention of the old 95% bar that is still in the present tense, on every write-up page, in results.json and in docs/_manifest.py.

    python research/reading_audit/v11_prose4.py [--write]      prints every changed sentence, before and after

A text whose own share is under 75% is under the present bar too: there the figure becomes 75%. Everywhere else the old bar is dated,
so the sentence stays true whatever the class is now. A letter at 75% or more called "read in part" gets the bar it was judged by.
"""
import collections, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v11_prose as V, _methods as M
ROOT = V.ROOT
S = r'(?:\s|&nbsp;)'
P = rf'95(?:\.0)?(?:{S})?(?:%|per{S}cent)'
DATE = '1 January 2027'
NEED = r'(?:needs?|requires?|asks?(?: for| of)?|must (?:give|read|carry)|is needed|needed)'
ws = lambda a: re.compile(re.sub(r'(?<!\[) ', r'(?:\\s+|&nbsp;)', a))   # the pages wrap lines inside a phrase
OLD = [ws(a) for a in [
    rf'(?P<h>(?:the |its |our )?{P})(?P<m> (?:of (?:(?:the|its) )?(?:cipher )?(?:words|cipher|tokens|text|signs)(?: of the cipher)?(?: read(?:ing)? as sense| giving sense| read)?(?: that)? )?(?:(?:that |which )?(?:a |the |this )?(?:complete|full)(?: reading| result| decipherment| extent)?|(?:that )?(?:the |this )?(?:project|site|repository|rule)(?: calls complete)?) )(?P<v>needs|requires|asks for|asks of each letter|asks|calls complete)(?!\w)',
    rf'(?P<h>(?:the |its |our |project&rsquo;s |project’s )?(?:(?:{P}|0\.95)(?: (?:read(?:ing)? |word-share )?)(?:bar|rule|line|threshold|mark)|(?:read(?:ing)? )?(?:bar|mark|limit|threshold|line) (?:of|is|asks|asks for|needs) (?:at least )?(?:{P}|0\.95)))(?P<m>(?: of (?:the )?(?:cipher )?words(?: read as sense| that give sense)?)?)(?P<v>)(?!,? (?:used|then|until))',
]]
TAGS = re.compile(r'<[^>]+>')
PAST = {'is': 'was', 'are': 'were', 'stays': 'stayed', 'stay': 'stayed', 'remains': 'remained', 'remain': 'remained', 'counts': 'counted', 'count': 'counted'}
CONC = ws(r'(\b(?:so|therefore)\b(?! that)(?:(?!\bkey\b)[^.;:<]){0,80}?)\b(is|are|stays?|remains?|counts?)\b(?=(?: (?:still|left|marked|classed|counted|both|only|all|even|recorded))*(?: as| at)?(?: a)?(?: <[^>]+>)?(?: deciphered| read)? (?:<[^>]+>)?(?:partial|in part|PARTIAL)\b(?! key))')


def plain(t): return re.sub(r'\s+', ' ', TAGS.sub(' ', t)).replace('&nbsp;', ' ').strip()


def shares(t):
    t = plain(t).replace(',', '')
    t = re.sub(r'(?:(?:95|80)(?:\.0)? ?(?:%|per cent)|0\.95)(?= (?:bar|rule|line|of|a|that|the|needed|needs))|(?:bar|mark|limit) of (?:95|80) ?%', '', t)
    v = [int(a) / int(b) for a, b in re.findall(r'\b(\d+) of (?:the |its |about |his |their )?(\d+)\b', t) if int(b) and int(a) <= int(b)]
    v += [float(x) / 100 for x in re.findall(r'(?<![\d.])(\d\d?(?:\.\d+)?) ?(?:%|per cent)', t)]
    v += [float(x) for x in re.findall(r'\b(0\.\d+)\b', t)]
    return v


def low(t, fallback):
    v = shares(t)
    return max(v) < .75 if v else (fallback is not None and fallback < .75)


class Fix:
    """One page or record: the first mention carries the date in full, the later ones are short."""
    def __init__(self, share, cls): self.share, self.cls, self.dated = share, cls, False

    def until(self, used):
        if self.dated: return ''
        self.dated = True
        return f' {used} until {DATE}'

    def sentence(self, x):
        if DATE in x or '1 Jan 2027' in x: self.dated = True; return x
        y = x
        for rx in OLD:
            m = rx.search(y)
            while m:
                if low(x, self.share):
                    new = re.sub(P, '75%', m['h']).replace('0.95', '0.75') + (m['m'] or '') + (m['v'] or '')
                elif m['v']:
                    verb = {'needs': 'needed', 'requires': 'required', 'asks for': 'asked for', 'asks': 'asked', 'asks of each letter': 'asked of each letter', 'calls complete': 'called complete'}[m['v']]
                    new = m['h'] + m['m'] + verb + (f' until {DATE}' if not self.dated else ' then'); self.dated = True
                else:
                    new = m['h'] + m['m']
                    if re.search(r'\b(?:is|asks|needs)\b', new): new = re.sub(r'\b(is|asks|needs)\b', lambda k: {'is': 'was then', 'asks': 'then asked', 'needs': 'then needed'}[k[0]], new)
                    elif self.dated: new = re.sub(r'(?i)\b(the|its|our|project(?:’|&rsquo;)s)\s(?=\D{0,12}(?:95|0\.95)|read|bar)', lambda k: k[0] + 'old ', new, count=1)
                    elif re.search(r'(?:%|cent|words|sense|0\.95)$', new): new += f' ({self.until("")[2:]})'
                    else: new += self.until('used')
                y = y[:m.start()] + new + y[m.end():]
                m = rx.search(y, m.start() + len(new))
        if y != x and not low(x, self.share): y = CONC.sub(lambda m: m[1] + PAST[m[2]], y)
        # the old tier of 80% for open avenues
        y = re.sub(rf'(?:the )?80{S}?% (?:(?:that )?(?:the )?(?:“|&ldquo;)?open[ -]avenues(?:”|&rdquo;)?(?: tier| class| route)? needs|(?:needed|asked) for the (?:“|&ldquo;)?open[ -]avenues(?:”|&rdquo;)?(?: tier| route| class)?|of the (?:“|&ldquo;)open avenues(?:”|&rdquo;) class|that would put them in the (?:“|&ldquo;)open avenues(?:”|&rdquo;) tier)', lambda m: m[0] + ' (40% since 1 January 2027)', y)
        return y


def main(write):
    prof = {p.parent.name: json.loads(p.read_text(encoding='utf-8')) for p in (ROOT / 'targets').glob('*/profile.json')}
    of = collections.defaultdict(set)
    for sec in json.loads((ROOT / 'results.json').read_text(encoding='utf-8'))['sections']:
        for r in sec['rows']:
            for s in re.findall(r'cyphersolver\.com/([\w-]+)\.html', r.get('where', '')): of[s] |= V.folders(r)
    for s, p in M.profile_paths().items(): of[s].add(pathlib.Path(p).parent.name)
    keep = r'(?s)(<head>.*?</head>|<!-- site:nav.*?<!-- /site:nav -->|<p class="outcome">.*?<!-- /outcome -->|<!-- texts -->.*?<!-- /texts -->|<pre.*?</pre>|<blockquote.*?</blockquote>|<script.*?</script>|<!-- site:footer.*$)'
    n = 0
    for s, fs in sorted(of.items()):
        p = ROOT / 'docs' / f'{s}.html'
        fs = [f for f in fs if f in prof]
        if not p.exists() or not fs: continue
        o = [prof[f].get('outcome') or {} for f in fs]
        sh = [x['fraction_read'] for x in o if isinstance(x.get('fraction_read'), (int, float))]
        fx = Fix(max(sh) if sh else None, {x.get('class') for x in o})
        h = p.read_bytes().decode('utf-8'); bits = re.split(keep, h)
        for i in range(0, len(bits), 2):
            sents = re.split(r'(?<=[.!?])(?=\s|<)|(?<=</p>)|(?<=</div>)|(?<=</h1>)|(?<=</h2>)|(?<=</li>)|(?<=</td>)|(?<=</span>)(?=<)|(?<=</b>)(?=\s*<)', bits[i])
            for j, x in enumerate(sents):
                if 'Builds coherent sentences, but' in x or 'word share is at the 95% bar' in x: continue     # the build writes these
                y = fx.sentence(x)
                if y != x: n += 1; sents[j] = y; print(f'{s} {fx.share} {"/".join(map(str, fx.cls))}\n  - {plain(x)[-330:]}\n  + {plain(y)[-360:]}')
            bits[i] = ''.join(sents)
        if write and ''.join(bits) != h: p.write_bytes(''.join(bits).encode('utf-8'))
    print('changed', n)


if __name__ == '__main__': main('--write' in sys.argv)

"""Third pass after v11_prose2.py: what was left, by a short list read by hand. Table cells change only if their row measures 75% or more.

    python research/reading_audit/v11_prose3.py [--write]
"""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
W = '--write' in sys.argv
UNTIL = ' until the bar went from 95% to 75% of the words on 1 January 2027'
left = [l.split('\t')[0] for l in (HERE / 'v11_left.txt').read_text(encoding='utf-8').splitlines() if '\t' in l]
pages = sorted({l[5:] for l in left if l.startswith('page:')})
out = []
SUBJ = r'(?:[Tt]he |[Ii]ts |[Tt]he whole )?(?:extent|reading|whole target|target|entry|decipherment|decryption|result|class|extent of the four together|letter)'
GEN = [(re.compile(a), b) for a, b in [
    (rf'(\b{SUBJ}(?: therefore)?) (?:is|stays|remains)( therefore| left at)? (partial|PARTIAL)\b(?! by the)', lambda m: f'{m[1]} was{m[2] or ""} partial{UNTIL}'),
    (r'(\b[Ee]xtent therefore) stays partial\b(?! by)', r'\1 stayed partial' + UNTIL),
    (r'(?<=[%)])(:|,) partial(?=[.:])(?! by our)', lambda m: m[1] + ' over the 75% bar'),
    (r'accepted in part&rdquo;, because', 'accepted in part&rdquo; (until the bar went to 75% on 1 January 2027), because'),
    (r'(<(?:b|strong|dt|h3|span)[^>]*>How far</[^>]+>\s*(?:<[^>]+>\s*)*)Partial: ', r'\1Read: '),
]]
HAND = {
 'buda1490': [('so this is a partial reading', 'so this was classed a partial reading')],
 'brock1814b': [('read in part with a codebook', 'deciphered with a codebook')],
 'brandolini1453': [], 'blaufeldt1646': [('it reads in part:', 'it reads:')], 'frankenthal1646': [('it reads in part and reports', 'it reports')],
 'barragan1920': [('the first two are partial', 'the first two are over the 75% bar')],
 'beuningen1676': [('a first partial reading', 'a first reading')],
 'codeb1901': [], 'dedem1788': [('Read in part &middot; R2120', 'Read &middot; R2120')],
 'diaz1886': [('40 complete, six in part', '40 at 95% of the words or more, six between 75% and 95%'), ('Six documents are partial', 'Six documents are under 95%'), ('Six are partial', 'Six are between 75% and 95%'), ('means at least 95% of the words', 'here means at least 95% of the words (the bar is 75% since 1 January 2027)')],
 'ewsum1535': [('so the text is read in part', 'so the text was read in part' + UNTIL)],
 'funchal1905': [], 'genova1458': [('from the ciphertext alone: partial &middot; 750', 'from the ciphertext alone: 750')],
 'hacienda1928': [('are partial', 'are between 75% and 95%')],
 'haga1623-1628': [('Partial &middot; 2,712', '2,712')],
 'interior1911': [('is partial, with 14 of 17', 'is under 95%, with 14 of 17')],
 'hopken1740-code3': [('which it deciphers in part', 'which it deciphers')],
 'kolonien1872': [('the one of 20 November 1872 is partial', 'the one of 20 November 1872 is under 95%')],
 'lannoy1527': [('a partial decipherment by the project&rsquo;s 95% bar', 'under the 95% bar used until 1 January 2027 and over the present one of 75%'), ('is a partial decipherment by the 95% bar', 'was a partial decipherment by the 95% bar used until 1 January 2027')],
 'larranaga1869': [('telegrams partial, 296', 'telegrams 296')],
 'lencastre1553': [('The letter of 1555 is deciphered in part, the other three nearly in full', 'The letter of 1555 is at 80%, the other three nearly in full')],
 'letellier1644': [('the decipherment counts as partial until a person reads the signs on the image', 'a person should still read the signs on the image')],
 'lima1909': [('and is partial: 93.7%', 'and is the lowest: 93.7%')],
 'lindenow1675': [(' &middot; partial, open avenues', ' &middot; open avenues')],
 'mancini1654': [('the one of 7 November in part', 'the one of 7 November at a lower share, under 95%')],
 'mcclellan1861': [('Three telegrams stay partial', 'Three telegrams are under 95%')],
 'meryvic1589': [('keeps unread groups: partial, 111', 'keeps unread groups: 111')],
 'oxenstierna1633': [('deciphered; partial, 94% of words', 'deciphered, 94% of words')],
 'pelissier1592': [('Read in part, open avenues: 3,237', 'Open avenues: 3,237'),],
 'pena1685': [('counts as deciphered in part', 'counted as deciphered in part until the same date')],
 'portstemarie1729': [('now decodes in part, using', 'now decodes, using'), ('126 of 141 groups: partial', '126 of 141 groups')],
 'prague1611': [('Partial: 343 of 360', '343 of 360'), ('Letter 3 is partial, 87', 'Letter 3 is the weakest, 87')],
 'rakoczi1644': [('The page follows the stricter class, partial.', 'The page follows the stricter count.')],
 'ross1570': [],
 'sapieha1733': [('so the target is written up as read in part, with open avenues, and stays open', 'so the target is written up with open avenues, and stays open')],
 'schoenberg1665': [('so the page calls it partial', 'over the 75% bar')],
 'sehested1657': [('is classed as deciphered in part', 'was classed as deciphered in part until the bar went to 75% on 1 January 2027,')],
 'sp95box136': [('seven new pages in part', 'seven new pages')],
 'sperling1679': [('stays in part', 'is under 95%')],
 'suriname1743': [('so the page says &ldquo;in part&rdquo;', 'though over the 75% asked since 1 January 2027')],
 'upa1945': [('three texts whole and two in part', 'three texts whole, two with gaps'), ('three papers whole, two in part', 'three papers whole, two with gaps')],
 'visconti1529': [('both letters are read in part', 'both letters were read in part' + UNTIL)],
 'wellington1922b': [('and stays partial', 'and is under 95%')],
 'aragon1676': [('threshold of 0.85 missed: over the 75% bar', 'threshold of 0.85 missed: partial')],
}
KEEP = re.compile(r'(?s)(<head>.*?</head>|<!-- site:nav.*?<!-- /site:nav -->|<p class="outcome">.*?<!-- /outcome -->|<!-- texts -->.*?<!-- /texts -->|<pre.*?</pre>|<!-- site:footer.*$)')


def share(row):
    t = re.sub(r'<[^>]+>', ' ', row).replace(',', '')
    m = re.search(r'\b(\d+) of (\d+)\b', t)
    if m and int(m[2]): return int(m[1]) / int(m[2])
    m = re.search(r'(\d\d(?:\.\d)?)%', t)
    return float(m[1]) / 100 if m else None


def cells(h):
    def tab(m):
        t = m[0]; full = 'read'
        def row(r):
            x = r[0]; s = share(x)
            if s is None or s < .75: return x
            y = re.sub(r'(<td[^>]*>(?:<[^>]+>)*\s*)(?:in part|[Pp]artial)(?=(?: \(\d+%\))?\s*</)', lambda k: k[1] + full, x)
            if y != x: out.append('row ' + re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', y))[-110:])
            return y
        return re.sub(r'(?s)<tr.*?</tr>', row, t)
    return re.sub(r'(?s)<table.*?</table>', tab, h)


for s in pages:
    p = ROOT / 'docs' / f'{s}.html'; h = p.read_bytes().decode('utf-8'); bits = KEEP.split(h); used = set()
    for i in range(0, len(bits), 2):
        b = cells(bits[i])
        for a, r in GEN:
            def sub(m, r=r):
                near = b[max(0, m.start() - 60):m.start()]
                if re.search(r'threshold of|threshold|0\.\d+ against', near): return m[0]
                v = r(m) if callable(r) else m.expand(r); out.append(f'{s}: {near[-50:]}[{m[0]} => {v}]'); return v
            b = a.sub(sub, b)
        for a, r in HAND.get(s, []):
            if a in b: b = b.replace(a, r); used.add(a)
        bits[i] = b
    for a, r in HAND.get(s, []):
        if a not in used: out.append(f'!! {s}: not found: {a}')
    if W and ''.join(bits) != h: p.write_bytes(''.join(bits).encode('utf-8'))
for s in HAND:
    if s not in pages: out.append('!! not a leftover page: ' + s)

mp = ROOT / 'docs' / '_manifest.py'; src = mp.read_bytes().decode('utf-8'); parts = re.split(r"(?m)^(?=    dict\(slug=')", src); M = {l[9:] for l in left if l.startswith('manifest:')}
MH = [(r"(stt='[^']*?), (?:telegrams |four keys )?in part'", r"\1'"), (r"(stt='[^']*?), telegrams partial'", r"\1'"), ('four keys in part, three in progress', 'four keys applied, three in progress'),
      ('one sheet complete, two partial', 'one sheet complete, two with gaps'), ('two letters read, two in part', 'four letters read'), ('one letter complete, one partial', 'two letters read'),
      ('Three groups are deciphered in full and four in part', 'Three groups are deciphered in full and four with gaps'), ('deciphered them in part: 1,192', 'deciphered them: 1,192'), (r', so read in part, with the key', ', with the key'),
      (r'read all four letters in part: 176', 'read all four letters: 176'), ('First partial reading', 'First reading'), (r'reads the 1813 passages in part: 248', 'reads the 1813 passages: 248'),
      (r', so the four are read in part as one target', ''), (r'The decryption is partial: 87\.2%', 'The decryption has gaps: 87.2%'), (r'first known reading, in part, of telegram 3', 'first known reading of telegram 3'), (r'one, of 27 November, in part \(93\.7% of its words\)', 'one, of 27 November, is at 93.7% of its words')]
for i, e in enumerate(parts):
    m = re.match(r"    dict\(slug='([^']+)'", e)
    if not m or m[1] not in M: continue
    y = e
    for a, r in MH: y = re.sub(a, r, y)
    if y != e: out.append('manifest ' + m[1]); parts[i] = y
if W: mp.write_bytes(''.join(parts).encode('utf-8'))
print('\n'.join(out))

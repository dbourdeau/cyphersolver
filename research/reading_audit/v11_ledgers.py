"""Sixth pass: the findings log, docs/_manifest.py and results.json. An entry of targets that are now all read loses its "in part"; counts of
"in full / in part" made with the 95% bar go. Entries that report an older edition of a reading keep their words (KEEP).
    python research/reading_audit/v11_ledgers.py [--write]
"""
import collections, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v11_prose as V, _methods as M
ROOT, W = V.ROOT, '--write' in sys.argv
KEEP = {'forbes1760', 'esp318no95', 'morosini1589', 'dedem1788', 'louis1635', 'comenius1655', 'conde1651', 'mondoucet', 'michell1751', 'r2242', 'abbadie96'}
N = r'(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)'
COUNTS = re.compile(rf'(?i)\b{N}(?: (?:groups?|folders?|notices?|texts?))? deciphered in full, {N} in part\b')
DROP = [(re.compile(a), b) for a, b in [
    (r'(?<!had )(?<!First )\b(deciphered|read|Deciphered|Read)(,)? in part\b', r'\1'),
    (r'(&mdash;|—) partial[.:] ', r'\1 '), (r'(&mdash;|—) in part, ', r'\1 '),
    (r'(known key applied|external key matched|(?:an|existing) (?:external key|decipherment)|external key|external plaintext|ciphertext alone|existing decipherment|known key), (?:in part|partial)(?=[,:;. ])', r'\1'),
    (r'(Nogales|words)?; partial, (?=\d)', r'\1; '), (r', partial(?= ?[,:;.(])', ''), (r'; partial(?=\.)', ''), (r'(?<!reading), in part(?=[,:;.])', '')]]
HAND = {
 'bongars1594': [('two letters in full and two in part', 'four letters')],
 'cgm399': [('all four in part', 'three read, one in part')],
 'sinaigr123': [('11 of 16 entries complete, 4 partial, 1 not deciphered to sense', '15 of 16 entries read, 1 not deciphered to sense')],
 'rome1455': [('one letter complete, five in part', 'five letters read, one read in part')],
 'elliberal1908': [('one notice complete, the other four groups deciphered in part', 'one notice complete, the other four groups with gaps')],
 'lanterne1895': [('nine deciphered in full, the ISABELJO notices in part (113 of 122 words)', 'all deciphered, the ISABELJO notices at 113 of 122 words')],
 'upa1945': [('three papers whole and two in part', 'three papers whole and two with gaps')],
 'bl244journal1902': [('three give complete texts, two are deciphered in part', 'three give complete texts, two have gaps')],
 'koelnische1887': [('deciphered in part', 'deciphered with gaps')],
 'cocarde1892': [('14 groups deciphered in full, 6 in part, one decoded only', '20 groups deciphered, one decoded only')],
 'dioikitikon1925': [], 'aerssen1601': [('2 June sibling below the bar', '2 June sibling below 95%')],
 'todenwarth1643': [('under the 95% bar', 'under the 75% bar')], 'cobham1588': [('far under the 95% bar', 'far under the 75% bar')],
}
MAN = {
 'roselwien1877': [('one group in full, one in part', 'both groups read')], 'pena1685': [('two letters in full, one in part', 'three letters read')],
 'nieuws1893': [('four folders in full, one in part', 'five folders read')], 'sfchronicle1892': [('one text in full, six in part', 'seven texts read')],
 'haloaftenposten1913': [('one text in full, two in part', 'three texts read')], 'carmenteplitz1883': [('3 groups in full, four in part', 'seven groups read'), ('Three groups are deciphered in full and four with gaps, 465', 'All seven groups are deciphered, 465')],
 'deagoteborg1876a': [('three groups in full, two in part', 'five groups read')], 'lanterne1895': [('nine in full, one in part', 'ten groups read')],
 'inydanarodni1907': [('Three groups are deciphered in full and two in part, 195', 'The five groups are deciphered, 195')],
 'elbiar31journal1900': [('14 groups are deciphered in full and 21 in part, 2,053', 'The 35 groups are deciphered, 2,053')],
 'cocarde1892': [('14 groups are deciphered in full, 6 in part and one', '20 groups are deciphered and one')],
 'alfonso1576': [('three words over the bar', 'three words over the 95% bar used until 1 January 2027')],
 'kurtz1623': [('over the read bar', 'over 95%')], 'haga1623-1628': [('meet the read bar', 'reach 95%')],
 'nanking1930': [('just under the read bar', 'just under 95%')], 'sperling1678': [('stays under the bar on', 'stays under 95% on')],
 'wardein1537': [], 'latakia1947': [('(95.4%, at the read bar), so the letter counts as deciphered in full', '(95.4%), so the letter counts as read')],
 'dedem1788': [],
}
for s in ('antequera1654', 'grana1650', 'riva1722', 'muzio1550'): MAN[s] = [('the 95% bar', 'the 95% bar used until 1 January 2027')]
MAN['augustoni1612'] = [('the 95% bar', 'the 75% bar')]
MAN['vilaflor1663'] = [('under the bar', 'under the 95% bar used until 1 January 2027')]
MAN['sperling1677'] = [('stays under the bar', 'stays under 95%')]


NOTICES = {'koelnische1856', 'koelnische1846', 'dwwien1913', 'koelnische1859', 'miramont1890a', 'prager1910', 'standard1878', 'inydanarodni1907', 'cocarde1892', 'elbiar31journal1900'}
MAN['griffoli1555'] = [('one letter in full, one in part', 'two letters read')]
MAN['labbe1576'] = [('one letter in full, three in part', 'three letters read, one in part')]
MAN['sosa1554'] = [('three letters in full, one in part', 'four letters read, one decoded only')]
MAN['cgm399'] = [('all four in part', 'three read, one in part')]


def plain(t): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', t))


def sub(s, t, pairs, tag):
    for a, b in pairs:
        r = re.compile(r'\s+'.join(re.escape(x) for x in a.split()))
        t, n = r.subn(lambda m: b, t)
        if not n: print(f'!! {tag} {s}: {a}')
    return t


def show(tag, s, a, b):
    a, b = plain(a), plain(b)
    i = next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), 0)
    print(f'{tag} {s}: …{a[max(0, i-50):i+90]}…\n      => …{b[max(0, i-50):i+70]}…')


def main():
    cls = {p.parent.name: (json.loads(p.read_text(encoding='utf-8')).get('outcome') or {}).get('class') for p in (ROOT / 'targets').glob('*/profile.json')}
    of = collections.defaultdict(set); R = (ROOT / 'results.json').read_text(encoding='utf-8')
    for sec in json.loads(R)['sections']:
        for r in sec['rows']:
            for s in re.findall(r'cyphersolver\.com/([\w-]+)\.html', r.get('where', '')): of[s] |= V.folders(r)
    for s, p in M.profile_paths().items(): of[s].add(pathlib.Path(p).parent.name)
    ok = lambda s: s not in KEEP and {cls.get(f) for f in of[s]} == {'read'}
    done = set()
    fp = ROOT / 'docs/findings.html'; h = fp.read_bytes().decode('utf-8')

    def entry(m):
        t = m[0]; s = next((x for x in re.findall(r'href="([\w-]+)\.html', t) if x in of), None)
        if not s: return t
        u = t
        if s in HAND and any(re.search(r'\s+'.join(map(re.escape, a.split())), u) for a, _ in HAND[s]): u = sub(s, u, HAND[s], 'F'); done.add(s)
        u = COUNTS.sub('deciphered', u)
        if s not in HAND and ok(s):
            for a, b in DROP: u = a.sub(b, u)
        if u != t: show('F', s, t, u)
        return u
    h2 = re.sub(r'(?s)<li\b.*?</li>', entry, h)
    print('not used:', sorted(k for k in HAND if HAND[k] and k not in done))
    mp = ROOT / 'docs/_manifest.py'; src = mp.read_bytes().decode('utf-8'); out = []
    for e in re.split(r"(?m)^(?=    dict\(slug=')", src):
        m = re.match(r"    dict\(slug='([^']+)'", e); s = m and m[1]
        u = e
        if s in NOTICES: u = re.sub(rf"(stt='[^']*?); {N}[^';]*? in full, [^']*?in part[^']*'", r"\1'", u)
        if s in MAN: u = sub(s, u, MAN[s], 'M')
        if s and ok(s):
            q = re.search(r"quote='.*?(?<!\\)'", u); q = q[0] if q else None
            v = u.replace(q, '\0') if q else u
            v = re.sub(r"(stt?='[^']*?)(?:, | ?&middot; |; )(?:read |deciphered )?(?:in part|partial)(?=')", r'\1', v)
            v = re.sub(r"\b[Rr]ead in part: ?(\d)", r'Deciphered: \1', v)
            u = v.replace('\0', q) if q else v
        if u != e: show('M', s, e, u)
        out.append(u)
    src2 = ''.join(out)
    R2 = R
    for s, a, b in [('salvadormadero1911', 'in part (26 of 30 cipher words exact, 87%', 'complete (26 of 30 cipher words exact, 87%'),
                    ('galeazzo1466', '95.0%, exactly at the bar)', '95.0%, exactly at the bar used until 1 January 2027)'),
                    ('dioikitikon1925', 'fifteen telegrams at the 95% bar or read', 'fifteen telegrams at 95% or read')]:
        if R2.count(a) != 1: print('!! R', s, R2.count(a))
        R2 = R2.replace(a, b)
    note = 'taken from the commit history.</p>'
    assert h2.count(note) == 1
    if 'bar of 75%' not in h2: h2 = h2.replace(note, 'taken from the commit history. On 1 January 2027 the labels &ldquo;in part&rdquo; and &ldquo;partial&rdquo; of older lines were brought to the present bar: 75% of the words for read, 40% for read in part (it was 95% before).</p>')
    if W:
        fp.write_bytes(h2.encode('utf-8')); mp.write_bytes(src2.encode('utf-8')); (ROOT / 'results.json').write_bytes(R2.encode('utf-8'))


if __name__ == '__main__': main()

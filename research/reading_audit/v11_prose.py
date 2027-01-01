"""Brings the wording about extent into line after v11_apply.py: results.json, docs/_manifest.py and the write-up pages.

    python research/reading_audit/v11_prose.py [--write]

Only for records and pages whose every folder is now classed read (or already solved) and at least one moved there. It changes
set phrases ("deciphered in part: 88 of 116", "under the 95% bar", ", partial") and never a figure; whatever else still
says partial is printed to v11_left.txt to be read by hand.
"""
import collections, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'docs'))
import _methods as M

P95 = r'95(?:\.0)?(?:\s|&nbsp;|\u00a0)?(?:%|per cent)'
METHOD_WORDS = (r'(?:ciphertext(?:[ -]only)?(?: alone| break)?|plaintext|key applied|known key|key matched|external key|keys? recovered|'
                r'existing decipherment|external sources|break|the text|solved)')
RULES = [(re.compile(a, re.I), b) for a, b in [
    (rf'\*\*Read bar, 24 Oct 2026\*\* \(a document counts as read only when {P95} of its words read as sense\): (?:read in part|read)\b',
     '**Read bar of 1 Jan 2027** (75% of the words read as sense): read'),
    (rf'\s*\((?:just |still )?under (?:the )?{P95}(?: bar)?\)', ''),
    # the old bar, as a remark after a figure
    (rf'[,;]\s*(?:which is |still |just |a little )?(?:under|below|short of) (?:the )?{P95}(?:\s+(?:read(?:ing)? )?bar)?'
     r'(?:\s+(?:that )?(?:a )?(?:complete|full) reading needs)?(?:\s+(?:of|for) (?:a )?(?:complete|full) readings?)?'
     r'(?:,? (?:and )?so (?:the |its |this )?(?:reading|letter|text|telegram|notice|target|it)?\s*(?:is|stays|counts as|remains)?\s*(?:read in part|partial|in part|deciphered in part))?(?=[\s.,;:)<&]|$)', ''),
    (r'\b(deciphered|decoded|read|solved) in part\b(?! and| or| only|ly)', r'\1'),
    (rf'({METHOD_WORDS}(?:</a>|\*\*)?)(?:,| &middot;| ·)\s*partial(?:ly)?\b(?! key| table| dec)', r'\1'),
]]
LEFT = re.compile(rf'partial(?:ly)?\b(?! key| dec| table| copy| alphabet| eclipse)|\bin part\b|read bar(?! of 1 Jan)|{P95}|the (?:reading )?bar\b', re.I)
DATED = re.compile(r'\b\d{1,2}(?:&nbsp;|\s)(?:Sept?|Oct|Nov|Dec)[a-z]*(?:&nbsp;|\s)2026|\bso\b[^.]{0,90}(?:in part|partial)|\b(?:class|extent|marked|stays|counts as|counted as|remains)\b[^.]{0,60}(?:in part|partial)', re.I)
SPLIT = re.compile(r'in full[^.<]{0,90}in part|in part[^.<]{0,60}in full|(?:one|two|three|four|five|six|\d+)(?: \w+)? in part', re.I)


def fix(text):
    """text with the set phrases changed, sentence by sentence; a sentence that sets full against part is left alone."""
    out = []
    for s in re.split(r'(?<=[.!?])(?=\s|<)', text):
        s = RULES[0][0].sub(RULES[0][1], s)
        if SPLIT.search(s): out.append(s); continue            # full against part: read by hand
        for a, b in RULES[1:]:
            if b == r'\1' and DATED.search(s): continue          # dated history, or a conclusion drawn from the old bar: by hand
            s = a.sub(b, s)
        out.append(s)
    return ''.join(out)


def folders(row): return set(re.findall(r'targets/([\w-]+)/', row.get('where', '')))


def main(write):
    moved = json.loads((HERE / 'v11_classes.json').read_text(encoding='utf-8'))
    cls = {}
    for p in (ROOT / 'targets').glob('*/profile.json'):
        cls[p.parent.name] = (json.loads(p.read_text(encoding='utf-8')).get('outcome') or {}).get('class')
    res = json.loads((ROOT / 'results.json').read_text(encoding='utf-8'))
    of_page = collections.defaultdict(set)
    for sec in res['sections']:
        for r in sec['rows']:
            for s in re.findall(r'cyphersolver\.com/([\w-]+)\.html', r.get('where', '')): of_page[s] |= folders(r)
    for s, p in M.profile_paths().items(): of_page[s].add(pathlib.Path(p).parent.name)
    up = lambda fs: bool(fs) and any(moved.get(f) == 'read' for f in fs) and all(cls.get(f) in ('read', 'already solved') for f in fs)
    n, left = collections.Counter(), []

    def note(where, text):
        t = re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', text))
        for m in LEFT.finditer(t): left.append(f'{where}\t{t[max(0, m.start() - 130):m.end() + 110]}')

    for sec in res['sections']:
        for r in sec['rows']:
            fs = folders(r)
            if up(fs):
                e = re.sub(r'^partial\b', 'complete', r.get('extent', ''), flags=re.I)
                e = re.sub(r'(?:read in part, |; )open avenues', lambda m: '; open avenues' if m.group(0).startswith(';') else 'open avenues', e)
                for k, v in (('extent', fix(e)), ('result', fix(r.get('result', '')))):
                    if r.get(k, '') != v: r[k] = v; n['results ' + k] += 1
                note('results:' + '/'.join(sorted(fs)), r.get('extent', '') + ' | ' + r.get('result', ''))
            elif fs and all(moved.get(f) == 'not read' for f in fs):
                e = re.sub(r'^partial\s*\(', 'none (text not read; ', r['extent'], flags=re.I)
                e = re.sub(r'^partial$', 'none (text not read)', e, flags=re.I)
                v = re.sub(rf'({METHOD_WORDS}),\s*(?:partial|in part)\b', r'\1', r['result'], flags=re.I)
                if (e, v) != (r['extent'], r['result']): r['extent'], r['result'] = e, v; n['results down'] += 1
                note('DOWN results:' + '/'.join(sorted(fs)), v)
    if write: (ROOT / 'results.json').write_text(json.dumps(res, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')

    mp = ROOT / 'docs' / '_manifest.py'
    src = mp.read_bytes().decode('utf-8')
    parts = re.split(r"(?m)^(?=    dict\(slug=')", src)
    for i, e in enumerate(parts):
        m = re.match(r"    dict\(slug='([^']+)'", e)
        if not m or not up(of_page.get(m.group(1), set())): continue
        new = fix(re.sub(r"\bst='partial'", "st='solved'", e, count=1))
        new = re.sub(r"(stt='[^']*?)(?:,| &middot;)\s*partial'", r"\1'", new, count=1)
        if new != e: parts[i] = new; n['manifest'] += 1
        note('manifest:' + m.group(1), re.sub(r"quote='.*?'", '', new))
    if write: mp.write_bytes(''.join(parts).encode('utf-8'))

    for s, fs in sorted(of_page.items()):
        p = ROOT / 'docs' / f'{s}.html'
        if not up(fs) or not p.exists(): continue
        h = p.read_bytes().decode('utf-8')
        # leave alone what the build writes: nav, outcome line, full texts, footer, and everything in <pre>
        keep = r'(?s)(<head>.*?</head>|<!-- site:nav.*?<!-- /site:nav -->|<p class="outcome">.*?<!-- /outcome -->|<!-- texts -->.*?<!-- /texts -->|<h2[^>]*>(?:<[^>]+>[^<]*</[^>]+>\s*)*Full texts.*?(?=<h2|<!-- site:footer)|<pre.*?</pre>|<!-- site:footer.*$)'
        bits = re.split(keep, h)
        for i in range(0, len(bits), 2):
            new = fix(bits[i])
            if new != bits[i]: bits[i] = new; n['page parts'] += 1
            note('page:' + s, bits[i])
        head = [i for i in range(1, len(bits), 2) if bits[i].startswith('<head>')]
        for i in head:
            bits[i] = re.sub(r'(<meta[^>]*description[^>]*content=")([^"]*)', lambda m: m.group(1) + fix(m.group(2)), bits[i])
        if write and ''.join(bits) != h: p.write_bytes(''.join(bits).encode('utf-8')); n['pages'] += 1
    (HERE / 'v11_left.txt').write_text('\n'.join(left) + '\n', encoding='utf-8')
    print(dict(n), 'left', len(left), 'on', len({l.split('\t')[0] for l in left}))


if __name__ == '__main__':
    main('--write' in sys.argv)

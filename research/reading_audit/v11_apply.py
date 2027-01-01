"""Applies v11_bar_75_40.py to the profiles, the NOTES status lines and results.json (Daniel Bourdeau's decision, 1 Jan 2027).

    python research/reading_audit/v11_apply.py            counts only
    python research/reading_audit/v11_apply.py --write

Per profile: the state of each text that moves, the documents those texts cover, the class, the extent of outcome.parts,
and one solution step. NOTES.md gets one dated line under its status. Nothing is measured again.
"""
import collections, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v11_bar_75_40 as V
import v10_relabel as R
TX, ROOT, DATE = V.TX, V.ROOT, '2027-01-01'
DEC = json.JSONDecoder()
CLASS_LINE = 'Class since 1 Jan 2027'


def span(raw, key, start=0):
    """(start, end) of the value of the first `"key":` at or after start."""
    m = re.compile(rf'"{key}":\s*').search(raw, start)
    return m.end(), DEC.raw_decode(raw, m.end())[1]


def set_field(raw, lo, hi, key, old, new):
    """Change `"key": old` to new once inside raw[lo:hi], at the top level of the object there."""
    for m in re.finditer(rf'("{key}":\s*){re.escape(json.dumps(old))}', raw[lo:hi]):
        out = raw[:lo + m.start()] + m.group(1) + json.dumps(new) + raw[lo + m.end():]
        before, after = json.loads(raw[lo:hi]), DEC.raw_decode(out, lo)[0]
        if before.get(key) == old and after.get(key) == new: return out
    raise ValueError(f'{key}: {old} not found')


def relabel(folder, raw):
    """(new raw, old class, new class, moves) or None when nothing moves."""
    prof = json.loads(raw)
    o = prof.get('outcome') or {}
    if o.get('texts_withheld') or not o.get('texts'): return None
    states, by_doc, moves = [], collections.defaultdict(list), []
    for i, t in enumerate(o['texts']):
        m, st = V.move(folder, t, V.key_hold(folder.name, o))
        states.append(st)
        for d in TX.listify(t.get('doc')): by_doc[str(d)].append(st)
        if m in ('up', 'down'): moves.append((i, st))
    if not moves: return None
    docs = prof.get('documents') or []
    old, (new, _) = o.get('class'), V.new_class(o, docs, states, by_doc, folder.name)
    touched = {str(d) for i, _ in moves for d in TX.listify(o['texts'][i].get('doc'))}
    for i, st in moves:
        lo, _ = span(raw, 'outcome')
        pos, _ = span(raw, 'texts', lo)
        pos += 1
        for _ in range(i + 1):
            pos = raw.index('{', pos); a = pos; pos = DEC.raw_decode(raw, pos)[1]
        raw = set_field(raw, a, pos, 'state', 'read in part', st)
    for d in docs:                                     # documents[].read follows the texts
        # a target that becomes read has every text read: stale flags of its other documents are brought into line too
        if (str(d.get('id')) not in touched and not (new == 'read' != old)) or d.get('read') not in ('read in part', 'not read', 'read'): continue
        s = set(by_doc[str(d['id'])]) - {'not prose'}
        if not s and not (new == 'read' != old): continue
        want = 'not applicable' if not s else 'read' if s == {'read'} else 'read in part' if s & {'read', 'read in part'} else 'not read'
        if want == d['read']: continue
        pos = raw.index('[', re.search(r'"documents":\s*', raw).start()) + 1
        while True:
            pos = raw.index('{', pos)
            obj, end = DEC.raw_decode(raw, pos)
            if obj.get('id') == d['id']: break
            pos = end
        raw = set_field(raw, pos, end, 'read', d['read'], want)
    if new != old:
        lo, hi = span(raw, 'outcome')
        raw = set_field(raw, lo, hi, 'class', old, new)
        for k, part in enumerate(o.get('parts') or []):
            want = {'read': 'complete', 'not read': 'none'}[new]
            if part.get('extent') != 'partial': continue
            lo, hi = span(raw, 'outcome')
            plo, _ = span(raw, 'parts', lo)
            pos = plo + 1
            for _ in range(k + 1):
                pos = raw.index('{', pos); a = pos; pos = DEC.raw_decode(raw, pos)[1]
            raw = set_field(raw, a, pos, 'extent', 'partial', want)
    n = collections.Counter(st for _, st in moves)
    what = ('Thresholds of 1 Jan 2027 applied to the recorded counts (75% read, 40% read in part, after George Lasry; the bar was '
            '95%): ' + ', '.join(f'{v} text{"s" if v > 1 else ""} now {k}' for k, v in n.items())
            + (f'; class {old} -> {new}' if new != old else f'; class stays {new}') + '. No word was read or counted again.')
    raw = R.add_step(raw, {'date': DATE, 'kind': 'verification', 'what': what,
                           'result': 'worked' if new == 'read' else 'partial'})
    json.loads(raw)
    return raw, old, new, moves


def notes_line(raw, text, new):
    """NOTES.md with one dated line after its status (or its title)."""
    if CLASS_LINE in text: return text
    nl = '\r\n' if '\r\n' in text else '\n'
    L = text.split(nl)
    at = next((i for i, l in enumerate(L[:40]) if re.match(r'\W*status\b', l, re.I)), None)
    if at is None: at = next((i for i, l in enumerate(L[:40]) if l.startswith('#')), 0)
    while at + 1 < len(L) and L[at + 1].strip() and not L[at].startswith('#'): at += 1      # to the end of its paragraph
    said = {'read': 'read (at least 75% of the cipher words)', 'not read': 'decoded, not read (under 40% of the cipher words)'}[new]
    line = f'{CLASS_LINE}: **{said}**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.'
    return nl.join(L[:at + 1] + ['', line] + L[at + 1:])


def main(write):
    n, done = collections.Counter(), {}
    for p in sorted((ROOT / 'targets').glob('*/profile.json')):
        r = relabel(p.parent, p.read_bytes().decode('utf-8'))
        if not r: continue
        raw, old, new, moves = r
        n['profiles'] += 1; n[f'{old} -> {new}'] += 1; n['texts'] += len(moves)
        if old != new: done[p.parent.name] = new
        if not write: continue
        p.write_bytes(raw.encode('utf-8'))
        q = p.parent / 'NOTES.md'
        if old != new and q.exists(): q.write_bytes(notes_line(raw, q.read_bytes().decode('utf-8'), new).encode('utf-8'))
    print(dict(n))
    if write: (HERE / 'v11_classes.json').write_text(json.dumps(done, indent=0) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main('--write' in sys.argv)

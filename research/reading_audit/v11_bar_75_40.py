"""v11 (1 Jan 2027): what the thresholds of README Conventions (75% read, 40% read in part, after George Lasry) change.

    python research/reading_audit/v11_bar_75_40.py        report only; nothing is written. Full list in v11_bar_75_40.tsv

Uses the recorded read_share (strict count) and reading_review; it measures nothing again and judges no reading.
  up      "read in part", reviewed A or B, translated, 75% to 95%          -> "read"
  held    "read in part" although at 95% or more: held for a reason of its own, so it needs a look, not a rule
  down    "read in part" under 40%                                         -> "decoded, not read"
  review  "decoded, not read" at 40% or more: moves only if a reader finds that it builds sentences
A target's class follows its documents: read when every text is read (or not prose) and read_bar()'s other conditions
hold, not read when no text is left at read or read in part, else read in part.
"""
import collections, csv, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'docs'))
import _texts as TX

sys.stdout.reconfigure(encoding='utf-8')
OLD_BAR = 0.95
# Held at "read in part" whatever the share: the key did not pass the test set for it (also every target whose
# outcome.validation.verdict is "fail"; no target classed read before 1 Jan 2027 had one) ...
HOLD_KEY = {
    'wachschlager1699': 'the one pre-registered test of the table on this passage failed (0.739 against 0.85)',
    'taulet1866': 'the key missed the rule fixed in advance (0.85 and a margin of 0.30)',
    'binasco1592': 'the held-out tests of the key stayed below the bar',
    'vanhalen1840': 'the pre-registered test failed: one of its three conditions was missed by 0.027',
    'camargo1908': 'the held-out test of 22 December 2026 missed its criterion',
    'wackerbarth1717': 'the declared ground-truth test failed, and the rule was changed after the result',
}
# ... or part of the item is not transcribed or not measured, so not every document is covered (the class only).
HOLD_COVER = {
    'dubellay65': '3 of 4 pages are not transcribed or deciphered in full',
    'nevers1594gondi': 'the 3 pages are transcribed in part',
    'paleologue1562': '2 of 4 pages are not transcribed or deciphered in full',
    'salviati1525': 'part of the volume is read in part only or not transcribed',
    'vilaflor1663': 'the long letter is not measured',
    'eck1532mar': 'ff. 14v-15v of the key letter are not transcribed',
}


def key_hold(name, o):
    """Why the key keeps this target at read in part, or None."""
    if name in HOLD_KEY: return HOLD_KEY[name]
    return 'the key failed its validation test' if (o.get('validation') or {}).get('verdict') == 'fail' else None


def move(folder, t, hold=None):
    """(move, new state) for one outcome.texts entry, or (None, its state)."""
    st, rs = TX.entry_state(t), t.get('read_share')
    if not isinstance(rs, (int, float)): return None, st
    graded = (t.get('reading_review') or TX.audit_review(folder, t)).get('grade') in ('A', 'B')
    english = bool(TX.listify(t.get('translation'))) or (t.get('language') or '').lower() == 'en'
    if st == 'read in part':
        if rs < TX.PART_BAR: return 'down', 'decoded, not read'
        if rs >= OLD_BAR: return 'held', st
        if rs >= TX.READ_BAR: return ('up', 'read') if graded and english and not hold else ('held', st)
    if st == 'decoded, not read' and rs >= TX.PART_BAR: return 'review', st
    return None, st


def new_class(o, docs, states, moved, name=''):
    """(class, why it is not read) with the texts at `states`; `moved` maps a document id to its texts' new states."""
    if o.get('class') not in ('read', 'read in part'): return o.get('class'), ''
    if not any(s in ('read', 'read in part') for s in states): return 'not read', ''
    why = [x for x in (key_hold(name, o), HOLD_COVER.get(name)) if x]
    if any(s in ('read in part', 'decoded, not read') for s in states): why.append('a text under the bar')
    fr = o.get('fraction_coherent', o.get('fraction_read'))
    floor = any(t.get('floor_used') for t in o.get('texts') or [])
    if not isinstance(fr, (int, float)): why.append('no measured share')
    elif fr < TX.READ_BAR and not floor: why.append('overall share under the bar')
    if o.get('fraction_read_method') == 'estimated': why.append('share estimated')
    if any(g.get('blocker') == 'not-attempted' for g in o.get('gaps') or []): why.append('a gap not attempted')
    if any(d.get('read') in ('read in part', 'not read') and set(moved.get(str(d.get('id')), ['?'])) - {'read', 'not prose'}
           for d in docs): why.append('a document not read')
    return ('read in part', '; '.join(why)) if why else ('read', '')


def main():
    rows, n, folders, classes, why_part, review_f = [], collections.Counter(), collections.defaultdict(set), collections.Counter(), collections.Counter(), {}
    for p in sorted((ROOT / 'targets').glob('*/profile.json')):
        prof = json.loads(p.read_text(encoding='utf-8'))
        o, name = prof.get('outcome') or {}, p.parent.name
        if o.get('texts_withheld') or not o.get('texts'): continue
        states, by_doc, moved = [], collections.defaultdict(list), False
        for t in o['texts']:
            m, st = move(p.parent, t, key_hold(name, o))
            states.append(st)
            for d in TX.listify(t.get('doc')): by_doc[str(d)].append(st)
            moved = moved or m in ('up', 'down')
            if m:
                n[m] += 1; folders[m].add(name)
                rows.append([name, t.get('label') or '/'.join(map(str, TX.listify(t.get('doc')))), m, TX.entry_state(t), st, t['read_share']])
        if not moved:                                  # the thresholds change nothing here
            if o.get('class') == 'read in part': why_part['no text moves'] += 1
            continue
        cls, why = new_class(o, prof.get('documents') or [], states, by_doc, name)
        if cls != o.get('class'):
            classes[f'{o.get("class")} -> {cls}'] += 1
            rows.append([name, '(target)', 'class', o.get('class'), cls, o.get('fraction_read')])
        elif cls == 'read in part': why_part[why] += 1
    out = pathlib.Path(__file__).with_suffix('.tsv')
    with out.open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['folder', 'text', 'move', 'now', 'then', 'share']); w.writerows(rows)
    for k in ('up', 'down', 'held', 'review'): print(f'{k:7} {n[k]:5} texts in {len(folders[k]):4} targets')
    print('targets changing class:', dict(classes))
    print('targets staying read in part:', dict(why_part.most_common()))


if __name__ == '__main__':
    main()

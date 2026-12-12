"""Choiseul's 1762 cipher (22PO/A/5, ff. 139r-140v) against its period decipherment (ff. 141r-141v).

Run from anywhere:  python targets/sartine1775/evidence/choiseul1762/check_1762.py [--check]

Reads the transcriptions in this folder and ../../key/key_v2.tsv. Writes
  new_values.tsv       every occurrence of each group in values.tsv: its 1762 context, the period text between the
                       nearest matched letters on each side (the anchors), and the value
  heldout_key_v2.tsv   every 1762 group that already has a value in key_v2.tsv, tested against the period text
  heldout_summary.tsv  the counts of that test
  counts.tsv           the 26 June 1775 word count before and after the changes in edits.tsv
With --check, the files are recomputed and compared with the committed ones instead of written.

Method. The 1762 groups are decoded with key_v2.tsv; a group without a value, or with an uncertain digit (?), is a
gap. One group at a time, every occurrence of that group is masked, the decoded stream is aligned to the period
decipherment letter by letter (difflib; letters only, accents removed, words in brackets in the transcription are
never matched), and the period text between the nearest aligned letters on each side is read off. unmatched_left and
unmatched_right count the stream letters between those anchors and the masked group that found no partner: when both
are 0, the period text in the gap belongs to the masked group alone.

Held-out result per occurrence: agree (the gap equals the key value; for a null, the gap is empty); agree, letters
left over (the key value begins or ends the gap, or a value of 3+ letters stands inside it: the other letters belong
to no group of the stream, e.g. an -s the cipher does not write); agree, shortened (the gap is the beginning of the
value: a small figure under a group shortens it, and the transcription omits those marks); agree, spelling (equal
when i, j, y count as one letter, u and v as one, and doubled letters as single); differs (both anchors tight and none
of these); undecided (an anchor is not tight, so the gap also holds part of a neighbour; only an exact match counts
there). No value in key_v2.tsv was taken from the 1762 pair (the target's notes record it as unopened), so the
test is held out from the key. It was run after the 1762 pair had been read, so it is not preregistered.
"""
import csv
import difflib
import hashlib
import io
import re
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent.parent
CHECK = '--check' in sys.argv[1:]


def read_tsv(path):
    text = Path(path).read_text(encoding='utf-8').replace('\r', '')
    return list(csv.DictReader(io.StringIO(text), delimiter='\t'))


def tsv_text(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, delimiter='\t', lineterminator='\n')
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue()


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower().replace('œ', 'oe'))
    return ''.join(c for c in s if 'a' <= c <= 'z')


key_path = TARGET / 'key' / 'key_v2.tsv'
key_bytes = key_path.read_bytes().replace(b'\r', b'')
key_rows = [l.split('\t') for l in key_bytes.decode('utf-8').splitlines() if l and not l.startswith('#')]
key = {r[0]: r[1] for r in key_rows}
source = {r[0]: r[2] for r in key_rows}


def source_class(g):
    s = source[g]
    if s.startswith('aug1775-p1-7') or s.startswith('pairs-after-freeze'):
        return 'decipherment pairs 1774-75'
    if s.startswith('checker-correction'):
        return 'checker correction'
    if '(after 1758' in s:
        return 'added after the 1758 test'
    if s.startswith('inferred-sure'):
        return 'inferred from context, sure'
    if s.startswith('inferred-probable'):
        return 'inferred from context, probable'
    return 'other'


tokens = [(r['line'], i, g) for r in read_tsv(HERE / 'cipher_1762.tsv') for i, g in enumerate(r['base_groups'].split(), 1)]
lines = read_tsv(HERE / 'decipherment_1762.tsv')
clear = '\n'.join(r['text'] for r in lines).replace('-\n', '')
# A word in brackets (doubtful or illegible in the period copy) can never be matched.
clear = ''.join(norm(w) if not w.startswith('[') else '!' for w in clear.split())


def value(g):
    return norm(key[g]) if g in key and '?' not in g else None


def masked(group):
    chunks = ['~' if g == group else (value(g) if value(g) is not None else '~') for _, _, g in tokens]
    stream = ''.join(chunks)
    blocks = difflib.SequenceMatcher(None, stream, clear, autojunk=False).get_matching_blocks()
    charmap = {b.a + i: b.b + i for b in blocks for i in range(b.size)}
    starts, off = [], 0
    for c in chunks:
        starts.append(off)
        off += len(c)
    out = {}
    for ix, (loc, col, g) in enumerate(tokens):
        if g != group:
            continue
        p = starts[ix]
        left = next((i for i in range(p - 1, -1, -1) if i in charmap), -1)
        right = next((i for i in range(p + 1, len(stream)) if i in charmap), len(stream))
        a = charmap[left] + 1 if left != -1 else 0
        b = charmap[right] if right != len(stream) else len(clear)
        out[ix] = (clear[max(0, a - 18):a], clear[a:b], clear[b:b + 18], p - left - 1, right - p - 1)
    return out


def context(ix, width=3):
    lo, hi = max(0, ix - width), min(len(tokens), ix + width + 1)
    parts = []
    for j in range(lo, hi):
        g = tokens[j][2]
        if j == ix:
            parts.append(f'[{g}]')
        else:
            parts.append(f'{g}={key[g]}' if g in key else f'{g}=?')
    return ' '.join(parts)


# (b) The groups proposed from the 1762 pair, every occurrence.
proposals = read_tsv(HERE / 'values.tsv')
new_rows = []
for p in sorted(proposals, key=lambda r: int(r['group'])):
    res = masked(p['group'])
    for ix, (lc, gap, rc, ul, ur) in sorted(res.items()):
        loc, col, _ = tokens[ix]
        new_rows.append((p['group'], p['value_in_1762'], p['use'], f'{loc}.{col}', context(ix), key.get(p['group'], ''),
                         lc, gap, rc, ul, ur))
r387 = [r for r in new_rows if r[0] == '387']
assert [r[7] for r in r387] == ['im', 'im'] and all(r[9:] == (0, 0) for r in r387)

# (c) Every 1762 group that already has a value in key_v2.tsv.
def loose(s):
    s = s.replace('j', 'i').replace('y', 'i').replace('v', 'u')
    return re.sub(r'(.)\1+', r'\1', s)


def classify(want, gap, tight):
    if gap == want:
        return 'agree'
    if not tight:
        return 'undecided'
    if want and (gap.startswith(want) or gap.endswith(want) or (len(want) >= 3 and want in gap)):
        return 'agree, letters left over'      # the gap also holds letters that no group in the stream covers
    if gap and want.startswith(gap):
        return 'agree, shortened'              # a mark under the group can shorten it; the transcription omits marks
    if loose(gap) == loose(want) or (want and (loose(gap).startswith(loose(want)) or loose(gap).endswith(loose(want)))):
        return 'agree, spelling'               # i/j/y, u/v, single for double letters
    return 'differs'


held = []
for group in sorted({g for _, _, g in tokens if value(g) is not None}, key=int):
    want = value(group)
    for ix, (lc, gap, rc, ul, ur) in sorted(masked(group).items()):
        loc, col, _ = tokens[ix]
        result = classify(want, gap, ul == 0 and ur == 0)
        held.append((f'{loc}.{col}', group, key[group], source_class(group), lc, gap, rc, ul, ur, result))

uncertain = sum('?' in g for _, _, g in tokens)
no_value = sum('?' not in g and g not in key for _, _, g in tokens)
by_type = defaultdict(list)
for r in held:
    by_type[r[1]].append(r[9])


def type_result(rs):
    if 'differs' in rs:
        return 'differs'
    return 'agree' if any(r.startswith('agree') for r in rs) else 'undecided'


summary = [('cipher groups (occurrences)', len(tokens), ''),
           ('  with an uncertain digit (not tested)', uncertain, ''),
           ('  without a value in key_v2.tsv', no_value, ''),
           ('  with a value in key_v2.tsv', len(held), f"distinct groups: {len(by_type)}")]
tc = Counter(r[9] for r in held)
CLASSES = ('agree', 'agree, letters left over', 'agree, shortened', 'agree, spelling', 'differs', 'undecided')
for res in CLASSES:
    summary.append((f'    {res}', tc[res], ''))
decided = len(held) - tc['undecided']
agreeing = sum(tc[c] for c in CLASSES[:4])
summary.append(('    decided occurrences that agree (all four agree classes)', f"{agreeing}/{decided}",
                f"{agreeing / decided:.3f}"))
summary.append(('    decided occurrences that agree exactly', f"{tc['agree']}/{decided}", f"{tc['agree'] / decided:.3f}"))
ty = Counter(type_result(v) for v in by_type.values())
for res in ('agree', 'differs', 'undecided'):
    summary.append((f'  distinct groups: {res}', ty[res], 'differs = at least one decided occurrence differs'))
for cls in ('decipherment pairs 1774-75', 'checker correction', 'inferred from context, sure',
            'inferred from context, probable', 'added after the 1758 test'):
    c = Counter('agree' if r[9].startswith('agree') else r[9] for r in held if r[3] == cls)
    summary.append((f'  by key source: {cls}', sum(c.values()),
                    f"agree {c['agree']}, differs {c['differs']}, undecided {c['undecided']}"))
summary.append(('key_v2.tsv sha256 (CR removed)', hashlib.sha256(key_bytes).hexdigest(), ''))

# The 26 June 1775 count, before and after the changes in edits.tsv (the target's own counter).
reading = (TARGET / 'reading_fr_v2.md').read_text(encoding='utf-8').replace('\r', '')
for e in read_tsv(HERE / 'edits.tsv'):
    old, new = e['old'].replace('\\n', '\n'), e['new'].replace('\\n', '\n')
    assert reading.count(old) == int(e['count']), old
    reading = reading.replace(old, new)
validation = (TARGET / 'validation_v2.tsv').read_text(encoding='utf-8').replace('\r', '').splitlines()
props = {p['group']: p for p in proposals}
vgroups = [l.split('\t')[0] for l in validation]
for i, line in enumerate(validation):
    if not line or line.startswith('#'):
        continue
    g, old = line.split('\t')[:2]
    p = props.get(g, {})
    if g == '264' and vgroups[i - 2:i + 2] == ['482', '551', '264', '122']:
        assert old == 'fro'
        validation[i] = f'{g}\tci'
    elif g == '387':
        assert old == 'peu'
        validation[i] = f'{g}\tim'
    elif old == '?' and p.get('use') in ('apply', 'marked'):
        validation[i] = f"{g}\t{norm(p['value_in_1762'])}"
counts = []
with tempfile.TemporaryDirectory() as tmp:
    (Path(tmp) / 'reading.md').write_text(reading, encoding='utf-8')
    (Path(tmp) / 'validation.tsv').write_text('\n'.join(validation) + '\n', encoding='utf-8')
    for label, r, v in [('before', TARGET / 'reading_fr_v2.md', TARGET / 'validation_v2.tsv'),
                        ('after', Path(tmp) / 'reading.md', Path(tmp) / 'validation.tsv')]:
        out = subprocess.run([sys.executable, '-I', str(TARGET / 'scripts' / 'count_words.py'), str(r), str(v)],
                             capture_output=True, text=True, check=True).stdout.splitlines()[0].split('\t')
        counts.append((label, int(out[5]), int(out[1]), int(out[3])))

outputs = {
    'new_values.tsv': tsv_text(['group', 'value', 'decision', 'place_1762', 'cipher_context_1762', 'key_v2_value',
                                'left_anchor', 'period_text_in_gap', 'right_anchor', 'unmatched_left',
                                'unmatched_right'], new_rows),
    'heldout_key_v2.tsv': tsv_text(['place_1762', 'group', 'key_v2_value', 'key_source', 'left_anchor',
                                    'period_text_in_gap', 'right_anchor', 'unmatched_left', 'unmatched_right',
                                    'result'], held),
    'heldout_summary.tsv': tsv_text(['measure', 'count', 'note'], summary),
    'counts.tsv': tsv_text(['edition', 'sure', 'cipher_words', 'holes'], counts),
}
bad = 0
if CHECK:
    recorded = [r['count'] for r in read_tsv(HERE / 'heldout_summary.tsv') if r['measure'].startswith('key_v2.tsv sha256')]
    if recorded and recorded[0] != hashlib.sha256(key_bytes).hexdigest():
        print(f'key_v2.tsv has changed since these files were written (recorded {recorded[0]}); '
              'the outputs are expected to differ, nothing compared.')
        sys.exit(0)
for name, text in outputs.items():
    path = HERE / name
    if CHECK:
        same = path.exists() and path.read_text(encoding='utf-8').replace('\r', '') == text
        print(name, 'reproduced' if same else 'DIFFERS')
        bad += not same
    else:
        path.write_text(text, encoding='utf-8')
print(f"1762: {len(tokens)} groups; {len(held)} with a key_v2 value ({len(by_type)} distinct); "
      f"decided {decided}: agree {agreeing} (exactly {tc['agree']}), differs {tc['differs']}; undecided {tc['undecided']}; "
      f"distinct groups agree {ty['agree']}, differs {ty['differs']}, undecided {ty['undecided']}")
print('26 June 1775 sure/words/holes:', counts)
sys.exit(1 if bad else 0)

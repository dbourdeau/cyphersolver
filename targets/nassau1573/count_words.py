"""Strict count of the cipher words in WVO 5549 pp. 1-3 (Key A), letter by letter, without nulls.
alignment.tsv lists every cipher word with its numbers; this script verifies that:
  1. the numbers in alignment.tsv are identically those of transcription_5549.txt in order;
  2. the cipher-bearing words in reading_5549.md (after removing {clear} spans) match alignment.tsv in order;
  3. every word without brackets matches key.tsv (fixed values only) letter for letter (u=v, i=j).
Every unread nomenclator code and every misspelt/slip word carries brackets and counts as a hole (not read).
Writes COUNTS.json; pass --check to verify."""
import json, re, sys, unicodedata
import replay

fold = lambda s: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower())).replace('v', 'u').replace('j', 'i')
rows = [r.split('\t') for r in (replay.HERE / 'alignment.tsv').read_text(encoding='utf-8').splitlines()[1:]]
C = {}; holes = {}; allsigns = []; non_null_signs = []
for d in replay.DOCS:
    R = [r for r in rows if r[0] == d]
    it = [(t, v) for _, _, t, v in replay.tokens([d]) if v is not None]
    allsigns += [t for t, _ in it]
    non_null_signs += [t for t, v in it if v != '']
    t = (replay.HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('## p. ', 1)[1]
    t = re.sub(r'(?m)^(## p\. )?\d+$', '', t)
    # Remove {clear} spans WITHOUT inserting spaces so hybrid words like Gube{rn}ator collapse to Gubeator
    t_no_clear = re.sub(r'\{[^}]*\}', '', t)
    assert ''.join(re.sub(r'[\s.,;:?!]', '', t_no_clear)) == ''.join(re.sub(r'[\s.,;:?!]', '', r[3]) for r in R), ('words', d)
    c = C[d] = dict(cipher_words=0, key_alone=0, holes=0, open_codes=0, slips=0)
    holes[d] = []
    i = 0
    for _, page, sg, w, cls in R:
        sg = sg.split()
        got = it[i:i + len(sg)]; i += len(sg)
        assert [x for x, _ in got] == sg, ('numbers', d, sg, [x for x, _ in got])
        if '[' not in w:
            assert ''.join(fold(v) for x, v in got if v != '?') == fold(w) and all(v != '?' for x, v in got), (d, page, sg, w, got)
        c['cipher_words'] += 1
        if '[' in w:
            c['holes'] += 1
            if cls == 'slip': c['slips'] += 1
            else: c['open_codes'] += 1
            holes[d].append(f'{w} ({cls})')
        else:
            c['key_alone'] += 1
    assert i == len(it), ('left over', d, i, len(it))

for c in C.values():
    c['key_alone_share'] = round(c['key_alone'] / c['cipher_words'], 3)

s = json.dumps({
    'numbers_total': len(allsigns),
    'numbers_without_nulls': len(non_null_signs),
    'nulls': len(allsigns) - len(non_null_signs),
    'distinct_without_nulls': len(set(non_null_signs)),
    'letters': C,
    'hole_words': holes,
}, ensure_ascii=False, indent=1) + '\n'
f = replay.HERE / 'COUNTS.json'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8'); print(s)

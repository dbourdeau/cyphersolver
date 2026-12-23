"""Strict count of the code words, text by text. alignment.tsv gives every word with its numbers; this script checks that the numbers are those of
the transcriptions in order, that the words are those of the readings in order, and that every word without a bracket is what key.tsv gives from
decipherments of the time or, for Danish and Dane, from two letters enclosed in clear. A word with a bracket is a hole. Writes COUNTS.json."""
import collections, json, re, sys
import replay
fold = lambda s: re.sub(r'[^a-z]', '', s.lower())
al = [r.split('\t') for r in (replay.HERE / 'alignment.tsv').read_text(encoding='utf-8').splitlines()[1:]]
k = replay.key(); src = {r[0]: r[2] for r in replay.rows()}
C = collections.OrderedDict(); holes = {}
F = ('code_words', 'deciphered_on_the_page', 'read_by_us_with_its_values', 'read_by_us_from_enclosed_letters', 'holes')
R = replay.reading()
for d in replay.DOCS:
    A = [r for r in al if r[0] == d]
    assert [w for _, _, s in replay.lines([d]) for w in s] == [r[3] for r in A], ('numbers', d)
    txt = ' '.join(R[s] for s in dict.fromkeys(sec for sec, _, _ in replay.lines([d])))
    words = [w for w in re.findall(r"(?:\[\.\.\.\]|[\w\[\]'-])+", txt)]
    assert [w.lower() for w in words] == [w.lower() for r in A for w in r[4].split()], ('words', d)
    c = C.setdefault(d, dict.fromkeys(F, 0)); holes[d] = []
    for _, fr, _, code, w, basis, over in A:
        c['code_words'] += 1
        if '[' in w: c['holes'] += 1; holes[d].append(w); continue
        v = ''.join(x or '#' for _, x in replay.units(code, k)); assert fold(v) == fold(w), (fr, code, w, v)
        c['deciphered_on_the_page' if over else 'read_by_us_from_enclosed_letters' if basis == 'E' else 'read_by_us_with_its_values'] += 1
C['all'] = {f: sum(c[f] for c in C.values()) for f in F}
for c in C.values(): c['read'] = c['code_words'] - c['holes']; c['share'] = round(c['read'] / c['code_words'], 3); c['share_from_decipherments_alone'] = round((c['read'] - c['read_by_us_from_enclosed_letters']) / c['code_words'], 3)
n = collections.Counter(x for _, _, s in replay.lines() for w in s for x in replay.split(w)[0])
s = json.dumps({'numbers': sum(n.values()), 'different_numbers': len(n), 'values_from_decipherments_of_the_time': sum(v == 'G' for v in src.values()),
                'values_placed_by_us_or_the_editors': sum(v in 'PO' for v in src.values()), 'texts': C, 'hole_words': holes}, ensure_ascii=False, indent=1) + '\n'
f = replay.HERE / 'COUNTS.json'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8'); print(s)

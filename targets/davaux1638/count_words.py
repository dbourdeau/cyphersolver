"""Strict count of the cipher words, letter by letter. alignment.tsv gives every word with its signs; this script checks that the signs are
those of the transcriptions in order, that the words are those of the readings in order, and that every word without a bracket is exactly
what key.tsv gives. A word with a bracket is a hole. Writes COUNTS.json."""
import collections, json, re, sys, unicodedata
import replay
fold = lambda s: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower())).replace('v', 'u').replace('j', 'i')
rows = [r.split('\t') for r in (replay.HERE / 'alignment.tsv').read_text(encoding='utf-8').splitlines()[1:]]
kr = {r[0]: r for r in (x.split('\t') for x in (replay.HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])}
assert {r[2] for r in kr.values()} <= {'T', 'T+G', 'G'}  # his table, a period decipherment, or both: no value of our own
n = collections.Counter(x for _, _, s in replay.lines() for x in s)
spell = lambda sg: ''.join(fold(kr[s][1]) if s in kr else '#' for s in sg)
F = ('cipher_words', 'printed_by_tomokiyo', 'key_alone')
C = collections.OrderedDict(); holes = {}
for d in replay.DOCS:
    R = [r for r in rows if r[0] == d]
    assert [x for _, _, s in replay.lines([d]) for x in s] == [x for r in R for x in r[2].split()], ('signs', d)
    t = (replay.HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('## f. ', 1)[1]
    t = re.sub(r'(?m)^(## f\. )?\d+[rv]$', '', t); t = re.sub(r'\{[^}]*\}', ' ', t)
    words = [x.rstrip(',.;') for x in t.split() if re.search(r'[\w<]', x)]
    assert [fold(x) for x in words] == [fold(x) for r in R for x in r[3].split()], ('words', d)
    c = C.setdefault(d, dict.fromkeys(F, 0)); holes[d] = []
    for _, leaf, sg, w, tom in R:
        sg = sg.split(); k = len(w.split()); c['cipher_words'] += k; c['printed_by_tomokiyo'] += k * (tom == 'yes')
        if '[' in w:
            holes[d].append(w); continue
        assert spell(sg) == fold(w), (d, leaf, sg, w, spell(sg)); c['key_alone'] += k
C['all'] = {f: sum(c[f] for c in C.values()) for f in F}
C['new (168 f. 246 and 170 f. 228)'] = {f: C['168f246'][f] + C['170f228'][f] for f in F}
for c in C.values():
    c['holes'] = c['cipher_words'] - c['key_alone']; c['key_alone_share'] = round(c['key_alone'] / c['cipher_words'], 3)
s = json.dumps({'signs': sum(n.values()), 'distinct': len(n), 'letters': C, 'hole_words': holes}, ensure_ascii=False, indent=1) + '\n'; f = replay.HERE / 'COUNTS.json'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8'); print(s)

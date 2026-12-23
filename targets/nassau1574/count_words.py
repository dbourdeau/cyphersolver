"""Strict count of the cipher words, letter by letter. alignment.tsv gives every word with its numbers; this script checks that the numbers
are those of the transcriptions in order, that the words are those of the readings in order, and that every word without a bracket is
exactly what key.tsv gives. A word with a bracket is a hole. A number for a name or a word counts as one word. Writes COUNTS.json."""
import json, re, sys, unicodedata
import replay
fold = lambda s: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower())).replace('v', 'u').replace('j', 'i')
rows = [r.split('\t') for r in (replay.HERE / 'alignment.tsv').read_text(encoding='utf-8').splitlines()[1:]]
C = {}; holes = {}; allsigns = []
for d in replay.DOCS:
    R = [r for r in rows if r[0] == d]; it = [(t, v) for _, _, t, v in replay.tokens([d]) if v is not None]; allsigns += [t for t, _ in it]
    t = (replay.HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('## p. ', 1)[1]
    t = re.sub(r'(?m)^(## p\. )?\d$', '', t); t = re.sub(r'\{[^}]*\}', ' ', t)
    assert ''.join(x for x in re.sub(r'[\s.,;:]', '', t)) == ''.join(re.sub(r'[\s.,;:]', '', r[3]) for r in R), ('words', d)
    c = C[d] = dict(cipher_words=0, key_alone=0, holes=0, slips_kept=0); holes[d] = []; i = 0
    for _, page, sg, w, cls in R:
        sg = [] if sg == '-' else sg.split(); got = it[i:i + len(sg)]; i += len(sg)
        assert [x for x, _ in got] == sg, ('numbers', d, sg)
        if '[' not in w: assert ''.join(fold(v) for x, v in got if v != '?') == fold(w) and all(v != '?' or x == '??' for x, v in got), (d, page, sg, w)
        if cls == 'stray': continue
        c['cipher_words'] += 1; c['slips_kept'] += cls == 'key, slip kept'
        if '[' in w: c['holes'] += 1; holes[d].append(f'{w} ({cls})')
        else: c['key_alone'] += 1
    assert i == len(it), ('left over', d)
C['all'] = {f: sum(c[f] for c in C.values()) for f in ('cipher_words', 'key_alone', 'holes', 'slips_kept')}
for c in C.values():
    c['key_alone_share'] = round(c['key_alone'] / c['cipher_words'], 3)
    c['share_if_slips_kept_were_holes'] = round((c['key_alone'] - c['slips_kept']) / c['cipher_words'], 3)
s = json.dumps({'numbers': len(allsigns), 'distinct': len(set(allsigns)), 'letters': C, 'hole_words': holes}, ensure_ascii=False, indent=1) + '\n'
f = replay.HERE / 'COUNTS.json'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8'); print(s)

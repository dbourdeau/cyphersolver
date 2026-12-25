"""Strict count of the cipher words. alignment.tsv gives every word of reading.md with its signs; this script checks that the signs are
those of transcription.txt in order, that the words are those of reading.md in order, and that every word without a bracket is exactly
what key.tsv gives. A word with a bracket is a hole. Writes COUNTS.json."""
import collections, json, re, sys, unicodedata
import replay
fold = lambda s: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower())).replace('v', 'u').replace('j', 'i')
rows = [r.split('\t') for r in (replay.HERE / 'alignment.tsv').read_text(encoding='utf-8').splitlines()[1:]]
kr = {r[0]: r for r in (x.split('\t') for x in (replay.HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]) if len(r) > 2}
signs = [x for _, s in replay.lines() for x in s]
assert signs == [x for r in rows for x in r[1].split()], 'signs of alignment.tsv and transcription.txt differ'
text = (replay.HERE / 'reading.md').read_text(encoding='utf-8').split('## f. ', 1)[1]
text = re.sub(r'(?m)^(## f\. )?7[34][rv]$', '', text).replace('[{tre}...]', '[...]')
text = re.sub(r'\{\[[^\]]*\]\}|\{[^}]*\}', ' ', text).replace('[<i 9>]', '[<i9>]').replace('[... ...ance]', '[...ance]')
words = [x for x in text.split() if re.search(r'[\w\[]', x)]
assert words == [x for r in rows for x in r[2].split()], 'words of alignment.tsv and reading.md differ'
n = collections.Counter(signs)
single = {s for s, r in kr.items() if r[2] == 'L' and n[s] == 1}


def spells(sg, need):
    outs = {''}
    for s in sg:
        v = kr[s][1] if s in kr else '#'
        outs = {o + fold(x) for o in outs for x in ('' if v == '-' else v).split('|')}
    return need in outs


C = collections.OrderedDict(); holes = []
for leaf, sg, w in rows:
    c = C.setdefault(leaf, dict(cipher_words=0, key_alone=0, with_our_values=0, with_values_seen_once=0))
    sg = sg.split(); k = len(w.split()); c['cipher_words'] += k
    once = [s for s in sg if s in single]
    if '[' in w:
        holes.append(w.strip(',.'))
        if '[?' in w and once and spells(sg, fold(w)): c['with_values_seen_once'] += k
        continue
    assert spells(sg, fold(w)), (leaf, sg, w)
    assert not once, (w, once)
    c['with_our_values'] += k; c['with_values_seen_once'] += k
    c['key_alone'] += k * (not any(kr[s][2] == 'L' for s in sg))
tot = {x: sum(c[x] for c in C.values()) for x in ('cipher_words', 'key_alone', 'with_our_values', 'with_values_seen_once')}
tot['holes'] = tot['cipher_words'] - tot['with_our_values']
for x in ('key_alone', 'with_our_values', 'with_values_seen_once'): tot[x + '_share'] = round(tot[x] / tot['cipher_words'], 3)
out = {'signs': len([s for s in signs if s != '[...]']), 'leaves': C, 'all': tot, 'hole_words': holes}
s = json.dumps(out, ensure_ascii=False, indent=1) + '\n'; f = replay.HERE / 'COUNTS.json'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8'); print(s)

"""Strict count of the cipher words. alignment.tsv gives every cipher word with its signs and its form in the reading. This script checks that
1. the signs are those of transcription.txt, in order (the nulls 450, 460, 470 are left out: they are not words);
2. the words are those of the reading files, in order;
3. every word without a bracket is exactly what key.tsv gives, with values of class T (Tomokiyo) or G (the office's decipherments) only;
4. the English has the same number of brackets as the French on every page.
A word with a bracket is a hole. Writes COUNTS.json; --check compares."""
import collections, json, re, sys
import replay
rows = replay.table('alignment.tsv'); NULLS = {'450', '460', '470'}
signs = [x for _, s in replay.lines() for x in s if x not in NULLS]
assert signs == [x for r in rows for x in r['signs'].split()], 'signs of alignment.tsv and transcription.txt differ'
src = {r['sign']: r['source'] for r in replay.table('key.tsv')}
KG, KP = replay.key('TG'), replay.key('TGP')
squash = lambda s: re.sub(r'\s+', '', s)
out = collections.OrderedDict()
for d in replay.LETTERS:
    fr = (replay.HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('\n## f. ')[1:]
    en = (replay.HERE / f'translation_{d}.md').read_text(encoding='utf-8').split('\n## f. ')[1:]
    assert [(p[:4], p.count('[')) for p in fr] == [(p[:4], p.count('[')) for p in en], 'holes of French and English differ'
    text = ' '.join(p.split('\n', 1)[1] for p in fr); mine = [r for r in rows if r['letter'] == d]
    assert squash(re.sub(r'\{[^}]*\}', ' ', text)).replace(',', '').replace('.', '').replace(';', '').replace(':', '') == \
        squash(''.join(r['reading'] for r in mine)).replace(',', '').replace('.', '').replace(';', '').replace(':', ''), 'words of alignment.tsv and reading differ in ' + d
    c = dict(cipher_words=0, key_alone=0, with_office_values=0, opened_only_by_print_1865=0)
    for r in mine:
        k = int(r['cipher_words']); c['cipher_words'] += k; sg = r['signs'].split(); w = replay.fold(r['reading'])
        if '[' in r['reading']:
            v = replay.values(sg, KP, w)
            c['opened_only_by_print_1865'] += k * (r['status'] == 'print' and None not in v and any(src[s] == 'P' for s in sg))
            continue
        v = replay.values(sg, KG, w); assert None not in v and replay.fold(''.join('' if x == '-' else x for x in v)) == w, (r['line'], sg, r['reading'])
        c['with_office_values'] += k; c['key_alone'] += int(r['key_alone'])
        if int(r['key_alone']) == k: assert all(src[s] == 'T' for s in sg), r
    out[d] = c
tot = {x: sum(c[x] for c in out.values()) for x in c}
tot['holes'] = tot['cipher_words'] - tot['with_office_values']
for x in ('key_alone', 'with_office_values'): tot[x + '_share'] = round(tot[x] / tot['cipher_words'], 3)
P = collections.Counter((r['book'], r['result']) for r in replay.table('print/compare.tsv'))
pr = {b: dict(cipher_words_in_printed_passages=P[b, 'agree'] + P[b, 'differ'] + P[b, 'hole'], holes=P[b, 'hole'], compared=P[b, 'agree'] + P[b, 'differ'], agree=P[b, 'agree']) for b in ('Simson 1865', 'Pages 1905')}
s = json.dumps({'signs': len(signs), 'letters': out, 'all': tot, 'comparison_with_print': pr}, ensure_ascii=False, indent=1) + '\n'; f = replay.HERE / 'COUNTS.json'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8'); print(s)

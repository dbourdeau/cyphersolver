"""Strict count of the cipher words: python count_words.py [--check]
1. the signs of alignment.tsv are those of transcription.txt, in order;
2. its words are the cipher words (** **) of reading.md, in order;
3. a word without a bracket is exactly what key.tsv gives, letter for letter (case, accents, apostrophe and space aside; u/v and i/j alike);
4. the English has a hole where the French has one.
A word in [ ] is a hole. Class T = Tomokiyo's table, O = proved by the decipherment of 1659 on f. 440r."""
import json, re, sys
import replay
rows = replay.table('alignment.tsv'); key = {r['sign']: r for r in replay.table('key.tsv')}
signs = [x for _, s in replay.lines() for x in s]
assert signs == [x for r in rows for x in r['signs'].split()], 'signs of alignment.tsv and transcription.txt differ'
fr = (replay.HERE / 'reading.md').read_text(encoding='utf-8').split('\n## ', 1)[1]; en = (replay.HERE / 'translation.md').read_text(encoding='utf-8').split('\n## ', 1)[1]
cipher = ''.join(re.findall(r'\*\*(.+?)\*\*', fr))
assert re.sub(r'\s', '', cipher) == re.sub(r'\s', '', ''.join(r['reading'] for r in rows)), 'words of alignment.tsv and reading.md differ'
assert fr.count('[') == en.count('['), 'holes of French and English differ'
c = dict(signs=len(signs), cipher_words=len(rows), tomokiyo_alone=0, with_office_values=0, holes=0, holes_that_differ_only_in_spelling=0)
for r in rows:
    sg = r['signs'].split(); out = ''.join(key[s]['value'] for s in sg if key[s]['value'] != '-'); assert out == r['key_output'], r
    if '[' in r['reading']:
        c['holes'] += 1; c['holes_that_differ_only_in_spelling'] += 1; assert replay.fold(out) != replay.fold(r['reading'])
        continue
    assert replay.fold(out) == replay.fold(r['reading']), r
    c['with_office_values'] += 1; c['tomokiyo_alone'] += all(key[s]['source'] == 'T' for s in sg)
c['share'] = round(c['with_office_values'] / c['cipher_words'], 3)
s = json.dumps(c, indent=1) + '\n'; f = replay.HERE / 'COUNTS.json'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8'); print(s)

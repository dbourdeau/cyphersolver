"""Count the blind sign check again from the text files in this folder.

Run from anywhere:  python score.py
Reads only this folder, ../heldout/KEY_frozen.tsv and the figures of ../strict_count.md (written below as BASE).
"""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
BASE = {'W': (473, 545), 'X': (76, 88)}      # strict_count.md: sure words, all words (W letter 1, X letter 2)


def table(name):
    with open(HERE / name, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def answers(name):
    lines = (HERE / name).read_text(encoding='utf-8').splitlines()
    return {l.split('\t')[0]: l.split('\t')[1] for l in lines if l.strip()}


code = {r['key_code']: r['s_code'] for r in table('sign_codes.tsv')}
name = {v: k for k, v in code.items()}
key = table('answer_key.tsv')
readers = [answers('answers_reader1.tsv'), answers('answers_reader2.tsv')]

# Test 1: controls
controls = [r for r in key if r['type'] == 'control']
strokes = [r for r in controls if r['expected_key_code'] in ('L', 'I')]
for n, a in enumerate(readers, 1):
    right = [sum(a[r['item']] == r['expected_s_code'] for r in rows) for rows in (controls, strokes)]
    print(f'reader {n}: controls {right[0]}/{len(controls)}, of these L and I {right[1]}/{len(strokes)}')

# Test 1: words. A word with a sign that could not be located stays probable, whatever the readers saw.
not_located = {r['word_id'] for r in table('not_located.tsv')}
words = {}
for r in key:
    if r['type'] == 'target':
        words.setdefault(r['word_id'], []).append(r)
passed = []
print('\nwords that do not pass test 1:')
for w, rows in sorted(words.items()):
    if w in not_located:
        continue
    if all(a[r['item']] == r['expected_s_code'] for r in rows for a in readers):
        passed.append(w)
    else:
        seen = '; '.join(f"sign {r['position']}: needed {r['expected_key_code']}, readers saw "
                         + ' and '.join(name.get(a[r['item']], a[r['item']]) for a in readers) for r in rows)
        print(f"  {w} {rows[0]['word']}: {seen}")
print('  not located:', ', '.join(sorted(not_located)))
print(f'test 1: {len(passed)} words pass, of {len(set(words) | not_located)}')

# Test 2: the signs of the whole word, from the reading and the frozen key
sign = {}
for l in (HERE.parent / 'heldout' / 'KEY_frozen.tsv').read_text(encoding='utf-8').splitlines():
    if '\t' in l:
        k, v = l.split('\t')
        sign[v] = k


def signs(word):
    w = word.lower().replace('ch', 'h').replace('v', 'u')      # one sign for ch and h, one for u and v
    return [code[sign['ch' if c == 'h' else c]] for c in w]


whole = [answers('answers_words_reader1.tsv'), answers('answers_words_reader2.tsv')]
removed = []
print('\ntest 2:')
for r in table('words_key.tsv'):
    w, n = r['word_id'], r['file'].split('.')[0]
    need = signs(words[w][0]['word'])
    ok = [a[n].split() == need for a in whole]
    if not all(ok):
        removed.append(w)
    print(f"  {w} {words[w][0]['word']}: needed {' '.join(need)}; reader 1 {'same' if ok[0] else whole[0][n]}; "
          f"reader 2 {'same' if ok[1] else whole[1][n]}")
kept = [w for w in passed if w not in removed]
print(f"test 2: {len(removed)} words removed ({', '.join(sorted(removed))}); {len(kept)} words pass both tests")

print('\nletter  strict count      after the model check')
total = [0, 0, 0]
for letter, label in (('W', '1'), ('X', '2')):
    sure, n = BASE[letter]
    now = sure + sum(w.startswith(letter) for w in kept)
    total = [t + v for t, v in zip(total, (sure, now, n))]
    print(f'{label:7} {sure}/{n} = {sure / n:.3f}   {now}/{n} = {now / n:.3f}')
print(f'both    {total[0]}/{total[2]} = {total[0] / total[2]:.3f}   {total[1]}/{total[2]} = {total[1] / total[2]:.3f}')

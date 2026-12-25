"""python3 count.py [--check]

1. Writes decryption_<letter>.txt, the unedited output of ../key.tsv and key_codes.tsv.
2. Counts the cipher words of the readings. A word with any bracket is a hole. Every other word must stand in the key's output,
   in order, letter for letter (u = v, i = j); the script stops if one does not. Nothing is counted that the key does not give.
3. Writes counts.json. With --check it writes nothing and compares with the files."""
import json, re, sys
from pathlib import Path
A = Path(__file__).resolve().parent
sys.path.insert(0, str(A.parent))
import replay

check = '--check' in sys.argv
fold = lambda s: re.sub(r'[^a-z0-9]', '', s.lower().replace('j', 'i').replace('v', 'u'))
K, SEC, READ = replay.key(), replay.sections(), replay.reading()
assert set(SEC) == set(READ)
bad = []


def save(name, text):
    f = A / name
    if not check: open(f, 'w', encoding='utf-8', newline='\n').write(text)
    elif not f.exists() or f.read_text(encoding='utf-8') != text: bad.append(name)


def words(s):
    """The cipher words of section s, each tested against the key's output."""
    W = [w for w in READ[s].split() if re.search(r'\w', w)]
    out = [('code', K.get(t, t)) if len(t) == 3 else ('open' if t == '?' else 'letter', K.get(t, '?')) for t in SEC[s] if t != '{']
    i, gap = 0, 0                                                         # gap = letters a hole just before may cover
    for w in W:
        if '[' in w: gap += len(fold(w)) + 2; continue
        if '\u00b0' in w:                                                 # a code word: one number, its value from key_codes.tsv
            j = next((j for j in range(i, len(out)) if out[j][0] == 'code' and fold(out[j][1]) == fold(w)), None)
            n = 1
        else:
            t = fold(w); n = len(t)
            j = next((j for j in range(i, len(out) - n + 1) if all(k == 'letter' for k, _ in out[j:j + n]) and fold(''.join(v for _, v in out[j:j + n])) == t), None)
        if j is None or j - i > gap: sys.exit(f'{s}: "{w}" is not what the key gives')
        i, gap = j + n, 0
    if len(out) - i > gap: sys.exit(f'{s}: cipher left over after the last word')
    return W


def row(W):
    h = [w for w in W if '[' in w]; o = [w for w in h if re.fullmatch(r'\W*\d+\W*', w)]; c = [w for w in W if '\u00b0' in w]
    n, r = len(W), len(W) - len(h)
    return {'cipher_words': n, 'read': r, 'read_share': round(r / n, 3), 'holes': len(h), 'code_numbers_without_value': len(o),
            'slips_cut_or_doubtful': len(h) - len(o), 'code_words': len(c), 'read_without_code_words': r - len(c), 'share_without_code_words': round((r - len(c)) / n, 3)}


W = {}
for s in SEC: W.setdefault(s.split()[0], []).extend(words(s))
for d in replay.DOCS: save(f'decryption_{d}.txt', replay.decryption(d))
C = {d: row(W[d]) for d in replay.DOCS}
C['boreel'] = row([w for d in replay.DOCS if d != '0405' for w in W[d]]); C['all'] = row([w for d in replay.DOCS for w in W[d]])
save('counts.json', json.dumps(C, indent=1) + '\n')
for d, o in C.items(): print(f"{d:7} {o['read']} of {o['cipher_words']} words ({o['read_share']}); without the code words {o['read_without_code_words']} ({o['share_without_code_words']}); holes {o['holes']}, {o['code_numbers_without_value']} of them code numbers")
if check: print('files differ: ' + ', '.join(bad) if bad else 'files agree'); sys.exit(bool(bad))

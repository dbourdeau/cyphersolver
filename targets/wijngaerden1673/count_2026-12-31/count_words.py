"""Three letters of 1673 counted with the register copies (RULE.md). Run: python count_words.py  (writes words.tsv)"""
import csv, pathlib, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
T = H.parent


def fold(s):
    """Case, accents, u/v, i/j/y and doubled letters."""
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub(r'(.)\1+', r'\1', s)


def dist(a, b):
    """Letters to put in, leave out or change."""
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1):
            q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]


def bar(n):
    """Words needed: 95 %, or at most 2 holes under 40 words."""
    need = -(-95 * n // 100)
    return min(need, n - 2) if n < 40 else need


# per letter: scan, words of the letter, code numbers known from scan 0019 (read by the key), places filled or judged by hand
# place -> (clear words of the register, scan of inv. 11671, verdict for code numbers)
LETTERS = {
    '31 October 1673': ('0155', 46, {'138'}, [], {
        '[182]#1': ('den Coninck van Denemarcken', '0571', 'clear'),
        '[137]#1': ('hare Ho: Mo:', '0571', 'clear'),
        'sodbnig#1': ('soodanich', '0571', ''),
        'sonde#1': ('sonder', '0571', ''),
        'contuntement#1': ('contentement', '0571', ''),
        '[182]#2': ('Denemarcken', '0571', 'hole')}),            # "Coninck" is not in the register here
    '4 November 1673': ('0159', 22, set(), ['[137]'], {          # 137, "tegens 137 sal treeden", is not in transcription.txt
        '[137]#1': ('105.', '0580', 'hole'),                     # the register has a number too
        '[265]#1': ('den Co: van Denemarcken', '0580', 'hole'),  # the register names one king for two codes
        '[182]#1': ('den Co: van Denemarcken', '0580', 'clear'),
        '[123]#1': ('Hertogh van Cöln', '0580', 'hole'),         # key.tsv has Celle, our correction
        '[126]#1': ('Wolffenbuttel', '0580', 'clear')}),
    '9 December 1673': ('0173', 14, set(), [], {
        'ministe#1': ('Minister', '0669', ''),
        '[265]#1': ('den Coningh van Vranckrijck', '0669', 'clear'),
        '[221]#1': ('den Coningh van Engelandt', '0669-0670', 'clear')}),
}
# run-on groups of decryption.txt divided as in reading_nl.md
SPLIT = {'aftemaeckenende': 'af te maecken ende', 'aenseeckere': 'aen seeckere', 'sondedit': 'sonde dit', 'sentimentenmeest': 'sentimenten meest'}

parts = re.split(r'^## scan (\d+)\n', (T / 'decryption.txt').read_text(encoding='utf-8'), flags=re.M)
dec = dict(zip(parts[1::2], parts[2::2]))
out = []
for name, (scan, n, known, extra, judged) in LETTERS.items():
    txt = re.sub(r'\{[^}]*\}|<\d+>', ' ', dec[scan])
    words = extra + [w for g in txt.split() for w in SPLIT.get(g, g).split()]
    seen, key, clear, holes = {}, 0, 0, []
    for w in words:
        seen[w] = seen.get(w, 0) + 1
        c, reg, st = judged.get(f'{w}#{seen[w]}', ('', '', 'key'))
        d = ''
        if c and w[0] != '[':
            d = dist(fold(w), fold(c)); st = 'clear' if d <= 1 else 'hole'
        assert w[0] != '[' or st != 'key' or w.strip('[]') in known, w
        key += st == 'key'; clear += st == 'clear'
        if st == 'hole': holes.append(f'{w} / {c}')
        out.append((name, scan, w, c, reg, d, st))
    assert len(words) == n, (name, len(words))
    print(f'{name}: {n} words; key alone {key} ({key / n:.3f}); with the register {key + clear} ({(key + clear) / n:.3f}); bar {bar(n)}; open: ' + ('; '.join(holes) or 'none'))
with open(H / 'words.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('letter\tscan\tkey_output\tregister\tregister_scan\tletters_apart\tstate\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in out))

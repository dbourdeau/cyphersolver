"""Apply the period key of 1739 (key_1739.tsv) sign by sign to the five transcriptions.

    python targets/suriname1743/decode.py            writes <doc>_decryption.txt for 1743, aug1744, 1744, nov12 and 1768
    python targets/suriname1743/decode.py --check    exit 1 if a decryption file differs from what the key gives

The output is the key's value for every sign and nothing else: no word is corrected, chosen or completed.
- A nomenclature sign ([STUK], [KOGEL] ...) gives its word or phrase from the key sheet.
- {x/y} (a sign the image leaves between two shapes) gives both values in braces, e.g. {t/d}.
- '0' is the o-sign as one reader typed it (value r). 'O' is a large round capital O that is not on the key sheet: no value, '?'.
- '?' in the transcription is a sign not read: '?'. An apostrophe written between signs is kept.
- [TL] (a tall teardrop loop, inv. 274 scans 214 and 771) and [i] (a dotted stroke, scan 773) are not on the key sheet: '?'.
- Punctuation the writer put inside or after a cipher word (. , : - and the brackets of a raised letter) is copied as written.
- Clear figures, leader dots and paragraph numbers are copied as they stand.
"""
import hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = os.path.join(HERE, 'key_1739.tsv')
SHA = '9490752ba5bea7a98263f3a9b5b6f195e1a41921b837c57d0d8cf2e2262a74fb'
DOCS = ['1743', 'aug1744', '1744', 'nov12', '1768']
# documents in which a token written only with digit-shaped signs is cipher (geweer = 934730), unless it is one figure long
DIGIT_CIPHER = {'1768', 'aug1744', 'nov12'}
PUNCT = '.,:-()'
TOK = re.compile(r'«[^»]*»|\(\.\.\.\)|\S+')
FIGURE = re.compile(r'[\d/½¾¼:()\[\]]+')


def load_key():
    data = open(KEY, 'rb').read()
    assert hashlib.sha256(data).hexdigest() == SHA, 'key_1739.tsv is not the frozen key'
    key = {}
    for line in data.decode('utf-8').splitlines():
        if line.startswith('# ') or line.startswith('code\t') or not line.strip(): continue
        code, _, value = line.split('\t')
        key[code] = value
    key['0'] = key['o']
    key["'"] = "'"          # an apostrophe the writer put between signs (d'armes, à written p')
    for c in '.,:-()': key[c] = c   # punctuation, copied as written
    return key


KEY_VALUES = load_key()


def signs(word):
    """'Lo7{6/b}' -> ['L', 'o', '7', ['6', 'b']]; '[STUK]' stays one sign."""
    out, i = [], 0
    while i < len(word):
        if word[i] == '[':
            j = word.index(']', i); out.append(word[i:j + 1]); i = j + 1
        elif word[i] == '{':
            j = word.index('}', i); out.append(word[i + 1:j].split('/')); i = j + 1
        else:
            out.append(word[i]); i += 1
    return out


def value(sign):
    return KEY_VALUES.get(sign, '?')


def decode_word(word):
    """The key output of one cipher word; a braced sign shows each value."""
    out = ''
    for s in signs(word):
        if isinstance(s, list):
            vals = [value(x) for x in s]
            out += vals[0] if len(set(vals)) == 1 else '{' + '/'.join(vals) + '}'
        else:
            out += value(s).replace(' ', '_')
    return out


def first_value(word):
    """The key output taking the first shape of each braced sign (used by count.py)."""
    return ''.join(value(s[0] if isinstance(s, list) else s) for s in signs(word))


def is_clear(tok):
    return tok.startswith('«') or tok == '(...)' or tok.startswith('[struck') or (FIGURE.fullmatch(tok) and not tok.startswith('[') and len(tok) < 2) \
        or tok in CLEAR_FIGURES


# figures written in clear inside the cipher of 1768 (the year, a fraction, the paragraph numbers, and two 53 at line starts
# that could be figures or cipher and are left out); every other token written with digit-shaped signs is cipher
CLEAR_FIGURES = {'1768', '3/4', '53', '/'}


def lines(doc):
    for l in open(os.path.join(HERE, f'{doc}_transcription.txt'), encoding='utf-8'):
        if l.startswith('#') or '|' not in l: continue
        ref, qty, text = [x.strip() for x in l.rstrip('\n').split('|', 2)]
        yield ref, qty, TOK.findall(text)


def cipher_tokens(doc, toks):
    """Indices of the tokens that are cipher words. In 1743 and 1744 every figure is clear; in the documents of DIGIT_CIPHER
    see CLEAR_FIGURES. A token of punctuation only is not a word."""
    out = []
    for k, t in enumerate(toks):
        if t.startswith('«') or t == '(...)' or t.startswith('[struck'): continue
        if re.fullmatch(r'[.,;:\-]+', t): continue
        if re.fullmatch(r'[\d/½¾¼:()]+', t) and (doc not in DIGIT_CIPHER or t in CLEAR_FIGURES or len(t) < 2 or not re.search(r'\d', t)): continue
        out.append(k)
    return out


def decryption(doc):
    out = [f'# {doc}: key_1739.tsv applied sign by sign to {doc}_transcription.txt by decode.py; unedited. v = u/v, y = ij/y as on the key sheet;',
           '# {a/b} = both values of a sign left between two shapes; ? = no value (a sign not read, the capital O, [TL] or [i]). Figures as written.']
    if doc in ('aug1744', '1744', 'nov12'):
        out.append('# On inv. 274 scans 214 and 771-773 the code r stands for every v-like sign, t or d (key_1739_notes.md 4); the key gives t.')
    for ref, qty, toks in lines(doc):
        cw = set(cipher_tokens(doc, toks))
        ws = [decode_word(t) if k in cw else t for k, t in enumerate(toks)]
        out.append(f'{ref} | {qty} | ' + ' '.join(ws))
    return '\n'.join(out) + '\n'


def main(argv):
    bad = 0
    for doc in DOCS:
        path = os.path.join(HERE, f'{doc}_decryption.txt')
        text = decryption(doc)
        if '--check' in argv:
            same = os.path.exists(path) and open(path, encoding='utf-8').read() == text
            print(f'{doc}_decryption.txt', 'reproduces' if same else 'DIFFERS'); bad += not same
        else:
            open(path, 'w', encoding='utf-8').write(text); print('wrote', path)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

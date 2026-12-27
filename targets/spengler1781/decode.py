"""Apply the period key of 1739 (key_1739.tsv, a copy of targets/suriname1743/key_1739.tsv) sign by sign.

    python targets/spengler1781/decode.py            writes spengler_decryption.txt
    python targets/spengler1781/decode.py --check    exit 1 if the file differs from what the key gives

Nothing is corrected, chosen or completed. In this hand five pairs of the key's signs are drawn alike and y / Y both serve
for m and n; such a sign shows both values, {l/g}. {x/y} in the transcription (a sign the image leaves between two shapes)
shows the value of each shape. ? = a sign not read. v = u or v, y = ij, as on the key sheet. Clear figures are copied.
"""
import hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHA = '9490752ba5bea7a98263f3a9b5b6f195e1a41921b837c57d0d8cf2e2262a74fb'
MERGED = {'g': 'g9', 'e': 'eE', 'd': 'dD', '6': '6&', 'y': 'yY', 'Y': 'Yy', 'O': 'o'}   # NOTES.md, The key in this hand
TRANSCRIPTION = os.path.join(HERE, 'spengler_transcription.txt')
OUT = os.path.join(HERE, 'spengler_decryption.txt')


def load_key():
    data = open(os.path.join(HERE, 'key_1739.tsv'), 'rb').read()
    assert hashlib.sha256(data).hexdigest() == SHA, 'key_1739.tsv is not the frozen key'
    key = {}
    for line in data.decode('utf-8').splitlines():
        if line.startswith('# ') or line.startswith('code\t') or not line.strip(): continue
        code, _, value = line.split('\t')
        key[code] = value
    return key


KEY = load_key()


def signs(word):
    out, i = [], 0
    while i < len(word):
        if word[i] == '{':
            j = word.index('}', i); out.append(word[i + 1:j].split('/')); i = j + 1
        else:
            out.append([word[i]]); i += 1
    return out


def values(sign):
    out = []
    for code in sign:
        for c in MERGED.get(code, code):
            v = KEY.get(c, '?')
            if v not in out: out.append(v)
    return out


def decode_word(word):
    return ''.join(v[0] if len(v) == 1 else '{' + '/'.join(v) + '}' for v in map(values, signs(word)))


def is_cipher(tok):
    return not (tok.startswith('«') or tok == '[struck]' or re.fullmatch(r'[.,;&]+', tok))


def lines(path=TRANSCRIPTION):
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or '|' not in l: continue
        ref, text = l.rstrip('\n').split(' | ', 1)
        yield ref, re.findall(r'«[^»]*»|\S+', text)


def decryption():
    out = ['# key_1739.tsv applied sign by sign to spengler_transcription.txt by decode.py; unedited. {a/b} = both values of a sign',
           '# with two; ? = a sign not read; v = u/v, y = ij/y as on the key sheet; ~ = the word goes on in the next line. Figures in clear.']
    for ref, toks in lines():
        out.append(ref + ' | ' + ' '.join((decode_word(t.rstrip('~')) + '~' * t.endswith('~')) if is_cipher(t) else t for t in toks))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    text = decryption()
    if '--check' in sys.argv:
        same = os.path.exists(OUT) and open(OUT, encoding='utf-8').read() == text
        print('spengler_decryption.txt', 'reproduces' if same else 'DIFFERS'); sys.exit(not same)
    open(OUT, 'w', encoding='utf-8').write(text); print('wrote', os.path.basename(OUT))

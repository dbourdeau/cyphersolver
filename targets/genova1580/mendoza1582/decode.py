"""Pedro de Mendoza to Philip II, Genoa, January to June 1582: cipher Cp.30. Standard library only.
The key is that of the letters of 1581 (../mendoza1581/key.tsv and key-additions.tsv) with the values in key-additions.tsv here,
and the functions are those of ../mendoza1581/decode.py, which also explains the file formats.
python decode.py          writes decryption_NNN.txt, the key's output line by line, nothing corrected
python decode.py count    checks words_NNN.txt against the key's output and against reading_NNN.md, and prints the counts"""
import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_mendoza1581_for_1582', HERE.parent / 'mendoza1581' / 'decode.py')
base = importlib.util.module_from_spec(_s)
_s.loader.exec_module(base)
_key1581 = base.load_key()
LETTERS = ('002', '005', '008', '011', '013', '015', '017', '018', '022', '037', '043', '045', '049',
           '053', '058', '062', '068', '071', '073', '079', '080', '081', '084', '086', '088', '091')


def load_key():
    k = {kind: dict(v) for kind, v in _key1581.items()}
    for l in (HERE / 'key-additions.tsv').read_text(encoding='utf8').splitlines():
        if l.strip() and l[0] != '#':
            kind, sign, val = l.split('\t')[:3]
            k[kind][sign] = val
    return k


base.HERE, base.LETTERS, base.load_key = HERE, LETTERS, load_key

def reading(n):
    """[(word, hole?)] of the cipher passages. V. M. (149*) and Su Magd. (108*) are one code and one word of words_NNN.txt each."""
    t = (HERE / f'reading_{n}.md').read_text(encoding='utf8').split('\n\n', 2)[2]
    t = re.sub(r'\{[^}]*\}', ' ', t).replace('V. Md.', 'VMd').replace('V. M.', 'VM').replace('Su Magd.', 'SuMagd')
    return [(m[1] or m[2], bool(m[1])) for m in re.finditer(r'\[([^\]]+)\]|(\w+)', t)]


base.reading = reading
value, lines, fold, words, count = base.value, base.lines, base.fold, base.words, base.count

if __name__ == '__main__':
    for n in LETTERS:
        o = [f'# Output of the key over transcription_{n}.txt, line by line, nothing corrected. [sign] = no value; <...> = clear text.']
        o += [name + '\t' + ' '.join(t if t[0] == '<' else f'[{t}]' if v is None else v for t, v in row if v != '' or t[0] == '<') for name, row in lines(n)]
        (HERE / f'decryption_{n}.txt').write_text('\n'.join(o) + '\n', encoding='utf8', newline='\n')
    if sys.argv[1:] == ['count']:
        T = [0, 0, 0, 0]
        for n in LETTERS:
            c = count(n)
            T = [a + b for a, b in zip(T, c)]
            print(f'no. {int(n)}: {c[0] - c[1]} of {c[0]} cipher words ({(c[0] - c[1]) / c[0]:.1%}); {c[1]} holes, {c[2]} of which read with another reader\'s sign; {c[3]} read words hold a sign the readers differ on')
        print(f'all: {T[0] - T[1]} of {T[0]} ({(T[0] - T[1]) / T[0]:.1%}); {T[1]} holes, {T[2]}; {T[3]}')

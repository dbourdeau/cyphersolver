"""Apply key.tsv to transcription.txt and print the decryption, line by line (standard library only).

Usage: python decrypt.py > decryption.txt
       python decrypt.py --check    compares the output with decryption.txt and prints the group counts
A sign with two values is printed (first|second), the series I value first.
Written for this repository from the key rule in issue #3035; the contributor's own script is in the Zenodo record.
"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key():
    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip(): continue
        sign, value, series = line.split('\t')[:3]
        key.setdefault(int(sign), []).append((value, series))
    return key


def decrypt():
    key, out, counts = load_key(), [], {'single': 0, 'double': 0, 'special': 0}
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip(): continue
        ref, body = line.split(None, 1)
        text = ''
        for tok in re.findall(r'\[[^\]]*\]|\d+|[.()]', body):
            if tok.isdigit():
                vals = key[int(tok)]
                if len(vals) > 1: text += '(' + '|'.join(v for v, _ in vals) + ')'; counts['double'] += 1
                else:
                    text += vals[0][0]
                    counts['single' if vals[0][1] in ('I', 'II') else 'special'] += 1
            elif tok == '.': text += ' \u00b7 '
            else: text += ' ' + tok + ' '
        out.append(ref + '  ' + re.sub(r'\s+', ' ', text).strip())
    return out, counts


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', newline='\n')
    lines, counts = decrypt()
    if '--check' in sys.argv:
        old = [l for l in (HERE / 'decryption.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
        print('groups', sum(counts.values()), counts, 'lines', len(lines), 'match' if old == lines else 'DIFFER')
        sys.exit(old != lines)
    print('# Unedited output of key.tsv on transcription.txt (decrypt.py). "\u00b7" is the writer\'s word point, (d|b) a sign with two values,')
    print('# <...> a code word, [36] the unread sign, other [...] text in clear.')
    print('\n'.join(lines))

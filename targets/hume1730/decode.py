"""Rebuild decryption.txt from transcription.txt and key.tsv, check the reading against the glosses, and count.

    python decode.py            writes decryption.txt
    python decode.py --check    compares only; exit 1 on any difference
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = ('# number=meaning: transcription.txt with the values of key.tsv put in, nothing edited. The values are the meanings written above the numbers in inv. 2166.\n'
        '# Where the clerk wrote two different meanings above one number, both are shown (a|b); glosses.tsv says which stands at which place. 141=? is open.\n')


def lines(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [l.rstrip('\n') for l in f if not l.startswith('#')]


def table(name):
    rows = [l.split('\t') for l in lines(name)]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def main():
    check, bad = '--check' in sys.argv, []
    key = {r['number']: r['value'] for r in table('key.tsv')}
    text = '\n'.join(lines('transcription.txt')).strip() + '\n'
    out = HEAD + '\n' + re.sub(r'⟦(\d+)⟧', lambda m: '⟦%s=%s⟧' % (m[1], key[m[1]] or '?'), text)
    path = os.path.join(HERE, 'decryption.txt')
    if check:
        with open(path, encoding='utf-8') as f:
            if f.read() != out:
                bad.append('decryption.txt is not the output of the key')
    else:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(out)
    gl = table('glosses.tsv')
    if [g['number'] for g in gl] != re.findall(r'⟦(\d+)⟧', text):
        bad.append('the numbers of glosses.tsv and transcription.txt differ')
    want = ['[%s]' % g['number'] if g['gloss'] == '(none)' else g['gloss'].replace('emb:', 'ember') for g in gl]
    body = '\n'.join(lines('reading.md')).split('\n\n', 2)[2]
    if re.findall(r'⟦(.*?)⟧', body) != want:
        bad.append('a word in the reading is not the gloss of its place')
    n, r = len(gl), sum(g['gloss'] != '(none)' for g in gl)
    kr = sum(bool(v) for v in key.values())
    print('%d of %d places have a meaning (%.3f); %d of %d different numbers' % (r, n, r / n, kr, len(key)))
    print('\n'.join(bad) if bad else 'all files agree')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())

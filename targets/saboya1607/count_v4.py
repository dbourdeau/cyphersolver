"""The text of 30 December 2026: key_v3.tsv (first values only) applied to transcription_v4.txt, and the count of words in reading_v4.txt.
    python count_v4.py            write decryption_v4.txt and print the count
    python count_v4.py --check    compare with the file"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
K = {r.split('\t')[0]: r.split('\t')[1] for r in (H / 'key_v3.tsv').read_text(encoding='utf-8').splitlines()[1:]}


def rows(name):
    return [l.split('\t', 1) for l in (H / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def count(page):
    j = ''
    for a, t in rows('reading_v4.txt'):
        if not a.startswith(page): continue
        t = re.sub(r'\{[^}]*\}', ' ', t).rstrip()
        j = j[:-1] + t if j.endswith('-') else j + ' ' + t
    w = [x for x in j.split() if x != '-']
    return sum('[' not in x for x in w), len(w)


if __name__ == '__main__':
    s = '# key_v3.tsv applied to transcription_v4.txt: first values only, nothing corrected. { } = in clear; ? = a blot.\n'
    s += ''.join(a + '\t' + ''.join(x if x[0] == '{' else K.get(x, x) for x in re.findall(r'\{[^}]*\}|.', t)) + '\n' for a, t in rows('transcription_v4.txt'))
    f = H / 'decryption_v4.txt'
    if '--check' in sys.argv:
        same = f.read_text(encoding='utf-8') == s; print('same' if same else 'DIFFERS')
        if not same: sys.exit(1)
    else: f.write_text(s, encoding='utf-8', newline='\n')
    A = [count('299r'), count('299v')]
    for p, (a, b) in zip(('f. 299r', 'f. 299v', 'both'), A + [(A[0][0] + A[1][0], A[0][1] + A[1][1])]): print(f'{p}: {a} of {b} words ({100 * a / b:.1f}%), {b - a} holes')

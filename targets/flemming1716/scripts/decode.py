"""Apply the key (key/key_v3.tsv; key_v4.tsv with --v4, key_v5.tsv with --v5, key_v2.tsv with --v2, key_v1.tsv with --v1) to a settled transcription, unedited.

Usage: python scripts/decode.py transcription/<id>_settled.tsv [...]   (run from targets/flemming1716/)
       python scripts/decode.py --all     (writes decryption/<id>.txt for every settled file)

Output, one line per cipher run:  run | frame page | clear words before the run | decryption
In the decryption: letters as the key gives them; nulls (1-10) give nothing; a code in the key is <name>;
a number not in the key is [n]; a group the two transcriptions did not settle is [?a|b] (left unread), unless every
shape on its list has the same value in the key, which then stands whichever it is (since 1 Jan 2027).
Nothing is corrected. Key v1 is the one tested on 5 Dec 2026 (verification/r1_2026-12-05), with the code 196
labelled as the 1925 slip has it (the frozen copy wrote 156; codes are not scored, so no score changes). Key v2
(19 Dec 2026) adds x/y/z (96-106, 127-130), the null rule for groups of 500 and above, and seven codes with a
contemporary clear witness; it passed its own frozen held-out test on 26 Dec 2026 (verification/holdout_v2). Key v3
(26 Dec 2026) is key v2 with 11 a null, 19 b and 92 w, tested on the letter of 11 Sept 1716 (NOTES, Key v3). Key v4
(1 Jan 2027) is key v3 with 48 k, 93-95 w and nine codes with a witness of 1716; key v5 (2 Jan 2027) adds seventeen more such codes. The readings are made and counted with key v3.
"""
import csv, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


KEY = HERE / 'key' / ('key_v5.tsv' if '--v5' in sys.argv else 'key_v4.tsv' if '--v4' in sys.argv else 'key_v1.tsv' if '--v1' in sys.argv else 'key_v2.tsv' if '--v2' in sys.argv else 'key_v3.tsv')


# settled transcriptions kept in the folders of their first publication, read with key v3 in reading/
ELSEWHERE = []  # until 1 Jan 2027 the eight August papers were read from their own folders; since the third copy they stand in transcription/


class Key(dict):
    """number -> (kind, value); a row 'a-b' covers every number from a to b (the v2 null rule)."""
    def __init__(self):
        super().__init__()
        self.ranges = []

    def __contains__(self, n):
        return dict.__contains__(self, n) or any(a <= n <= b for a, b, _ in self.ranges)

    def __getitem__(self, n):
        if dict.__contains__(self, n):
            return dict.__getitem__(self, n)
        for a, b, v in self.ranges:
            if a <= n <= b:
                return v
        raise KeyError(n)


def load_key(path=None):
    key = Key()
    with open(path or KEY, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if '-' in r['number']:
                a, b = r['number'].split('-')
                key.ranges.append((int(a), int(b), (r['kind'], r['value'])))
            else:
                key[int(r['number'])] = (r['kind'], r['value'])
    return key


def tokens(s):
    for t in re.findall(r'\{[^}]*\}|\S+', s):
        if t.startswith('{'):
            yield ('DOUBT', t[1:-1])
            continue
        t = re.sub(r'\?.*', '', t)
        yield ('N', int(t)) if t.isdigit() else ('X', t)


def decode_runs(path, key):
    out = []
    with open(path, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            text = ''
            for k, v in tokens(r['numbers']):
                if k == 'DOUBT':
                    # every shape the image allows has the same value: the key gives it whichever it is
                    alt = {key[int(a)] for a in v.split('|') if a.isdigit() and int(a) in key}
                    if len(alt) == 1 and all(a.isdigit() and int(a) in key for a in v.split('|')):
                        kind, val = alt.pop()
                        text += '<%s>' % val if kind == 'code' else val
                    else:
                        text += '[?%s]' % v
                elif k == 'X':
                    text += '[%s]' % v
                elif v in key:
                    kind, val = key[v]
                    text += '<%s>' % val if kind == 'code' else val
                else:
                    text += '[%d]' % v
            out.append((r['run_no'], r['frame'], r['page'], r['anchor_words'], text))
    return out


def write(path, key):
    doc = Path(path).name.replace('_settled.tsv', '')
    rel = Path(path).relative_to(HERE).as_posix() if Path(path).is_absolute() else Path(path).as_posix()
    lines = ['# Decryption of %s with key/%s, unedited (scripts/decode.py)' % (rel, KEY.name)]
    for rn, fr, pg, anc, text in decode_runs(path, key):
        lines.append('%s | %s %s | %s | %s' % (rn, fr, pg, anc, text))
    p = HERE / 'decryption' / (doc + '.txt')
    p.write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
    return p


if __name__ == '__main__':
    key = load_key()
    args = [a for a in sys.argv[1:] if a not in ('--v1', '--v2', '--v4')]
    if args == ['--all']:
        for t in sorted((HERE / 'transcription').glob('*_settled.tsv')) + [HERE / d for d in ELSEWHERE]:
            print(write(t, key).relative_to(HERE).as_posix())
    else:
        for t in args:
            for row in decode_runs(t, key):
                print(' | '.join(row))

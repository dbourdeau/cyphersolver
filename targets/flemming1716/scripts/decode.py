"""Apply key/key_v1.tsv to a settled transcription, unedited.

Usage: python scripts/decode.py transcription/<id>_settled.tsv [...]   (run from targets/flemming1716/)
       python scripts/decode.py --all     (writes decryption/<id>.txt for every settled file)

Output, one line per cipher run:  run | frame page | clear words before the run | decryption
In the decryption: letters as the key gives them; nulls (1-10) give nothing; a code in the key is <name>;
a number not in the key is [n]; a group the two transcriptions did not settle is [?a|b] (left unread).
Nothing is corrected. The key is the one tested on 5 Dec 2026 (verification/r1_2026-12-05), with the code 196
labelled as the 1925 slip has it (the frozen copy wrote 156; codes are not scored, so no score changes).
"""
import csv, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def load_key(path=HERE / 'key' / 'key_v1.tsv'):
    key = {}
    with open(path, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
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
    lines = ['# Decryption of transcription/%s with key/key_v1.tsv, unedited (scripts/decode.py)' % Path(path).name]
    for rn, fr, pg, anc, text in decode_runs(path, key):
        lines.append('%s | %s %s | %s | %s' % (rn, fr, pg, anc, text))
    p = HERE / 'decryption' / (doc + '.txt')
    p.write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
    return p


if __name__ == '__main__':
    key = load_key()
    if sys.argv[1:] == ['--all']:
        for t in sorted((HERE / 'transcription').glob('*_settled.tsv')):
            print(write(t, key).relative_to(HERE).as_posix())
    else:
        for t in sys.argv[1:]:
            for row in decode_runs(t, key):
                print(' | '.join(row))

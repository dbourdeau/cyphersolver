"""Rebuild the automatic key from S01–S18 and apply the recorded editorial decisions."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json
import subprocess

import numpy as np

HERE = Path(__file__).resolve().parent
ALPHABET = 'абвгдежзиклмнопрстуфхцчшщыьэюя'
# Explicit manual changes. See NOTES for their evidence and limitations.
EDITS = {'24':'р', '25':'п', '49':'ш', '41':'ш', '27':'х', '23':'ы',
         '20':'щ', '17':'ю', '28':'ю', '07':'г', '56':'м', '69':'ь'}


def model(tmp):
    # Counts of contiguous sequences of length 1–4 in alphabet order, last index fastest.
    counts = np.frombuffer(gzip.decompress((HERE/'counts.u32.gz').read_bytes()), dtype='<u4')
    c1, c2, c3, c4 = np.split(counts, [30, 930, 27930])
    assert [a.sum() for a in (c1,c2,c3,c4)] == [932143,932142,932141,932140]
    ((c1 + 1.) / (c1.sum() + 30.)).astype(np.float32).tofile(tmp/'ref')
    p = c1.astype(np.float32)
    for n, (a, b, weight) in enumerate(zip([c1,c2,c3], [c2,c3,c4], [15.,.1,.5])):
        backoff = .5 if n == 0 else weight*p.reshape(1,-1,30)
        p = ((b.astype(np.float32).reshape(30,-1,30) + backoff) /
             (a.astype(np.float32).reshape(30,-1,1) + weight))
    np.log(np.clip(p, 1e-7, 1.)).astype(np.float32).tofile(tmp/'lm')


def solve(tmp):
    rows = []
    with (HERE/'transcription.txt').open(encoding='utf-8') as f:
        for line in f:
            if line.startswith('9589_s'):
                label, *row = line.split()
                assert label == f'9589_s{len(rows)+1:02}'
                rows.append(row)
                if len(rows) == 18:
                    break
    assert len(rows) == 18 and rows[2][-1] == '73734' and rows[3][0] == '4'
    rows[2][-1] += rows[3].pop(0)
    codes = []
    for row in rows:
        for g in row:
            for h in ([g[:3], g[3:]] if len(g) == 6 and g.isdigit() else ['000']):
                if h != '000':
                    codes.append(h[:2])
                elif codes and codes[-1] is not None:
                    codes.append(None)
    cnt = Counter(p for p in codes if p)
    assert len(cnt) == 48 and sum(cnt.values()) == 304
    syms = [p for p, n in cnt.most_common()]
    seq = [syms.index(p) if p else -1 for p in codes]
    (tmp/'seq').write_text(f'{len(syms)} {len(seq)}\n'+' '.join(map(str,seq))+'\n', encoding='utf-8')
    subprocess.run(['cc','-O3',HERE/'anneal.c','-lm','-o',tmp/'fit'], check=True)
    header, values = subprocess.check_output([tmp/'fit', tmp/'lm', tmp/'ref', tmp/'seq',
        '300','250000','350','3','20261213'], text=True).splitlines()
    auto = {p:ALPHABET[int(v)] for p,v in zip(syms,values.split(),strict=True)}
    assert EDITS.keys() <= auto.keys()
    return dict(target='9589', train_strips='9589_s01..9589_s18 (304 triplets)',
                heldout_strips='9589_s19..9589_s27 (UNTOUCHED when frozen)', sa_header=header,
                key_auto_sa=dict(sorted(auto.items())),
                key_train_curated=dict(sorted((auto | EDITS).items())), train_only_edits=EDITS)


if __name__ == '__main__':
    with TemporaryDirectory() as d:
        model(Path(d))
        fresh = json.dumps(solve(Path(d)), ensure_ascii=False, indent=2)+'\n'
    print(sha256(fresh.encode()).hexdigest())
    assert fresh == (HERE/'key.json').read_text(encoding='utf-8')
    print('Reproduced both keys and the complete seal.')

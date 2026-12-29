"""Word and letter statistics from a CoMMA JSON-L file.
usage: python -X utf8 build_vocab.py parts.jsonl outdir [processes]
Writes df.npy (manuscripts per hashed word), lp.npy (letter model) and docs.tsv (one row per manuscript: byte offset, length,
shelfmark, dates, language, pages, lines, tokens, manifest)."""
import sys, os, json, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core


def work(a):
    path, lo, hi, k, outd = a
    df = np.zeros(2 * core.H, np.uint16); last = np.full(2 * core.H, -1, np.int32); tri = np.zeros(25 ** 3, np.int64)
    rows = []; doc = 0
    with open(path, 'rb') as f:
        if lo:
            f.seek(lo - 1); f.readline()
        while f.tell() < hi:
            o = f.tell(); b = f.readline()
            if not b.endswith(b'\n') and k != 'last':
                break
            try:
                j = json.loads(b)
            except ValueError:
                continue
            t = (j.get('text') or '') + '\n' + (j.get('margins') or '')
            core.add_doc(core.enc(t), doc, last, df, tri); doc += 1
            rows.append((o, len(b), j.get('shelfmark'), j.get('notBefore'), j.get('notAfter'), j.get('language_categorized'),
                         j.get('pages'), j.get('lines'), j.get('tokens'), j.get('iiif_manifest')))
    np.save(os.path.join(outd, 'df_%d.npy' % lo), df)
    return lo, tri, rows


if __name__ == '__main__':
    path, outd = sys.argv[1:3]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    os.makedirs(outd, exist_ok=True); t0 = time.time()
    size = os.path.getsize(path); cut = [size * i // n for i in range(n + 1)]
    with Pool(n) as p:
        R = p.map(work, [(path, cut[i], cut[i + 1], i, outd) for i in range(n)])
    df = np.zeros(2 * core.H, np.uint32); tri = np.zeros(25 ** 3, np.int64); rows = []
    for lo, t, r in R:
        q = os.path.join(outd, 'df_%d.npy' % lo); df += np.load(q); os.remove(q); tri += t; rows += r
    np.save(os.path.join(outd, 'df.npy'), df); np.save(os.path.join(outd, 'lp.npy'), core.logprob(tri))
    with open(os.path.join(outd, 'docs.tsv'), 'w', encoding='utf8') as f:
        for r in sorted(rows):
            f.write('\t'.join(str(v).replace('\t', ' ').replace('\n', ' ') for v in r) + '\n')
    print(len(rows), 'manuscripts', int(sum(r[8] or 0 for r in rows)), 'tokens; buckets used', int((df[:core.H] > 0).sum()),
          'words in 40+ manuscripts', int((df[:core.H] >= 40).sum()), round(time.time() - t0), 's')

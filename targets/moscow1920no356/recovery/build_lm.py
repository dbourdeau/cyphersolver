"""Build the Russian-in-Latin quadgram table used by the SALAMBO solver.

Corpus (both frozen, both local):
  * DVP SSSR vol. III (1920-21), text layer of sources/raw/record_fixes_B_2026-12-18/dvp_ussr_v3/dvp-ussr-v3.pdf
    extracted to lm/dvp3.txt by lm/pdftext.swift. Pages >= HOLDOUT_PAGE are held out for plants.
  * the frozen Russian Wikipedia sample of targets/stomoniakov1921/ru_wiki_corpus.txt.gz
    (local copy output/cotta_ship_2026-12-20/wt/targets/stomoniakov1921/).
Transliteration follows the Polish copies of SALAMBO decrypts (H=x, C=ts, CH, SH, SC=shch, J=zh, Q=soft sign,
Y=y, IA, IU); a share of full stops becomes STOP, as in the read telegrams.

Output: lm.bin, float32 array 27^4 indexed [a][b][c][d] (26 = masked or unknown):
  log P(d | longest clean context among a,b,c) - log P(d); 0 when d is masked.
"""
import gzip, hashlib, random, re, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
HOLDOUT_PAGE = 600
TR = {'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'e','ж':'j','з':'z','и':'i','й':'i','к':'k','л':'l',
      'м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'h','ц':'c','ч':'ch',
      'ш':'sh','щ':'sc','ъ':'','ы':'y','ь':'q','э':'e','ю':'iu','я':'ia','і':'i','ѣ':'e','ѳ':'f'}

def translit(txt, seed):
    rng = random.Random(seed)
    out = []
    for ch in txt.lower():
        if ch in TR:
            out.append(TR[ch])
        elif ch == '.':
            if rng.random() < 0.30:
                out.append('stop')
    return ''.join(out)

def dvp_pages():
    raw = (HERE / 'dvp3.txt').read_text(encoding='utf-8')
    pages = {}
    for chunk in raw.split('\n=== ')[1:]:
        num, _, body = chunk.partition('\n')
        body = re.sub(r'-\n', '', body)
        pages[int(num)] = body
    return pages

def corpus(split):
    pages = dvp_pages()
    sel = [pages[p] for p in sorted(pages) if (p < HOLDOUT_PAGE) == (split == 'train')]
    text = '\n'.join(sel)
    if split == 'train':
        wiki = Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parents[1] /
                    'cotta_ship_2026-12-20/wt/targets/stomoniakov1921/ru_wiki_corpus.txt.gz')
        text += '\n' + gzip.open(wiki, 'rt', encoding='utf-8').read()
    # translit paragraph by paragraph; non-letters other than '.' vanish
    return translit(text, 1920)

def build():
    t = corpus('train')
    a = np.frombuffer(t.encode('ascii'), dtype=np.uint8).astype(np.int64) - 97
    assert a.min() >= 0 and a.max() < 26
    c4 = np.zeros((26,) * 4); np.add.at(c4, (a[:-3], a[1:-2], a[2:-1], a[3:]), 1)
    c3 = c4.sum(0); c2 = c3.sum(0); c1 = c2.sum(0)
    p1 = (c1 + 1) / (c1 + 1).sum()
    K = 4.0
    p2 = (c2 + K * p1[None, :]) / (c2.sum(1, keepdims=True) + K)
    p3 = (c3 + K * p2[None, :, :]) / (c3.sum(2, keepdims=True) + K)
    p4 = (c4 + K * p3[None, :, :, :]) / (c4.sum(3, keepdims=True) + K)
    T = np.zeros((27,) * 4, dtype=np.float64)
    l1 = np.log(p1)
    for A in range(27):
        for B in range(27):
            for C in range(27):
                if C == 26:
                    row = np.zeros(26)
                elif B == 26:
                    row = np.log(p2[C]) - l1
                elif A == 26:
                    row = np.log(p3[B, C]) - l1
                else:
                    row = np.log(p4[A, B, C]) - l1
                T[A, B, C, :26] = row
    T = T.astype(np.float32)
    T.tofile(HERE / 'lm.bin')
    h = hashlib.sha256((HERE / 'lm.bin').read_bytes()).hexdigest()
    (HERE / 'lm.sha256').write_text(f'{h}  lm.bin\n')
    print('train letters', len(t), 'lm sha256', h)
    # held-out text for plants
    ho = corpus('holdout')
    (HERE / 'holdout.txt').write_text(ho.upper() + '\n')
    print('holdout letters', len(ho))
    # per-letter score of held-out text, for calibration
    b = np.frombuffer(ho.encode('ascii'), dtype=np.uint8).astype(np.int64) - 97
    s = T[b[:-3], b[1:-2], b[2:-1], b[3:]].mean()
    print('held-out mean score per letter', round(float(s), 4))


def build_noisy(rate=0.13, name='lm_noisy.bin'):
    """Same corpus; the joint 4-gram is blurred by independent resampling of each site with probability `rate`
    (the 409 recovery model's device for Morse errors), then turned into the same conditional log-ratio table."""
    t = corpus('train')
    a = np.frombuffer(t.encode('ascii'), dtype=np.uint8).astype(np.int64) - 97
    c4 = np.zeros((26,) * 4); np.add.at(c4, (a[:-3], a[1:-2], a[2:-1], a[3:]), 1)
    p1 = c4.sum((0, 1, 2)) + 1; p1 = p1 / p1.sum()
    p4 = c4 + 0.02 * c4.sum() * np.einsum('i,j,k,l->ijkl', p1, p1, p1, p1)
    p4 = p4 / p4.sum()
    for j in range(4):
        shape = [1] * 4; shape[j] = 26
        p4 = (1 - rate) * p4 + rate * p4.sum(j, keepdims=True) * p1.reshape(shape)
    p3 = p4.sum(0); p2 = p3.sum(0); q1 = p2.sum(0)
    T = np.zeros((27,) * 4, dtype=np.float64)
    l1 = np.log(q1)
    c3 = p4 / p4.sum(3, keepdims=True); c2 = p3 / p3.sum(2, keepdims=True); cc = p2 / p2.sum(1, keepdims=True)
    for A in range(27):
        for B in range(27):
            for C in range(27):
                if C == 26:
                    row = np.zeros(26)
                elif B == 26:
                    row = np.log(cc[C]) - l1
                elif A == 26:
                    row = np.log(c2[B, C]) - l1
                else:
                    row = np.log(c3[A, B, C]) - l1
                T[A, B, C, :26] = row
    T.astype(np.float32).tofile(HERE / name)
    h = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
    with open(HERE / 'lm.sha256', 'a') as f:
        f.write(f'{h}  {name}\n')
    print(name, h)


if __name__ == '__main__':
    build()
    build_noisy()

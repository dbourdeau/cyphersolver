"""Render catalogue PDFs to grey page images. python render.py <pdf folder> <image folder> [first:last]"""
import glob, os, sys
from multiprocessing import Pool
import pymupdf

WIDTH = 2000


def one(a):
    pdf, out, pages = a
    d = pymupdf.open(pdf)
    bad = []
    for p in pages:
        f = os.path.join(out, f'{os.path.basename(pdf)[:-4]}_{p + 1:04d}.png')
        if not os.path.exists(f):
            z = WIDTH / d[p].rect.width
            try:
                d[p].get_pixmap(matrix=pymupdf.Matrix(z, z), colorspace=pymupdf.csGRAY).save(f + '.part', output='png')
                os.replace(f + '.part', f)
            except Exception as e:
                bad.append(f'{os.path.basename(f)}: {str(e)[:100]}')
    return bad


if __name__ == '__main__':
    src, out = sys.argv[1:3]
    lo, hi = map(int, sys.argv[3].split(':')) if len(sys.argv) > 3 else (1, 10 ** 6)
    os.makedirs(out, exist_ok=True)
    jobs = []
    for pdf in sorted(glob.glob(os.path.join(src, '*.pdf'))):
        pp = list(range(lo - 1, min(hi, len(pymupdf.open(pdf)))))
        jobs += [(pdf, out, pp[i:i + 20]) for i in range(0, len(pp), 20)]
    with Pool(6) as p:
        bad = [x for b in p.map(one, jobs, 1) for x in b]
    print(len(os.listdir(out)), 'images;', len(bad), 'failed (run again)', *bad[:10])

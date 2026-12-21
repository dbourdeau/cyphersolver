"""Reproducible word-level verification script for reyes1885 (the four 1885 codebook telegrams).

The Cervantes two-digit check moved to targets/cervantes1885/replay_cervantes.py on 21 Dec 2026 (one key, one entry).
"""
import pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import replay


def main():
    by_doc = {d: [0, 0] for d in replay.DOCS}
    for label, words in replay.mechanical():
        doc = label.rsplit('.L', 1)[0]
        for w in words:
            by_doc[doc][1] += 1
            if all(v is not None for _, v in w):
                by_doc[doc][0] += 1
    tot_r = tot_w = 0
    for doc in replay.DOCS:
        r, t = by_doc[doc]
        tot_r += r
        tot_w += t
        print(f"{doc}.txt (1885 key, word-level): read={r}/{t} ({r/t*100:.1f}%), holes={t-r}")
    print(f"TOTAL 1885 codebook (4 telegrams): read={tot_r}/{tot_w} ({tot_r/tot_w*100:.1f}%), holes={tot_w-tot_r}")


if __name__ == '__main__':
    main()

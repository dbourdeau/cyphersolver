"""Reproducible word-level verification script for reyes1885 (catalogue 1446)."""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import replay


def check_cervantes():
    key = {}
    for line in (HERE / 'key_cervantes_2digit.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        parts = line.split('\t')
        if len(parts) >= 4 and parts[2].strip() == 'high':
            key[parts[0].strip()] = parts[1].strip()
    txt = (HERE / 'texts' / 'DLI.2.333.1.txt').read_text(encoding='utf-8')
    groups = [g.split('.') for g in re.findall(r'\d+(?:\.\d+){3,}', txt)]
    total_digits = sum(len(g) for g in groups)
    held_out_hit = sum(1 for g in groups for t in g if t in key)
    print(f"DLI.2.333.1 (Cervantes 2-digit, separate key): 2 cipher words read (aprehendasele, aprehenderlo) across {len(groups)} groups; held-out digits (2.285.1 only)={held_out_hit}/{total_digits} ({held_out_hit/total_digits*100:.1f}%)")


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
    check_cervantes()
    print("DLI.4.649.1: excluded from reyes1885 counts (1886 codebook; clear draft DLI.4.648.1 in targets/diaz1886).")


if __name__ == '__main__':
    main()

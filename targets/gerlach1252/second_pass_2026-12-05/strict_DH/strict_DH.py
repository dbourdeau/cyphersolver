"""strict_DH.py: apply the strict rule (a word with a letter the hand left out is a hole) to the frozen
batch D and H second-pass counts. A disclosed rule application, not a re-measure: the frozen count tables are
read as they stand and the listed words are taken off their pages. Writes the arithmetic to stdout.
usage: python3 -I strict_DH.py <gsp folder> <cases tsv>"""
import sys, re, math, csv, os

gsp, cases_f = sys.argv[1], sys.argv[2]

def table(path):
    rows = {}
    for line in open(path, encoding='utf-8'):
        m = re.match(r'\| p\.(\w+) \| (\d+) \| (\d+) \| \d+ - \d+ = (\d+) \|', line)
        if m:
            rows[m.group(1)] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
    return rows

cases = list(csv.DictReader(open(cases_f, encoding='utf-8'), delimiter='\t'))
counts = {'D': os.path.join(gsp, 'D', 'count_D_pass2.md'), 'H': os.path.join(gsp, 'H', 'count_H_pass2.md')}
for b in ('D', 'H'):
    t = table(counts[b])
    W = sum(v[0] for v in t.values()); R = sum(v[2] for v in t.values())
    need = math.ceil(0.95 * W - 1e-9)
    print(f'## Batch {b}')
    print(f'frozen: words {" + ".join(str(v[0]) for v in t.values())} = {W}; read {" + ".join(str(v[2]) for v in t.values())} = {R}; '
          f'{R}/{W} = {R/W*100:.2f}%; need ceil(0.95 x {W}) = ceil({0.95*W:.2f}) = {need}; {"pass" if R >= need else "fail"} ({R-need:+d})')
    for tier, label in (('narrow', 'narrow set (the cross-batch audit\'s letter-left-out cases only)'), ('strict', 'strict set (every read word lacking a letter, this pass)')):
        sel = [c for c in cases if c['batch'] == b and (tier == 'strict' or c['tier'] == 'narrow')]
        n = len(sel); R2 = R - n
        print(f'{label}: {n} word(s): ' + ', '.join(f"{c['page_line']} '{c['form']}'" for c in sel))
        print(f'  {R} - {n} = {R2}/{W} = {R2/W*100:.2f}%; need {need}; {"pass" if R2 >= need else "fail"} ({R2-need:+d})')
        bypage = {}
        for c in sel:
            bypage.setdefault(c['page_line'].split('.')[0], []).append(c)
        passing = 0
        for p, (w, h, r) in t.items():
            k = len(bypage.get(p, [])); pn = math.ceil(0.95 * w - 1e-9); r2 = r - k
            if r2 >= pn: passing += 1
            if k:
                was = 'pass' if r >= pn else 'fail'
                print(f'  p.{p}: {r} - {k} = {r2}/{w} = {r2/w*100:.1f}%; need ceil(0.95 x {w}) = ceil({0.95*w:.2f}) = {pn}; '
                      f'frozen {was} ({r-pn:+d}) -> {"pass" if r2 >= pn else "fail"} ({r2-pn:+d})')
        print(f'  pages passing: {passing}/{len(t)} (frozen {sum(1 for (w,h,r) in t.values() if r >= math.ceil(0.95*w-1e-9))}/{len(t)})')
    print()

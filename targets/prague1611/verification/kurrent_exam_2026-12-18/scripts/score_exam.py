# Score one reader on the exam (frozen measures of EXAM_PLAN.md). kurrent_exam, Claude Opus 5.5, 18 Dec 2026.
# usage: python3 score_exam.py <EXAM_GT.tsv> <reader.json|reader.tsv> <label> [lines_dir]
# reader.json: {id: [[text, score], ...]} (top first) or {id: text}; reader.tsv: id<TAB>text
import sys, os, csv, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score as S

def load_reader(p):
    if p.endswith('.json'):
        d = json.load(open(p, encoding='utf-8'))
        return {k: (v[0][0] if isinstance(v, list) else v) for k, v in d.items()}
    out = {}
    for row in csv.reader(open(p, encoding='utf-8'), delimiter='\t'):
        if row and row[0].startswith('E') and len(row) > 1:
            out[row[0].strip()] = row[1]
    return out

def tol_ok(forms, hyp):
    h = S.fold_word(hyp)
    for f in forms:
        n = len(f); d = S.lev(f, h)
        if (n <= 3 and d == 0) or (4 <= n <= 6 and d <= 1) or (n >= 7 and d <= 2):
            return True
    return False

def line_stats(png):
    import numpy as np
    from PIL import Image
    g = np.asarray(Image.open(png).convert('L')).astype(float)
    paper = np.median(g)
    ink = g < paper - 45
    rows = ink.sum(1)
    core = rows > 0.5 * rows.max()          # dense ink band = body of the letters
    height = int(core.sum())
    contrast = float(paper - np.percentile(g, 5))
    return height, contrast

def main(gtp, rp, label, lines_dir=None):
    gt = {r['id']: r for r in csv.DictReader(open(gtp, encoding='utf-8'), delimiter='\t')}
    rd = load_reader(rp)
    ids = [k for k in gt if k in rd]
    E = L = 0; W = []
    per = []
    for k in ids:
        r = S.score_line(gt[k]['text'], rd[k])
        E += r['edits']; L += r['len']
        n = int(k[1:]); fold = (n - 1) % 4
        st = line_stats(os.path.join(lines_dir, k + '.png')) if lines_dir else (None, None)
        for disp, forms, h, ok in r['words']:
            W.append(dict(id=k, fold=fold, gt=disp, hyp=h, ok=ok, short=S.is_short(forms), tol=tol_ok(forms, h),
                          height=st[0], contrast=st[1]))
        per.append((k, fold, r['edits'], r['len'], sum(w[3] for w in r['words']), len(r['words']), st, rd[k]))
    def acc(ws): return (sum(w['ok'] for w in ws) / len(ws), len(ws)) if ws else (float('nan'), 0)
    out = {'reader': label, 'lines': len(ids), 'CER': E / L, 'word_acc': acc(W), 'short_acc': acc([w for w in W if w['short']]),
           'tol_acc': (sum(w['tol'] for w in W) / len(W), len(W)),
           'by_fold': {f: {'CER': sum(p[2] for p in per if p[1] == f) / max(1, sum(p[3] for p in per if p[1] == f)),
                           'word_acc': acc([w for w in W if w['fold'] == f])} for f in range(4)}}
    if lines_dir:
        import statistics as st_
        hs = sorted(set(w['height'] for w in W)); cs = sorted(set(w['contrast'] for w in W))
        hm = st_.median([p[6][0] for p in per]); cm = st_.median([p[6][1] for p in per])
        out['by_size'] = {'height_below_median(%d px)' % hm: acc([w for w in W if w['height'] < hm]),
                          'height_at_or_above': acc([w for w in W if w['height'] >= hm]),
                          'contrast_below_median(%.0f)' % cm: acc([w for w in W if w['contrast'] < cm]),
                          'contrast_at_or_above': acc([w for w in W if w['contrast'] >= cm])}
    out['pass'] = out['word_acc'][0] >= 0.90 and out['short_acc'][0] >= 0.90 and out['CER'] <= 0.08
    return out, per, W

if __name__ == '__main__':
    out, per, W = main(*sys.argv[1:5])
    base = os.path.splitext(sys.argv[2])[0]
    with open(base + '_lines.tsv', 'w', encoding='utf-8') as f:
        f.write('id\tfold\tedits\tlen\twords_right\twords\tletter_height_px\tink_contrast\treader_text\n')
        for p in per:
            f.write('\t'.join(str(x) for x in (p[0], p[1], p[2], p[3], p[4], p[5], p[6][0], p[6][1] and round(p[6][1]), p[7])) + '\n')
    with open(base + '_words.tsv', 'w', encoding='utf-8') as f:
        f.write('id\tfold\tgt\treader\tright\tshort\twithin_tolerance\n')
        for w in W:
            f.write('\t'.join(str(w[k]) for k in ('id', 'fold', 'gt', 'hyp', 'ok', 'short', 'tol')) + '\n')
    print(json.dumps(out, indent=1, ensure_ascii=False))

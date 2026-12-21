# Reproduces every figure of the Kurrent reader exam quoted in NOTES.md and profile.json from the files in this folder
# (no images and no model needed). AI agent of ours (Claude Opus 5.5), 18 Dec 2026.
# Run from this folder: python3 summarise.py
# 1. Rescores readers (a), (b), (c) from their raw outputs with the frozen scripts/score_exam.py and checks the result
#    against the score files written at the time.
# 2. Word accuracy below and above the median letter height and ink contrast (per line, from results/*_lines.tsv).
# 3. Short words by length; words missed by all three readers; places where two or three readers agree with each
#    other against the ground truth.
import csv, json, os, sys, statistics
sys.path.insert(0, 'scripts')
import score as S
import score_exam as X

GT = 'exam/EXAM_GT.tsv'
READERS = [('a', 'model as downloaded', 'results/reader_a_zeroshot.json', 'results/reader_a_score.json', 'results/reader_a_zeroshot'),
           ('b', 'model fine-tuned per fold', 'results/reader_b_finetuned.json', 'results/reader_b_score.json', 'results/reader_b_finetuned'),
           ('c', 'blind AI readers', 'results/reader_c_helpers.tsv', 'results/reader_c_score.json', 'results/reader_c_helpers')]
MARK = dict(word=0.90, short=0.90, cer=0.08)

words = {}
print('reader\tCER\twords\tshort words (2-6)\twithin tolerance\tpass\tsame as score file')
for k, name, raw, scorefile, base in READERS:
    out, per, W = X.main(GT, raw, name)
    old = json.load(open(scorefile, encoding='utf-8'))
    same = (abs(out['CER'] - old['CER']) < 1e-12 and abs(out['word_acc'][0] - old['word_acc'][0]) < 1e-12
            and abs(out['short_acc'][0] - old['short_acc'][0]) < 1e-12)
    ok = out['word_acc'][0] >= MARK['word'] and out['short_acc'][0] >= MARK['short'] and out['CER'] <= MARK['cer']
    print(f"{k} ({name})\t{out['CER']:.3f}\t{out['word_acc'][0]:.3f} of {out['word_acc'][1]}\t"
          f"{out['short_acc'][0]:.3f} of {out['short_acc'][1]}\t{out['tol_acc'][0]:.3f}\t{'pass' if ok else 'FAIL'}\t{same}")
    words[k] = W
    # size and ink, from the per-line measures written at the time with the line images
    lines = {r['id']: r for r in csv.DictReader(open(base + '_lines.tsv', encoding='utf-8'), delimiter='\t')}
    hm = statistics.median(float(r['letter_height_px']) for r in lines.values())
    cm = statistics.median(float(r['ink_contrast']) for r in lines.values())
    def acc(ws): return f"{sum(w['ok'] for w in ws) / len(ws):.2f} ({len(ws)})"
    hi = lambda w: float(lines[w['id']]['letter_height_px'])
    ci = lambda w: float(lines[w['id']]['ink_contrast'])
    print(f"   letter height below / at or above the median ({hm:.0f} px): {acc([w for w in W if hi(w) < hm])} / "
          f"{acc([w for w in W if hi(w) >= hm])}; ink contrast below / at or above the median ({cm:.0f}): "
          f"{acc([w for w in W if ci(w) < cm])} / {acc([w for w in W if ci(w) >= cm])}")
    short23 = [w for w in W if w['short'] and len(S.fold_word(w['gt'].replace('(', '').replace(')', ''))) <= 3]
    short46 = [w for w in W if w['short'] and len(S.fold_word(w['gt'].replace('(', '').replace(')', ''))) >= 4]
    long7 = [w for w in W if not w['short'] and len(S.fold_word(w['gt'].replace('(', '').replace(')', ''))) >= 7]
    print(f"   words of 2-3 letters {acc(short23)}; 4-6 letters {acc(short46)}; 7 or more {acc(long7)}")

# words missed by all three; where readers agree with each other against the ground truth
n = len(words['a'])
assert all(len(words[k]) == n for k in 'bc')
missed = [i for i in range(n) if not any(words[k][i]['ok'] for k in 'abc')]
agree = []
for i in missed:
    f = [S.fold_word(words[k][i]['hyp']) for k in 'abc']
    f = [x for x in f if x]
    if any(f.count(x) >= 2 for x in f):
        agree.append(i)
print(f"\nscored words {n}; missed by all three readers {len(missed)}; of these, two or three readers agree with each "
      f"other against the ground truth at {len(agree)}:")
for i in agree:
    w = words['a'][i]
    print(f"   {w['id']}\t{w['gt']}\t" + ' / '.join(words[k][i]['hyp'] or '-' for k in 'abc'))
best = max(sum(w['ok'] for w in words[k]) for k in 'abc')
bestk = max('abc', key=lambda k: sum(w['ok'] for w in words[k]))
lift = sum(1 for i in agree if S.fold_word(words[bestk][i]['hyp']) and
           sum(S.fold_word(words[k][i]['hyp']) == S.fold_word(words[bestk][i]['hyp']) for k in 'abc') >= 2)
print(f"best reader ({bestk}) {best}/{n} = {best / n:.3f}; crediting it every one of these places where it is in the "
      f"agreeing pair: {(best + lift) / n:.3f}; crediting all {len(agree)}: {(best + len(agree)) / n:.3f}")

# fine-tuning (reader b): training loss against the held-out diagnostic logged after epochs 4 and 8
for k in range(4):
    log = json.load(open(f'results/b/trainlog_fold{k}.json'))
    diag = [e['heldout_cer_diagnostic'] for e in log if 'heldout_cer_diagnostic' in e]
    print(f"fold {k}: training loss {log[0]['train_loss']} -> {log[-1]['train_loss']} over {len(log)} epochs; "
          f"held-out character error after epochs 4 and 8: {diag}")

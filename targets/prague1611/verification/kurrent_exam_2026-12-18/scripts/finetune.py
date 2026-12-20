# Reader (b): the Bern model fine-tuned on the training lines of one fold (recipe fixed in EXAM_PLAN.md).
# kurrent_exam, Claude Opus 5.5, 18 Dec 2026.
# usage: python -I finetune.py <EXAM_GT.tsv> <lines_dir> <fold 0-3 | all> <out_dir> [read_dir_for_all]
import sys, os, csv, json, random, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
from PIL import Image, ImageEnhance, ImageFilter
import trocr_common as T
import score as S

SEED, LR, WD, BATCH, EPOCHS, WARM = 1611, 3e-5, 0.01, 4, 12, 0.10
gtp, lines_dir, fold, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
random.seed(SEED); np.random.seed(SEED); torch.manual_seed(SEED)

rows = list(csv.DictReader(open(gtp, encoding='utf-8'), delimiter='\t'))
def fold_of(k): return (int(k[1:]) - 1) % 4
if fold == 'all':
    train = [r for r in rows if r['id'] != 'E35']; test = []
else:
    f = int(fold)
    train = [r for r in rows if fold_of(r['id']) != f and r['id'] != 'E35']
    test = [r for r in rows if fold_of(r['id']) == f]
label = lambda t: ' '.join(t.replace('(', '').replace(')', '').split())

proc, model, dev = T.load()
try:
    frac = 5.5e9 / torch.mps.recommended_max_memory()
    torch.mps.set_per_process_memory_fraction(min(frac, 1.0))
except Exception as e:
    print('no mps memory cap:', e)
for n, p in model.named_parameters():
    p.requires_grad = n.startswith('encoder.') or ('encoder_attn' in n)
params = [p for p in model.parameters() if p.requires_grad]
print('trainable M', round(sum(p.numel() for p in params) / 1e6, 1), 'train', len(train), 'test', len(test), flush=True)
opt = torch.optim.AdamW(params, lr=LR, weight_decay=WD)
steps = EPOCHS * math.ceil(len(train) / BATCH)
sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min((s + 1) / max(1, WARM * steps), max(0.0, (steps - s) / max(1, steps * (1 - WARM)))))

imgs = {r['id']: Image.open(os.path.join(lines_dir, r['id'] + '.png')).convert('RGB') for r in rows}

def augment(im):
    w, h = im.size
    paper = tuple(int(v) for v in np.median(np.asarray(im).reshape(-1, 3), axis=0))
    s = random.uniform(0.92, 1.08)
    im = im.resize((w, max(8, int(h * s))), Image.BICUBIC)
    im = im.rotate(random.uniform(-1.5, 1.5), resample=Image.BICUBIC, expand=False, fillcolor=paper)
    dx, dy = random.randint(-10, 10), random.randint(-10, 10)
    canvas = Image.new('RGB', im.size, paper); canvas.paste(im, (dx, dy)); im = canvas
    im = ImageEnhance.Brightness(im).enhance(random.uniform(0.85, 1.15))
    im = ImageEnhance.Contrast(im).enhance(random.uniform(0.85, 1.15))
    if random.random() < 0.3:
        im = im.filter(ImageFilter.GaussianBlur(random.uniform(0, 0.8)))
    return im

def held_out_cer(num_beams=4):
    model.eval(); E = L = 0
    for r in test:
        t = T.read_lines(proc, model, dev, [imgs[r['id']]], num_beams=num_beams, n_return=1)[0][0][0]
        e, l = S.cer(r['text'], t); E += e; L += l
    model.train(); return E / max(1, L)

log = []
model.train(); step = 0; t0 = time.time()
for ep in range(1, EPOCHS + 1):
    order = train[:]; random.shuffle(order); tot = 0.0
    for b in range(0, len(order), BATCH):
        batch = order[b:b + BATCH]
        # memory: micro-batches of 1 with gradients accumulated over the batch of 4 (same effective batch)
        for r in batch:
            pv = proc(images=[augment(imgs[r['id']])], return_tensors='pt').pixel_values.to(dev)
            lab = proc.tokenizer([label(r['text'])], return_tensors='pt').input_ids
            loss = model(pixel_values=pv, labels=lab.to(dev)).loss
            (loss / len(batch)).backward(); tot += loss.item()
        torch.nn.utils.clip_grad_norm_(params, 1.0)
        opt.step(); sched.step(); opt.zero_grad(set_to_none=True); step += 1
    entry = {'epoch': ep, 'train_loss': round(tot / len(order), 4), 'min': round((time.time() - t0) / 60, 1), **T.mem_report()}
    if test and ep in (4, 8):
        entry['heldout_cer_diagnostic'] = round(held_out_cer(), 4)
    log.append(entry); print(entry, flush=True)

model.eval()
if test:
    res = {r['id']: T.read_lines(proc, model, dev, [imgs[r['id']]])[0] for r in test}
    json.dump(res, open(os.path.join(out, f'reader_b_fold{fold}.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(log, open(os.path.join(out, f'trainlog_fold{fold}.json'), 'w'), indent=1)
if fold == 'all':
    model.save_pretrained(os.path.join(out, 'model_all'), safe_serialization=True)
    proc.save_pretrained(os.path.join(out, 'model_all'))
print('done', T.mem_report())

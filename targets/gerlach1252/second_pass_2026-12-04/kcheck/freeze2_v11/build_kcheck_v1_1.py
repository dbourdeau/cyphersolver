# build_kcheck.py v1.1 4Dec2026 (v1.1: neutral judge folder names sj_a, sj_b, sj_c; nothing else changed): neutral ids, sealed id map, box table, reference sheet and the three judge folders
# (PREREG_KCHECK v1.0 sections 3-4). usage: python3 -I build_kcheck.py <cutdir> <freeze2dir> <sealeddir> <judge_root>
import sys, os, csv, random, shutil
from PIL import Image, ImageDraw, ImageFont
cut, fz, sealed, jroot = sys.argv[1:5]
for d in (fz, sealed): os.makedirs(d, exist_ok=True)
R = list(csv.DictReader(open(f'{cut}/cutlog.tsv'), delimiter='\t'))
judged = [r for r in R if r['role'] in ('disputed', 'control')]
refs = [r for r in R if r['role'] == 'reference']
assert len(judged) == 63 and len(refs) == 33
ids = random.Random(20261204 + 7).sample(range(100, 1000), 63)
# words the disputed signs rest on (PREREG section 5); None = the word is a hole for another sign
WORD = {('171', 'L02'): 'W01 171 wegck', ('171', 'L05'): 'W02 171 kommen', ('171', 'L06'): 'W03 171 kreftigsten',
        ('171', 'L10'): 'W04 171 keine', ('171', 'L23'): 'W05 171 kolben', ('173', 'L02'): 'W06 173 wegck',
        ('173', 'L08'): 'W07 173 keine', ('173', 'L13'): 'W08 173 kolben', ('173', 'L21'): 'W09 173 truckenen',
        ('175', 'L03', '6'): 'W10 175 kan', ('175', 'L03', '16'): 'W11 175 kranckheiten', ('175', 'L04'): 'W11 175 kranckheiten',
        ('175', 'L05'): 'W12 175 schlagck', ('175', 'L20'): 'W13 175 klein', ('174a', 'L05'): 'W14 174a koll',
        ('175b', 'L12'): 'W15 175b bekomet', ('175b', 'L23'): None, ('176', 'L10'): 'W16 176 klein', ('177', 'L16'): None,
        ('178', 'L02'): 'W17 178 klenen', ('178', 'L07'): 'W18 178 dick'}
def iiif(r):
    return f"https://iiif.wellcomecollection.org/image/b19695561_{r['scan']}.jp2/{r['x']},{r['y']},{r['w']},{r['h']}/full/0/default.jpg"
with open(f'{sealed}/IDMAP_KCHECK_v1.0_4Dec2026.tsv', 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['id', 'row', 'role', 'true_letter', 'page', 'line', 'tok_index', 'label', 'word', 'word_key'])
    for i, r in zip(ids, judged):
        wk = ''
        if r['role'] == 'disputed':
            wk = WORD.get((r['page'], r['line'], r['tok_index']), WORD.get((r['page'], r['line']), 'MISSING')) or 'hole'
            assert wk != 'MISSING', r
        w.writerow([f'X{i}', r['row'], r['role'], r['true_letter'], r['page'], r['line'], r['tok_index'], r['label'], r['word'], wk])
with open(f'{fz}/BOXES_KCHECK_v1.0_4Dec2026.tsv', 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['item', 'scan', 'x', 'y', 'w', 'h', 'ink_x', 'ink_y', 'ink_w', 'ink_h', 'pitch', 'iiif_region_url'])
    for i, r in zip(ids, judged):
        w.writerow([f'X{i}'] + [r[k] for k in ('scan', 'x', 'y', 'w', 'h', 'ink_x', 'ink_y', 'ink_w', 'ink_h', 'pitch')] + [iiif(r)])
    for n, r in enumerate(refs):
        w.writerow([f"REF-{r['true_letter']}-{r['label']}-{r['page']}{r['line']}"] +
                   [r[k] for k in ('scan', 'x', 'y', 'w', 'h', 'ink_x', 'ink_y', 'ink_w', 'ink_h', 'pitch')] + [iiif(r)])
# reference sheet: one row per letter, exemplars side by side, letter label only
order = ['k', 'g', 'o', 'l', 'h', 'd']
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 64)
except Exception:
    font = ImageFont.load_default()
T, PAD, LAB = 200, 12, 110
sheet = Image.new('L', (LAB + 6 * (T + PAD) + PAD, len(order) * (T + PAD) + PAD), 255)
dr = ImageDraw.Draw(sheet)
for k, L in enumerate(order):
    y = PAD + k * (T + PAD)
    dr.text((25, y + 60), L, fill=0, font=font)
    ex = [r for r in refs if r['true_letter'] == L]
    for j, r in enumerate(ex):
        im = Image.open(f"{cut}/row{int(r['row']):03d}.jpg").resize((T, T), Image.LANCZOS)
        sheet.paste(im, (LAB + PAD + j * (T + PAD), y))
    dr.line((0, y + T + PAD // 2, sheet.width, y + T + PAD // 2), fill=160)
sheet.save(f'{fz}/REFERENCE.jpg', quality=92)
# judge prompt (verbatim from PREREG section 4)
PROMPT = open(f'{fz}/JUDGE_PROMPT_v1.0.txt').read()
for j, nm in ((1, 'sj_a'), (2, 'sj_b'), (3, 'sj_c')):
    J = f'{jroot}/{nm}'
    if os.path.exists(J): shutil.rmtree(J)
    os.makedirs(f'{J}/crops')
    shutil.copy(f'{fz}/REFERENCE.jpg', f'{J}/REFERENCE.jpg')
    for i, r in zip(ids, judged):
        shutil.copy(f"{cut}/row{int(r['row']):03d}.jpg", f'{J}/crops/X{i}.jpg')
    o = [f'X{i}' for i in ids]
    random.Random(20261204 + 100 * j).shuffle(o)
    open(f'{J}/ORDER.txt', 'w').write('\n'.join(o) + '\n')
    open(f'{J}/INSTRUCTIONS.md', 'w').write(PROMPT.replace('FOLDER', J))
# crops into the freeze (judged crops by id, reference exemplars by row)
os.makedirs(f'{fz}/crops', exist_ok=True); os.makedirs(f'{fz}/ref_crops', exist_ok=True)
for i, r in zip(ids, judged):
    shutil.copy(f"{cut}/row{int(r['row']):03d}.jpg", f'{fz}/crops/X{i}.jpg')
for r in refs:
    shutil.copy(f"{cut}/row{int(r['row']):03d}.jpg", f"{fz}/ref_crops/REF-{r['true_letter']}-{r['label']}-{r['page']}{r['line']}.jpg")
print('ids', len(ids), 'unique', len(set(ids)), 'refs', len(refs))

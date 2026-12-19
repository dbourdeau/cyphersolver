# Jakub Frąckiewicz, issue #2688 (18 Dec 2026): cuts the sample crops at the coordinates in signs.tsv
# from an authorised copy of the DECODE PDFs (save one signs table as samples.tsv beside the PDFs).
from pathlib import Path
import io, pymupdf
from PIL import Image, ImageOps

def cut(record, x, y, w=45, h=26):
    pdf, = Path('.').glob(f'IMG_R{record}_*_P.pdf')
    with pymupdf.open(pdf) as doc:
        ref = doc[0].get_images()[0][0]
        im = Image.open(io.BytesIO(doc.extract_image(ref)['image'])).convert('L')
    patch = im.crop((x-w, y-h, x+w, y+h))
    return ImageOps.autocontrast(patch, cutoff=(0.1, 0.2))

for line in Path('samples.tsv').read_text(encoding='utf-8-sig').splitlines()[1:]:
    for sample in line.split('\t')[-1].split():
        if sample == '-':
            continue
        tag, xy = sample.split('@')
        rec = int(tag[1:5])
        x, y = map(int, xy.split(','))
        cut(rec, x, y).save(tag + '.png')

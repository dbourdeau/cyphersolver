#!/usr/bin/env python3
"""H2 job packs (key v8 test), copied from h1/scripts/make_packs_h1.py (same gutter cut, same templates, same zips and index).
Changes: page plans for H2 (from full-size header strips checked 4 Dec 2026, work/hs_*.jpg; HEADER_CHECK_H2.tsv); one added Rules bullet in both briefs
(scratch crops named crop_*.png; never delete files starting with z). No ZbPop 21 pack in H2.
Writes h2/packs/<No>_<side>/, h2/packs/<No>_<side>.zip, h2/packs/PACKS_H2.tsv.
Run: python3 -I make_packs_h2.py"""
import os, zipfile, hashlib
import numpy as np
from PIL import Image

B = '/home/claude/zab_p1/'; H = B + 'h2/'
C = {  # No: (date, cipher unit, cipher pages [(scan, W|R|L)], cipher note, clear unit, clear pages [(scan, W|R|L)], clear note)
 239: ('31 Dec 1791', '14', [(299,'R'),(300,'L')], '', '373', [(521,'W'),(522,'W')], ''),
 243: ('14 Jan 1792', '14', [(304,'R'),(305,'W'),(306,'L')], '', '373', [(s,'W') for s in range(531,535)], ''),
 246: ('25 Jan 1792', '14', [(309,'R'),(310,'W'),(311,'W'),(312,'W'),(313,'L')], '', '373', [(s,'W') for s in range(541,546)], ''),
 113: ('15 Jun 1790', '14', [(107,'R'),(108,'L')], '', '372', [(619,'W'),(620,'W')], ''),
 125: ('3 Aug 1790', '14', [(124,'R'),(125,'W'),(126,'L')], '', '372', [(734,'W'),(735,'W')], ''),
 196: ('12 May 1791', '14', [(232,'R'),(233,'W'),(234,'L')], '', '373', [(s,'W') for s in range(302,310)], ''),
}
TC = open(B + 'templates/BRIEF_CIPHER.md', encoding='utf-8').read()
TK = open(B + 'templates/BRIEF_CLEAR.md', encoding='utf-8').read()
ADD = '- Scratch files: name every crop or zoom you make crop_*.png, and delete only those. Never delete a file whose name starts with z (the given images).\n'
FZ = '- When done, freeze with ONE command'
assert TC.count(FZ) == 1 and TK.count(FZ) == 1
TC = TC.replace(FZ, ADD + FZ); TK = TK.replace(FZ, ADD + FZ)

def gutter(im):
    a = np.asarray(im.convert('L'), dtype=float); h, w = a.shape
    col = a[int(h * 0.12):int(h * 0.20)].mean(axis=0)
    sm = np.convolve(col, np.ones(9) / 9, 'same'); lo, hi = int(w * 0.46), int(w * 0.56)
    return lo + int(np.argmin(sm[lo:hi]))


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def put(d, unit, s, part, pack, idx):
    src = H + 'dl/z%s/s%03d.jpg' % (unit, s); im = Image.open(src); g = ''
    if part == 'W':
        name = 'z%s_s%d.jpg' % (unit, s); open(d + name, 'wb').write(open(src, 'rb').read())
    else:
        g = gutter(im); w, h = im.size
        box = (0, 0, g, h) if part == 'L' else (g, 0, w, h)
        name = 'z%s_s%d%s.jpg' % (unit, s, part); im.crop(box).save(d + name, quality=93)
    idx.write('%s\t%s\tz%s s%d\t%s\t%s\t%s\t%s\n' % (pack, name, unit, s, part, g, sha(src), sha(d + name)))
    return name


os.makedirs(H + 'packs', exist_ok=True)
idx = open(H + 'packs/PACKS_H2.tsv', 'w')
idx.write('pack\tfile\tsource_scan\tpart\tgutter_px\tsource_sha256\tfile_sha256\n')
for no, (date, cu, cp, cnote, ku, kp, knote) in C.items():
    p = '%d_cipher' % no; d = H + 'packs/%s/' % p; os.makedirs(d, exist_ok=True)
    names = [put(d, cu, s, part, p, idx) for s, part in cp]
    cropnote = 'Pages cut from a scan were cut at the gutter so that no page of another despatch is included.' + (' ' + cnote if cnote else '')
    t = TC
    open(d + 'BRIEF_CIPHER.md', 'w', encoding='utf-8').write(t.replace('{NO}', str(no)).replace('{DATE}', date).replace('{IMAGES}', ', '.join(names)).replace('{CROPNOTE}', cropnote))
    p2 = '%d_clear' % no; d2 = H + 'packs/%s/' % p2; os.makedirs(d2, exist_ok=True)
    names2 = [put(d2, ku, s, part, p2, idx) for s, part in kp]
    t = TK
    open(d2 + 'BRIEF_CLEAR.md', 'w', encoding='utf-8').write(t.replace('{NO}', str(no)).replace('{UNIT}', ku).replace('{DATE}', date).replace('{IMAGES}', ', '.join(names2)).replace('{CROPNOTE}', knote or 'All images are whole scans.'))
    for q in (p, p2):
        z = zipfile.ZipFile(H + 'packs/%s.zip' % q, 'w', zipfile.ZIP_STORED)
        for f in sorted(os.listdir(H + 'packs/' + q)):
            z.write(H + 'packs/%s/%s' % (q, f), '%s/%s' % (q, f))
        z.close()
idx.close()
print('packs', len(C) * 2)

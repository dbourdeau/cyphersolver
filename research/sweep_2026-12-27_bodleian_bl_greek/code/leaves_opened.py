"""Write leaves_opened.tsv (shelfmark, how, number of images, leaves) from the file names of the images fetched in this sweep.
usage: python3 leaves_opened.py <raw image dir> <out.tsv>   (file names: <Shelf>__fol_<leaf>.jpg in leaves/, r4/ends/, r4/img/; b122/leaves; b27tops)"""
import os, re, sys, glob, collections
R, out = sys.argv[1:3]
seen = collections.OrderedDict()
def add(shelf, leaf, how): seen.setdefault((shelf, how), []).append(leaf)
def nkey(s):
    m = re.match(r'MS\. Barocci (\d+)(?:\.(\d+))?', s[0])
    return (0, int(m.group(1)), int(m.group(2) or 0)) if m else (1, 0, 0)
for f in sorted(glob.glob(R + '/leaves/*.jpg')):
    m = re.match(r'(.+?)__(.+)\.jpg', os.path.basename(f))
    if m: add('MS. ' + m.group(1).replace('_', ' '), m.group(2).replace('fol_', '').replace('_', ' '), 'opening and closing leaves')
for f in sorted(glob.glob(R + '/r4/ends/*.jpg')):
    m = re.match(r'(.+?)__(.+)\.jpg', os.path.basename(f))
    if m: add('MS. ' + m.group(1).replace('_', ' '), m.group(2).replace('fol_', '').replace('_', ' '), 'last text leaves inside the binder\'s blanks')
for f in sorted(glob.glob(R + '/b122/leaves/*.jpg')):
    add('MS. Barocci 122', re.sub(r'^Barocci 122 +', '', os.path.basename(f)[:-4].replace('fol_', '').replace('_', ' ')), 'every leaf')
for f in sorted(glob.glob(R + '/b27tops/*.jpg')):
    add('MS. Barocci 27', os.path.basename(f)[:-4].replace('fol_', ''), 'top margin of every page')
for f in sorted(glob.glob(R + '/r4/img/*__*.jpg')):
    m = re.match(r'(Barocci|Auct)_(.+?)__(?:fol_)?(.+)\.jpg', os.path.basename(f))
    if m:
        sh = 'MS. Auct. F. 1. 18' if m.group(1) == 'Auct' else 'MS. Barocci ' + m.group(2).replace('_', '.')
        add(sh, m.group(3).replace('_', ' '), 'targeted (catalogue or print)')
for sh, lv in (('MS. Barocci 118', ['193r']), ('MS. Barocci 27', ['3v', '58r', '85r'])):
    for l in lv: add(sh, l, 'targeted (catalogue or print), native resolution')
with open(out, 'w', encoding='utf-8') as o:
    o.write('shelfmark\thow\timages\tleaves\n')
    for (sh, how), lv in sorted(seen.items(), key=lambda kv: (nkey(kv[0]), kv[0][1])):
        o.write(f'{sh}\t{how}\t{len(lv)}\t{", ".join(lv)}\n')
print(len(seen), 'rows,', sum(len(v) for v in seen.values()), 'images')

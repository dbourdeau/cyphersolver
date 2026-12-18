"""18 January, form check on the 22 proposed E/F signs. Key and readings seen."""
from pathlib import Path
import csv
import re
import sys
from hashlib import sha256
from PIL import Image
import numpy as np
from lee import apply
from audit import COMPLETE

BASE=Path(__file__).parent
DIGEST='71d98056ec4d7dc75bf055793a04be8637331a1e1b8c10158356c105c226d2fe'
# (zero-based reconstructed offset, approximate top right x, top y)
BOXES = [
    (2, 5883, 780),
    (13, 4255, 895),
    (16, 4511, 888),
    (57, 4096, 1147),
    (62, 4469, 1147),
    (64, 4506, 1271),
    (75, 5600, 1275),
    (77, 5733, 1278),
    (88, 4247, 1399),
    (97, 5197, 1397),
    (106, 3665, 1522),
    (109, 3901, 1523),
    (133, 5623, 1649),
    (137, 4330, 1782),
    (149, 5683, 1780),
    (161, 5082, 1905),
    (166, 5579, 1903),
    (192, 5942, 2022),
    (207, 5002, 2270),
    (216, 3614, 2396),
    (237, 5824, 2412),
    (238, 5896, 2410),
]


def tally(im,x,y):
    patch=np.asarray(im.crop((x-45,y-10,x+22,y+60)),float)
    dark=np.min(np.median(patch,axis=(0,1))-patch,axis=2)
    def count(dx,dy):
        return int((dark[37+dy:44+dy,30+dx:45+dx]>20).sum())
    def spread(radius):
        r=range(-radius,radius+1)
        vals=[count(dx,dy) for dx in r for dy in r]
        return min(vals), max(vals)
    return count(0,0),spread(2),spread(3)


def first(name):
    path=BASE.parent/'blind_2026-11-15/transcriptions'/f'reader{name}_transcription.tsv'
    with path.open() as f:
        groups=[re.sub(r'\[([^/]+)/[^\]]*\]',r'\1',r['group'])
                for r in csv.DictReader(f,delimiter='\t') if r['frame']=='v10_0056']
    assert len(groups)==51
    return groups[0]+'?'+''.join(groups[1:])


def main(path):
    assert sha256(path.read_bytes()).hexdigest()==DIGEST
    im=Image.open(path)
    assert im.size==(6630,3765)
    with (BASE.parent/'continuation_alignment.tsv').open() as f:
        rows=[r for r in csv.DictReader(f,delimiter='\t') if r['doc']=='v10-0056']
    ref=''.join(r['reconstructed_cipher'] for r in rows)
    pt=''.join(r['plaintext'] for r in rows)
    assert apply(ref,COMPLETE)==pt and len(pt)==259
    a,b=first('B1'),first('B2')
    assert len(a)==len(b)==259
    print('Offsets count a vacant site at 6. B1 and B2 first choices, against the proposal')
    for name,s in [('B1',a),('B2',b)]:
        print(name,[(i,c,t) for i,(c,t) in enumerate(zip(s,ref)) if c!=t])
    print('All E and F sites. Offset, x, y, B1, B2, predicted sign, ink pixels, ranges at 2 and 3 px')
    assert [i for i,_,_ in BOXES]==[i for i,c in enumerate(ref) if c in 'EF']
    readings=list(a)
    for i,x,y in BOXES:
        n,small,large=tally(im,x,y)
        print(i,x,y,a[i],b[i],ref[i],n,small,large)
        readings[i]='E' if n>=20 else 'F'
    def report(label,s):
        print(label,'letters present',len(s)-s.count('?'),
              'matches',sum(u==v for u,v in zip(s,ref)),
              'remaining',[(i,c,v) for i,(c,v) in enumerate(zip(s,ref)) if c!=v])
    report('After E/F',readings)
    readings[178]='C'
    report('With second C at 178',readings)
    stream=''.join(readings)
    transcript=(BASE/'january.txt').read_text()
    assert stream==''.join(''.join(line.split()[1:]) for line in transcript.splitlines()
                           if re.match(r'^\d\d ',line))
    print('Phases prefix and suffix vs proposed text')
    for offset in range(15):
        print(offset,apply(stream[:6],COMPLETE,offset),
              sum(x==y for x,y in zip(apply(stream[7:],COMPLETE,offset),pt[7:])))
    print('Every single vacant site at initial phase 0, using the same signs')
    raw=stream.replace('?','')
    choices=[(sum(a!=b for a,b in zip(raw,ref[:i]+ref[i+1:])),i,ref[i]) for i in range(259)]
    print(sorted(choices)[:6])
    print('Absolute offset, selected ink, literal, proposed, required cipher')
    pairs=[]
    for r in rows:
        i=int(r['offset'])
        ct=stream[i:i+len(r['plaintext'])]
        direct=''.join(apply(c,COMPLETE,i+j) if c!='?' else '_' for j,c in enumerate(ct))
        print(i,ct,direct,r['plaintext'],r['reconstructed_cipher'])
        if r['plaintext'] in ('NTRY','PS'):
            u,v=pairs.pop()
            pairs.append((u+direct,v+r['plaintext']))
        else:
            pairs.append((direct,r['plaintext']))
    print('Conditional whole words',sum(u==v for u,v in pairs),'of',len(pairs))
    marked=(BASE/'january.txt').read_text().split('===')[1].split()
    assert [w.strip('[?]') for w in marked]==[v for u,v in pairs]
    print('Marked uncertainties',[w for w in marked if w.startswith('[?')])
    print('Unmarked',sum(not w.startswith('[?') for w in marked),'of',len(marked))
    b1text=a.replace('?','')
    print('B1 best vacancy including unadjusted E/F', sorted(
        (sum(u!=v for u,v in zip(b1text,ref[:i]+ref[i+1:])),i,ref[i]) for i in range(259))[:4])


if __name__=='__main__':
    main(Path(sys.argv[1]))

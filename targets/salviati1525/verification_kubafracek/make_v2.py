#!/usr/bin/env python3
"""Apply the corrections settled on the image (corrections.tsv, verdict 'blind') to before_2026-12-25/transcription/f*.txt -> transcription_v2.txt.
The edits are spelled out here with their right-hand context, and each must match exactly once in its line."""
import os
H = os.path.dirname(os.path.abspath(__file__))
E = {'54v.09': ('?.hdd hj', '~n7.hdd hj'), '55r.08': ('gg.3dd hj ph', 'gg.3xdd hj ph'), '55r.11': ('em.? rr', '~em.2 rr'),
     '55r.19': ('gg.3 ed.h', 'gg.3d ed.h'), '55v.10': ('<hole> La.7 La.3', '<hole> ?.7 La.3'), '55v.10b': ('xg.4 rw.4', 'xg.4d rw.4'),
     '56v.05': ('gg.3x em.2', 'gg.3xd em.2'), '56v.11': ('<hole> n7.hd', '<hole> ? n7.hd'), '57r.09': ('ss Od hj n7.h', 'ss Od n7.h'),
     '57r.10': ('ed.pd r9.2', 'ed.p r9.2'), '57r.11': ('<hole> en', '<hole> ~oc en'), '57r.12': ('La.1 ya zs', 'La.? ya zs'),
     '57r.17': ('gg.3x ps', 'gg.3xd ps'), '57v.11': ('gg.3 om', 'gg.3d om')}
out = ['# ../transcription/f*.txt with the 14 corrections of corrections.tsv; f56r unchanged. Written by make_v2.py.']; done = set()
for p in '54r 54v 55r 55v 56r 56v 57r 57v'.split():
    out.append(f'== {p}')
    for l in open(os.path.join(H, 'before_2026-12-25', 'transcription', f'f{p}.txt'), encoding='utf8').read().splitlines():
        n = l.split('\t')[0]
        for k, (a, b) in E.items():
            if k[:6] == f'{p}.{n}':
                assert l.count(a) == 1, (k, l.count(a)); l = l.replace(a, b); done.add(k)
        out.append(l)
assert len(done) == len(E) == 14
open(os.path.join(H, 'transcription_v2.txt'), 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
print('14 corrections applied')

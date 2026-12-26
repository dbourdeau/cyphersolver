"""Copies after comparison: corrections seen on the image, letter and number of a name joined across the line, one file per image.
Usage: python3 -I -B final9.py COPIES_DIR FINAL_DIR"""
import os, re, sys
D, F = sys.argv[1:]
parts = re.split(r'^@(\w+)\n', open(f'{D}/A-all.txt', encoding='utf-8').read(), flags=re.M)[1:]
FIX = {'080R': [('159 1323_1', '159 1323_2')], '083R': [('952{parl} 531_1{er}', '952{parl} 531{er}')]}
JOIN = {'079R': ('[:* b.\n79 N', '[:* b.79\nN'), '082L': ('J.\n158 4075', 'J.158\n4075'), '083L': ('b.\n46{la C: Philippi}', 'b.46{l? C: Philippi}\n'),
        '085R': ('16 b.\n12 [:*', '16 b.12\n[:*'), '088L': ('536 b.\n40 888', '536 b.40\n888')}
im = {}
for name, body in zip(parts[::2], parts[1::2]):
    for a, b in FIX.get(name, []) + ([JOIN[name]] if name in JOIN else []):
        assert body.count(a) == 1, (name, a)
        body = body.replace(a, b)
    im.setdefault(name[:3], []).append((name[3], body))
for n, sides in im.items():
    p = f'{F}/wien253-image{n}.txt'
    assert not os.path.exists(p), p
    open(p, 'w', encoding='utf-8').write(f'# BayHStA, Gesandtschaft Wien 253, image {n}: draft of the Bavarian envoy, French, numbers mixed with clear text\n'
        '# «clear text»; numbers without their dots; Q = looped sign; [x:...] cancelled; [ins:...] inserted; [:* ... :] = the writer\'s own brackets, second code; {..} = word above the number\n'
        '# N=k: k strokes under the first figure; N_k: k strokes under the last figure; # L, # R: left and right page\n'
        + ''.join(f'# {s}\n{b}' for s, b in sides))
print(len(im))

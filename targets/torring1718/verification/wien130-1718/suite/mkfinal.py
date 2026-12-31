"""copies/final.txt = copies/c1.txt with the differences settled on the image (list below); c1.txt and c2.txt stay as hashed. Run in this folder."""
import pathlib
F = [('11R.2', '[...]}', '} 7?? {vient d\'asseurer encore aujourdhuy}'), ('24R.4', '142 245 516 428?', '142 247 516 538'), ('63L.1', '177 431 618 618?', '177 431 468 618'), ('63R.2', '357? {', '387 {'), ('63R.2', '499? 357', '499 357'),
     ('78R.4', '217 38?', '217 309'), ('79L.1', '312? 621', '312 621'), ('80R.1', '38? 603', '38 603'), ('87R.4', '64? 67?', '648 677'), ('88L.4', '726? {', '626 {'),
     ('91L.1', '1?7 40?', '177 407'), ('91L.1', '1?7 ?8', '177 98'), ('91L.2', '40?', '407'), ('91L.3', '40?', '407'), ('189L.4', '76?', '764'), ('189R.2', '611? 108? 531 278?', '611 108 531 278')]
H = pathlib.Path(__file__).resolve().parent / 'copies'; L = (H / 'c1.txt').read_text(encoding='utf-8').splitlines()
for r, a, b in F:
    i = next(k for k, l in enumerate(L) if l.startswith(r + ':')); assert a in L[i], (r, a); L[i] = L[i].replace(a, b, 1)
L[0] = '# Settled copy, written by mkfinal.py from c1.txt. Missed by both copies and added after the test: view 92 left and 12R.3 (one copy, by an agent who knew the values), 28L.2 (the same, then confirmed by a blind copy, blind-23aug/), and in 11R.2 a tiny number between the lines after "mais", not legible (7??).'
i = next(k for k, l in enumerate(L) if l.startswith('92R.1:'))
L.insert(i, "92L.1: 764 {s'etendit si fort sur cette matiere, que je ne crois pas, que cela etoit sans dessein [...] à la fin de notre discours je lui dis, que je ne manquerai pas de parler} 67 789 {puisqu'il le jugeoit ainsi à propos, S.A.S.E. voulant que je me}")
for r, t in (('28L.1:', "28L.2: {Le contretemps de la maladie du} 761 {est un accident bien facheux, il faut esperer qu'il se remettra bientôt}"), ('12R.2:', "12R.3: {après avoir parlé de chose et d'autre.} 764 {a recommencé à me dire, qu'il se souvenoit dans ce moment d'un exemple}")):
    i = next(k for k, l in enumerate(L) if l.startswith(r)); L.insert(i + 1, t)
(H / 'final.txt').write_text('\n'.join(L) + '\n', encoding='utf-8')

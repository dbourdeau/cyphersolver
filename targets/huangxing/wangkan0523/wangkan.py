#!/usr/bin/env python3
"""Wang Kan to Li Liejun and Lin Hu, 23 May 1916 (JACAR B03050731200, view 30): the 33 typed groups decoded with
Tomokiyo's three-kana formula (../threekana.py) and the repository's code table.

  python wangkan.py            groups as typed, in reading order, "yi" read as "i", the circle before the inserted row read as "o"
  python wangkan.py strict     the frozen transcription as it is (no "yi" rule, circle left out): the run of the failed test

Conventions used by the default run, all three chosen AFTER the pre-registered test had failed (validation/):
  1. "yi" stands for the kana i (the formula has no "yi"); 7 characters depend on it;
  2. the hand-drawn circle before the first group of the inserted row is the letter o (1 character depends on it);
  3. nothing else is changed.  The one conjecture of the reading (so -> se in group 19) is NOT applied here.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import threekana as tk

# reading order: row by row, the circled row 9 placed at the insertion mark after row 8 column 2
GROUPS = ("seusoneki sesakushi taochireku tayekofu akenokaase reuhoshike shiteasu akanireyi tsusekosu wikitatsu "
          "kechishiyi tarayetera kutsuneate ruyitoshi kusaakeno kaasesau hiheyehihe uhaheanoa yesomuyeta hikichisa "
          "konaruuna heusemiye nakaanuka soyikehe teasurayi saakenoka aserukeno hiyiteuka sutakanota animukate "
          "shikusaye yesemuyine akoteakose").split()

def run(strict=False):
    g = list(GROUPS)
    if not strict:
        g[23] = 'o' + g[23]
    s = ''.join(g)
    if not strict:
        s = s.replace('yi', 'i')
    k = tk.kana(s)
    out = []
    for i in range(0, len(k) - len(k) % 3, 3):
        t = k[i:i + 3]; c = tk.code(t)
        out.append(('-'.join(t), c, tk.TW.get(c, '?') if c else '?'))
    return out, k[len(k) - len(k) % 3:]

if __name__ == '__main__':
    strict = len(sys.argv) > 1 and sys.argv[1] == 'strict'
    out, rest = run(strict)
    print('# strict' if strict else '# yi = i, circle = o')
    print(''.join(ch for _, _, ch in out))
    print(f'# {len(out)} triples, {sum(ch != "?" for _, _, ch in out)} with a character, {len(rest)} kana left over')
    for n, (t, c, ch) in enumerate(out, 1):
        print(f'{n:2d} {t:12s} {c if c else "":>5} {ch}')

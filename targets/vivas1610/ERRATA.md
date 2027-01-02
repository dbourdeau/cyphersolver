# Errata, 23 December 2026, 02:40 CET

Written after the test, with its score already known (0.866). The frozen files (`FREEZE.txt`) are unchanged, errors included. The corrected clear texts are new files, `transcriptions/V5_clear_reread.txt` to `V8_clear_reread.txt`: a second AI agent compared all four clear texts with the images. For five cipher and five clear lines drawn at random it transcribed before opening ours; the rest was read with our text in view.

## Wrong words in the frozen `V8_clear.txt`

| frozen | leaf | cipher (line of `V8_cipher.txt`) |
|---|---|---|
| marques de *luzin* | *lullin* (minims hard to count) | l. 14, nu 73^ 84 29: lu-ll-i-n |
| prendieron *el* otro dia | *es[te]*, end in the gutter | l. 18, 68 43 yan: es-te-otro |
| no *tomo* poco animo | *toma* | l. 33, 45 la: to-ma |
| vexa esta *en forma* | *enfermo* (Fuentes is ill, not "in form") | l. 34, 71 58 12 lo: n-fe-r-mo |
| mejor *negocia* | *negoci[ara]*, end in the gutter | l. 26: negociara |

## Words left out

- `V5_clear.txt`, second paragraph, stops at "en que me" without a mark. The leaf goes on: "rremito a la prudencia de ve[...]". In the letter these words are in clear, not in cipher.
- `V6_clear.txt`, after "necessariamte": a small addition in the gutter, probably "la una" (cipher l. 15: launa).
- Four gaps marked "..." can be filled from the cipher: V6 "fr[an]zesses" (l. 22) and "y[o]" (l. 16); V8 "a [saboya]" (l. 15) and "ul[timas]" (ll. 24-25).

## Line ends completed without a mark

In V5, V6 and V8 the frozen files complete words cut in the gutter without saying so. The reread files put what is not visible in [ ].

## Effect

- **Key: none.** The values of `key.tsv` were set by hand (`build_key.py`), and the ones the wrong words touch (43 te, yan otro, 45 to, la ma, 58 fe, lo mo, nu lu, 73^ ll) were already right. `learn.py`, run again on the corrected V6 and V8, gives no reason to change a value: la is now aligned with *ma* 17 times out of 17 (15 before), 58 with *fe* twice out of twice (once before).
- **Test: not run again.** The 0.866 was measured against the frozen `V5_clear.txt`, which lacks the six words above. A score against the corrected text would not be a test, so none is given.
- Cipher: the five lines drawn (122 groups) had no difference. The other cipher lines were not checked again.

# Erratum, 2 January 2027: 22 is c, not s

`key.tsv` has `22` = *s*, "probable", seen once in the learning letters. Carlos Ortega (issue #6015) found `22 36 17` beside *Cruz* in a letter of March 1615 with its decipherment (BNE Mss/1031, ff. 71-73), and *c* fits everywhere in `hinojosa1615/`. So the value is *c*. The frozen row is not changed, and the test was not run again: `22` stands once in V5 too, at a line end cut by the gutter (l. 6). The correct value is in `hinojosa1615/key.tsv`.

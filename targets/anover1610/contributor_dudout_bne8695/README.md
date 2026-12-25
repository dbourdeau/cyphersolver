# Two letters of Philip III to the Count of Fuentes in this cipher, each with its clear leaf (BNE Mss/8695, vol. 1)

Brice Dudout, with Claude Opus 5.6, 23 December 2026. The key is Alberto Garvía García's (issue #499), extended by Damien Bauchau (issue #2529). The clear texts are the chancery's, so nothing here is a new reading of these two letters. What they give is a check of the key and values for signs it did not have.

| file | letter | cipher | clear leaf |
|---|---|---|---|
| `f13_cipher.txt`, `f13_clear.txt` | San Lorenzo, 21 February 1610, on the Prince of Condé | f. 13 (page 16 of the library's PDF) | PDF 15-16 |
| `f40_cipher.txt`, `f40_clear.txt` | Madrid, 5 March 1610, on the French preparations for the Dutch to settle *Isladeras* | f. 40 (PDF 42-43) | PDF 43-44 |

- **The key holds.** `score.py` lays the values `key.tsv` had before this folder against the clear leaves: 285 of 293 groups with a value fall in place on f. 40 and 361 of 371 on f. 13 (0.973 on both); the best of 200 shuffled tables gives 0.379 and 0.374.
- **49 signs new to `key.tsv`**, at the end of the table, grade C.
- **`corrections.tsv`**: what these values change in the readings of I 242,35, 59 and 60. Those readings are left as their author filed them.
- **Nulls.** Numbers with a loop or T-shaped mark above, or underlined, answer nothing in the clear: 34~ 16_, 13~ 15~, 30~, 20_, and 56~ inside *hazie(56~)ndo*. The nulls 28~ and 58~ of I 242,29 look like the same device, but neither occurs here.
- **Two dots or a small cross** over a sign double it: 26+ ll, 73+ rr, 30+ ee, 66+ ña.

The rule for closing a sign was hashed before the cipher was transcribed at full size, after a look at thumbnails that showed the clear. It asks for a legible sign, both neighbours in place, one possible remainder, and no contradiction. Cipher transcriptions were hashed before the clear ones. The hashes stayed on our machine. f. 13 was added by a note to the rule, before it was read.

**Correction, 23 December 2026.** A second AI agent (same model) re-read both clear leaves in full against the images, with this text known, so not blind. No word of the text was found false. Letters lost in the gutter had been completed without a sign: they are now in square brackets, and one loss that was not shown is marked. The errata are at the head of `f13_clear.txt` and `f40_clear.txt`. The same agent also transcribed five cipher lines drawn at random before opening this folder (93 signs, no difference). `key.tsv`, the cipher files and the scores are unchanged.

**Six more letters of the volume, 23 December 2026:** `no13_test/`. The key passes a held-out test on one of them, and 80 more signs get a value. Rows from I 242,29.L01 down in `corrections.tsv` come from there.

Limits: AI agents made all of it; most cipher lines have no second transcription, and no person has checked it. Line ends of f. 40 verso are lost in the gutter (`...`). `99` is *y* in the clear leaf of f. 40 and *assi* in the gloss of I 243,18, so it is not in the table; nor are `fe` and `q` (together *jus* in *justo*), `bun` or `xe`.

The PDF was downloaded by hand from bnedigital.bne.es on 23 December 2026 and states no licence: no image is included.

# Protocol: held-out pages of AGS EST,LEG,1416,218-221 (Sfondrato to Philip II, 1582)
Written on 24 December 2026, before any image of these pages was opened by the author of this protocol, and hashed at once.

**Known beforehand.** Page 1 of 218 and of 220 was measured earlier today. The key was above all 200 controls on both, but the
rule fixed in advance also asked for 4 standard deviations over each family of controls, and the vowel family gave 3.2 (218) and
3.9 (220): that criterion was met only in part. Those two pages are spent and are not measured again.

**Held-out passages, chosen by shelfmark and image number only**
- 218: image 02. 219: images 02, 03, 04. 220: images 02, 03, 04, 05. 221: images 02, 03.
- Image 01 of 219 and 221, and image 05 of 219, are left out: the earlier work had looked at crops of them with the keys at hand.
  They may be copied and read later, never measured. An earlier contact sheet showed whole pages at small scale.
- An image with no cipher on it counts as empty; nothing replaces it.

**Keys, unchanged** (SHA-256 below). 218 and 219: Genoa embassy syllabary of 1577 (`targets/idiaquez1577/donjuan/key_frozen.json`,
with the published sign rules). 220 and 221: Cg.12 (`targets/sfondrati1583/key.tsv` and its addendum of 1 December 2026).

**Copies.** One blind copy per page by a copyist (model) who gets the page image and the list of shapes, but no key, name, language
or purpose. The copy is measured as it stands. If a copyist declares a page unreliable or has not looked at the image, that page is
copied again by another blind copyist BEFORE the run, and this is reported. Copies are hashed before the run.

**One run.** Mean log-probability per letter of the mechanical decoding, order-4 letter model trained on Don Quijote
(`targets/esp318/lit/quijote.txt`). Code words, unread signs = breaks. Two families of controls, as on page 1:
C = consonant values permuted; V = vowel values and vowel marks permuted. 200 keys per family, with 5 seeds.

**Rule, per letter** (all conditions, with every one of the 5 seeds):
1. C: the true key is above all 200 controls, and at least 4 standard deviations above their mean (unchanged).
2. V: the true key is above all 200 controls, and at least 0.10 above the best of them.
**Why V changes.** V only permutes five values, so many controls keep part of the true key; the spread is wide and not Gaussian.
On letters already read by others with these same two keys (CALIBRATION.txt: 2518, 2077, 1410,115, 1410,135), the RIGHT key gives a V
deviation of 2.8 to 5.1 and often stays under 4, with 0 to 20 % of signs corrupted. The gap over the best control was 0.14 to 0.75
in all 39 cases. 0.10 is set under that range; being first of 201 is the actual test (chance 1/201 per seed). The rule was not set on the
Sfondrato pages, but it was written knowing the page-1 result, and it is easier to meet than the old V rule. The old one is reported beside it.
A letter that fails is reported as "decoded, test failed". The result of one letter does not stand for another.

**Reading, after the run.** Words are certain / probable {x} / restored [x] / not read. A word that looks strange carries [?] and is not
certain; a word resting on a value seen in one place only is probable. A second reader of the sense works without seeing the first reading.
Counts are given with code words as holes, and without them. "Read in part" below 95 %.
**Known gap.** The hashes stay on the machine (no publication allowed before the run), so there is no outside time stamp.

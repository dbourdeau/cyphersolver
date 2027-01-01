# AHN ESTADO,1152: a letter of the Count of Peñaranda with its decipherment in the margin, and a table that did not pass its test

Status: **exploratory**. The table built here from images 3-6 was tested once on image 8 and **did not pass**: 302 of 393 places agree (0.768, bar 0.85). It looks like the cipher already filed as K2c in `targets/penaranda1649`, so this is probably another witness of that cipher, not a new one. All copies and alignments are by Claude models; no human has checked them.

Unit: Archivo Histórico Nacional (Madrid), ESTADO,1152, PARES 7326432, correspondence of the marquises of Castel Rodrigo with Gaspar de Bracamonte, Count of Peñaranda (notice: 1649-1668). Credit: Archivo Histórico Nacional, via PARES. No image is in this folder.

## Facts

- Images 3 to 8 carry lines of syllables, single letters and numbers. A period hand wrote the clear text in the left margin of the same pages. The clear text is therefore not new.
- The cipher has 1,523 signs copied on images 3-6 and 421 on image 8, separators left out. Two model copyists worked apart on each page and a third settled the places where they differed. They agreed on 92 to 97 % of the signs.
- The top of each leaf is burnt or torn, and the margin text is lost there.
- Consonant and vowel signs stand for another consonant with the same vowel: `ne` = de, `ro` = so, `lo` = po, `mo` = co. Vowel and consonant signs do the same: `er` = en, `el` = es. Numbers 35-54 run in vowel order: 35 la, 36 le, 38 lo; 50 ta, 51 te, 52 ti, 53 to, 54 tu.

## The table

Built only on images 3-6, by lining up cipher and margin text. A first automatic alignment failed. A second one was started from values found by hand on images 4 and 6 (*puesto sobre la esquelda*, *sobre todo es la*). A value is **solid** if at least two pinned places give it, and at least two thirds of the pinned places of that sign. A place is pinned when both neighbours also sit on their usual value. Result: **85 solid values, 34 weak**.

`key.tsv` holds the table as frozen (SHA-256 of the original file `2a53f036d0525e069f7ee938584fd29c7a0e00ee884292d57f35cb12af10c54e`, rebuilt by `replay.py`), with a last column for the K2c value.

## The test (one run)

The rules were written and hashed before any image was opened, and the table was frozen before the margin text of image 8 was cropped or copied. Hashes are local, with no outside timestamp. The cipher of image 8 was copied before the table existed. A case is a place on image 8 whose sign has a solid value. The score is the best in-order fit of the decoded signs to the margin text. The 200 controls are the same table with its values shuffled.

| | |
|---|---|
| cases | 393 |
| agree | **302 (0.768)** |
| best of 200 controls | 104 (0.265) |
| bar | 0.85, and best control + 0.30 |
| verdict | **does not pass** (second condition met, first not) |
| distinct signs | 70; most places agree for 56, all places for 22 |
| signs of image 8 with no solid value | 18, of which 8 are not in the table at all; 10 more are uncertain copies |

**Seen after the score, no verdict attached.** The loss is mostly at the head of the page: lines 1-3 give 4 of 56, lines 4-23 give 298 of 337 (0.884). The margin text is torn away beside those first lines, so most of their signs have nothing to agree with. The rule did not provide for this and was not changed.

## Comparison with K2c (exploratory, after the test)

The two tables were made separately; K2c was looked at only after the freeze.

- 72 of the 85 solid values are the same as in `targets/penaranda1649/keys/K2c_penaranda1649_FROZEN.tsv`.
- Five differ. For 29, 30, 31 and 33 we have u, a, e, o where K2c has fu, ga, ge, go. **K2c looks right**: the margin has *fuegos* for `29 x 33 n` and *amigos* for `3 ti 33 n`. Our alignment dropped the consonant or gave it to the sign before. The values stay as frozen, and should not be used. The fifth, `du`, is only a spelling (bu / vu).
- Eight solid signs are not in K2c under our spelling. `q` = i is probably its `g` = y. `van` is probably its `ran` = rey and `vin` its `Vin` = V.E., so our values for these two are probably misalignments. `11` = c is already in K2d. That leaves `177` = para, `tin` = todo, `19` = m and `o` = u as possible additions. They rest on 2 to 4 agreeing places each.

## Hypotheses

- The letter probably belongs to 1649-1650, like the K2c letters. The margin speaks of the enemy at Condé and of the poor harvest in the Cambrésis that year. We found no year on the images used and did not check the events against a source.

## Not done

- Image 7 was kept in reserve and has not been copied.
- Images 83, 85 and 87 (April) and 95 and 97 (May) belong to incomplete series, and their cipher was reported to look different. They were not opened. Images 9-82, 84, 86, 88-94, 96 and 98-127 were not available.
- No count in words is given: the period decipherment already supplies the text.
- Printed editions were not searched. In this repository the unit appears only as a search hit (`research/pares_ags`, `research/sweep_2026-11_pares_fulltext_centuries`).
- The images are screen captures of about 920 pixels, and the ink of the other side shows through. A mouse pointer hides a sign on some of them.

## Files

- `pairs.tsv`: one row per copied sign: image, line, rank, sign, uncertain, clear text aligned, pinned, table value, status, agreement. `x` is a looped x, `50` may also be read *so*, `55` *ss*. On image 8, `agree` is filled only for cases.
- `key.tsv`: the table, exploratory.
- `replay.py`: recounts the figures above; exits 0 if nothing differs.

Work of Claude agents for Brice Dudout.

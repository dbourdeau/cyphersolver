# Key v9d: three signs split in two, a sign that repeats, and code words the alignment had cut short

26 Dec 2026. AI agents for Andrew Beling; no person has checked it. `verification/key_v9d.tsv` is key v9c with twenty-one values changed or
added. No new held-out test was run. Every changed group of the transcriptions: `transcription/v9d_changes_2026-12-26.tsv`.

## 1. `uy` was two signs: por and lla

Earlier notes said that `uy` had two uses that the key could not separate (por 56, lla 40 in training). On the images they are two signs: a
narrow one, two short strokes before the long tail (*por*), and a wide one, three short strokes (*lla*, now written `uuy`).

- **Test.** The idea came from one page (Mss/2411, image 144), which was left out. Readers who knew neither the key nor the question sorted the
  other training places by width alone. **71 of 72 places with a clear value agree with the translation of the time**; the miss is a *por* called wide
  (Mss/2412, 162R l12). On the page the idea came from, 10 of 11 agree. Four places have no clear value and are not counted. Table: `uy_split_test.tsv`.
- **Disclosed.** The list of answers was corrected once, before scoring but after the prediction was hashed: the values for the letter of 26 Feb 1676
  had been taken from a misaligned list. The prediction itself was not changed.
- In the counted letters two other readers sorted all 73 places and agreed on every one: 22 are the wide sign.

## 2. `ax` was two signs: la and lo

Key v9 gave `ax` = *lo*. In the training letters of 25 Oct 1673 and its postscript it stands for *la* nine times and *lo* nine times. The images show
two signs: `ax`, with a closed a, is *la*; `ox`, an open curve joined to the x, is *lo*. The first blind reader of the postscript had written `ox` in four
places on 6 Dec; we renamed them `ax`, wrongly.

- **Test.** 24 unlabelled tiles. One reader named the letters; the other sorted the shapes without being told how many kinds to expect. Both gave the same split at
  every tile, and **all 18 places with a translation agree with it**. We had looked at the tiles, knowing the values, before the
  readers did; the readers had not been told anything. Table: `ax_ox_test.tsv`.
- In the counted letters: `ax` = *la* in four places of 13 Sep 1673 and one of 19 Jun 1675 (307R l1, its x is written as a double loop; *la* does not fit the sentence there, "por falta [la] de estas noticias", so it is a hole); `ox` = *lo* once (13 Sep 1673).
- The held-out tests C2 and C3 were scored with `ax` as one sign. They are not scored again.

## 3. `y` was two signs: s and qui

Key v9 gave `y` = *s*. In the letters with a translation of the time it also stands for *qui* (*aqui*, *Quinones*, *conquistas*, *Ronquillo*). The images show two
signs: `y`, a narrow fork, mostly with a looped tail, is *s*; two separate strokes, like *ij*, with an open tail, is *qui* and is now written `ij`.

- **Test.** The idea came from five places seen by us. The prediction was hashed first. 87 places, two blind readers for each, who described the top and the tail and were
  not told what was looked for. **All 30 places where the translation has *s* have the narrow top for both readers. Of the 20 where it has *qui*, 19 have the wide top for both.**
  The twentieth (Mss/2413 62R l9) is a single stroke for both readers: it is an `f`, *que* (*que alla*), misread as y; our list had it as *qui* by mistake. The readers gave
  the same answer at 84 of 87 places and never put a sign on opposite sides. The tail is less certain than the top: some narrow signs have an open tail. Table: `y_ij_test.tsv`.
- **In the counted letters** 16 places have the wide sign for both readers, and each then reads: *aqui* ten times (left unread before, or filled with *asi* by sense), *Quinones*,
  *Ronquillo*, *la quietud*, *cualquier(a)* twice, and *Piquinoti* (20 Nov 1675, 79L l1), a name nobody had guessed.
- 15 other places in the counted letters, drawn at random from those read as *s*, all have the narrow top. The remaining `y` were not looked at again one by one.

## 4. A z or a 7 with a bar through it repeats the group before it (`#rep`)

This sign had been written `~z`, `~7`, `#7bar`, `~x`, `z` or `t`, and mostly counted as having no value. The translations of the time show what it does:

| place | groups | gives |
|---|---|---|
| Mss/2410 218L l6 | f ed **rep** al ar | que se **se**ñala |
| Mss/2411 9R l20 | 44 an **rep** ar | procura-**ra** la |
| Mss/2411 11R l7 | y v **rep** 36 at | y **y**deas |
| Mss/2411 12L l4 | 52 eb **rep** | uien-**en** |
| Mss/2411 85R l6 | 77 eb **rep** | tien-**en** |
| Mss/2414 186R l17 | f **rep** 35 en | que **que**daren |
| Mss/2414 498R l17, 499L l9 | ed **rep** 5 75 | se-**se**nta |

Two more places with a translation are less clean: Mss/2410 218L l22 (*ha a a que*) and Mss/2414 186R l16 (*ponen n*).

- **Test of the shape.** 118 places on 38 page sides, two readers for each, who were not told what was looked for. Of the 41 places we had marked, both readers
  saw the bar (or, twice, a double loop) in 37. In 42 plain z and 7 from the same pages, no sign was called barred by both; one was by one reader.
  The other four of the 41: at three (Mss/2410 218L l14; Mss/2409 122L l13 and l14) we had already predicted a plain z, and the readers saw a plain
  z at two of them and differed at the third; at Mss/2409 244R l5 they differ, and the word there is a hole either way. Table: `barred_sign_test.tsv`.
- The readers also found one we had missed: 19 Jun 1675, 305R l9, written `t`, is a barred 7: *tien-en*.
- It gives, among others, *Montecu-cu-li*, *procura-ra*, *Al-mirantazgo*, *y y Barbanzon*, *disposi-si-on* (a slip: the other copy writes *si* once).
- **Places that do not fit.** Mss/2409 244R l5 would give *de de sos* where the other copy has *de esos*; 20 Nov 1675, 79L l21, and 11 Sep 1675, 125L l11 and l18 (*ha ha-tra-ydo*), have a repeat the sentence does not want.
  All four are holes or give no counted word.

## 5. Code words

The automatic alignment had cut some words short; the translation or the second copy shows the whole word.

| code | value | was | rests on |
|---|---|---|---|
| 87 | holandeses | hola | six places with a translation; a seventh, Mss/2411 83R, does not fit (*disposicion*) |
| pan | franceses | fran | six places with a translation; at a seventh (1 Jul 1676) the translation has no such word |
| 107 | preuencion | cion | two places with a translation |
| 100 | orden | ordene | eight places with a translation; at two others (both 26 Feb 1676) the translation has *resolucion* and *ocasiones* |
| bon | asistencias | cias | two places with a translation, and the other copy (`ar y ...`); a third translation has *aduertencias* |
| 101 | ocassion | - | the sign the earlier keys had named `tot` (one place with a translation, Mss/2414 138R l11, *en esta ocassion*): a blind reader and the image show the number 101 there and at the seven counted places. The value is the same; only the name is corrected, and the old row `tot` stays in the key file for the training transcription |
| 104 | prouincia | proui | one place with a translation; **the other copy spells it**, 7 on 52 5 42 at |
| bun | artilleria | dios | one place with a translation; **the other copy spells it**, 17 9 77 3 e l in 17 |
| vun | dios | - | three places with a translation, where the sign is vun, not bun; none in the counted letters |
| aun | amistad | - | **the other copy spells it**, 17 ip y 75 20 |
| 26 | b | in | six places with a translation (*sobre*, *subsidios*, *observar*); on the image the places that gave *in* are `ib` with its dot, already *in* in the key (the dot is seen at five training places and at one of the two in the counted letters; at 19 Jun 1675, 305R l5, the letter has the shape of i but no dot shows) |
| 72 | xi | sar | *elegir* (Mss/2411, 26 Feb 1676), and the order 70 xa, 71 xe; the one place against it (19 Jun 1675, 306L l4) is 77 on the image |
| #chain | de | - | *puede dessear* (Mss/2409 122L l11, translation); no. 156, 276R l4, where no. 144 has the repeat sign after *de*; its other place in the counted letters is a hole |

**Five values rest on the sense of the untranslated letters, not on a translation or a second spelling:**

| code | value | places |
|---|---|---|
| 82 | gouierno | eight passages in three letters (both copies of 2 Jan 1675 use the code) |
| cin | auiso | four passages in two letters |
| 20: | Don | before Juan, Pedro, Manuel; the two points tell it from 20 = d. **Later on 26 Dec: this one does have translations behind it** (*Don Pedro*, *Don Manuel de Lira* twice, 1676, two points seen on the image each time; NOTES, fifth follow-up), so four values rest on sense, not five |
| ec | ye | *ayer*, *proyecto*, *constituye*, in three letters; one place does not fit (13 Sep 1673, 54R l21) |
| 62 | chi | *los principes de Chi-may y Barbanzon*; the order 60 cha, 61 che, 63 cho. **One place is against it**: 11 Sep 1675, 125L l11, `up 62`, where the sentence wants *mu-cho*; the number is underlined and has a stroke after it, perhaps a correction to 63. A hole |

Without these five the count is 5,190 of 5,583 (0.930), and the letter of 2 Jan 1675 is 740 of 774 (0.956); no letter falls under 95% by it (20 Nov 1675: 463 of 487, 0.951). `python3 -I scripts/count_all.py KEY` counts with any key file.

`tres` *Conde*, `tris` *Consejo* and `tros` *cuydado* are three written words that differ in one letter; the values are older (key v9), but the first transcription had often written `tres` for all. A blind reader
gave the letter at 21 of about 40 places, and the transcription agrees at all of them (`tres_tris_tros_look_2026-12-26.tsv`; at four of the five `tros` the o is open at the top and the reader was unsure).

## 6. Counting

- A sign over a group cancels it (`KEY_V9C.md`); over a plain number it marks the number. More of both were found on the images of the
  other letters (*15 dias*, *80 nauios*, *800 y 75 mil reales*). Passages the clerk struck out are no longer counted as unread.
- **Slips.** A word counts only if its values spell it in the spelling of the time; a word the clerk wrote wrongly is a hole even when the sentence shows what was meant.
- `scripts/combine_copies.py` counts the text of 2 Jan 1675 once: a word is read if at least one copy gives it by key values alone.
- **Line ends in the gutter, letters of 13 Feb and 8 May 1675.** Two blind readers listed every shape the ink allows at 47 line-end places, and copied again 16 whole lines, those
  we had corrected on the image (`edge_look_2414.tsv`). The rule was fixed first: a cut sign that has another possible shape with another value stays a hole. They are still holes in the
  count. Given the one shape on their lists that makes sense, the letter of 13 Feb would be 244 of 250 (0.976) and that of 8 May 285 of 297 (0.960, with *mejores* at 275L l13, where two more readers left the sign open between en and em). This is the second figure, not the count.
- **The sign `t` has no value.** Two places want *un* (*unos*, *quan*, 13 Sep 1673), and one translation has *unas*, but blind readers saw a different shape at the translated place
  (`t_test.tsv`), so *unos* and *quan* stay holes. The three `t` that translations pass over are the ordinary blank barred c.

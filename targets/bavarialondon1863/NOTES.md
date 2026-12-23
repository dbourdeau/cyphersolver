# Bavarian telegraph code, London legation, 1862-1871 (BayHStA, Gesandtschaft London 348, 349, 358, 359): partial key rebuilt from the glosses of the time

Status: the three telegrams of 1863 were **already solved at the time**: the legation wrote the clear text between the lines. The telegram of 10 July 1871 has no gloss and is **decoded, not read**. New here are the transcriptions and **one partial key for all years, rebuilt from the glosses**. No new reading is claimed; no write-up.

Contributed by Brice Dudout, with Claude agents. No person has checked the transcriptions or the key against the images.

## Documents

Four telegrams. Three are from Baron Schrenck, minister at Munich, to the Bavarian legation in London, on forms of the Submarine Telegraph Company, in the legation's political correspondence of 1863 (Bayerisches Hauptstaatsarchiv, Gesandtschaft London 349, 468 images looked through; no other cipher seen).

| Id | Image | Date | Groups | Distinct | Clear text of the time |
|---|---|---|---|---|---|
| l070 | 70 | 19 Feb 1863 | 62 (same count on the form) | 56 | two groups without a gloss |
| l146 | 146 | 15 Mar 1863 | 68 (same count on the form) | 58 | one bar instead of a gloss |
| l156 | 156 | 27 Mar 1863 | 35 (no count on the form) | 34 | complete |
| v129-130 | London 359, 129-130 | 10 July 1871 | 103 (84 + 19) | 75 | none |

The subject of the first three is the Greek throne after the fall of King Otto in October 1862: the rights of the Bavarian dynasty, and rumours about "Monsieur Elliot", probably Henry Elliot, the British envoy sent to Greece. French texts and English translations are in `reading/`.

The fourth is from Eisenhart, secretary of the King of Bavaria (signature in clear), to Hompesch at the legation in London. It was first proposed as a target of its own, `bavarialondon1871` (pull request #3125).

## System

A code of four-figure groups (2016-4791 seen) for French words, parts of words, single letters and a few phrases (*j'ai reçu*, *les bons*). Common words have more than one group: *de* 4377 and 3689, *du* 3267 and 4285, *la* 3069 and 2273, *des* 3543 and 3839, *e* 2446, 3124 and 3413. No alphabetical order was found: four rank tests on the 117 values (by number, hundred, last two figures, last figure) give |tau| up to 0.054, p from 0.43 to 0.83.

## Key

`key.tsv` is one key for all years: group, value, number of attestations, positions, grade, note, **source**. It is a reconstruction from the glosses, not the code book. `scripts/build_key.py` writes it and the four files in `decryption/`; `--check` compares them.

| Source | Where the value was seen | Groups | Only there |
|---|---|---|---|
| `1863` | the three telegrams above (London 349), positions as piece:line.position | 122 | 54 |
| `1862` | London 348, five telegrams with glosses: images 221, 245, 312, 314, 338 | 135 | 59 |
| `1870-71` | London 358 and 359, 22 drafts with the figures over the words | 253 | 187 |

A group seen in more than one year has more than one source. Positions such as `358-250` are volume and image.

| Grade | Groups | Meaning |
|---|---|---|
| sure | 204 | seen without a doubt at two or more places, or graded sure from 1863 (two readers agree) |
| probable | 176 | seen without a doubt at one place only |
| doubtful | 9 | figures or word not certain on the scan |
| none | 3 | 2670 and 4760 have no gloss; 3644 has only a horizontal bar above it |

The 1862 and 1870-71 values have one reader, who knew the key. For the telegrams of 1863 `decryption/` gives back the text the key came from, so it is no test.

### Five values settled on the full-size scans

The two keys differed on five groups. The scans of the archive (about 4700 pixels wide) settle them:

| Group | Value | Seen on | Why |
|---|---|---|---|
| 2832 | russe | 349-156, line 2 | *Russe* with a long s, ends in e; the stroke after it is the top of an 8 below. The next group is *ll*: Russell. Seen once, so graded probable |
| 3251 | me | 349-070, 349-156, 348-221, 348-312, 348-338 (twice) | one m and an e in all six places, not *mme*; in 348-221 it is the word *me* |
| 3807 | aussi | 349-146, line 5; 348-221, line 5 | written out twice, the second time in *de faire aussi les démarches* |
| 3855 | par | 349-146, line 6; 348-221 (twice); 358-250, 351, 413, 463, 485; 359-015 | written out nine times |
| 4573 | ll | 349-146, line 8; 349-156, line 3 | two tall loops and no e before them: E-ll-io-t, Russe-ll |

`verification/fullsize/settled.tsv` has the same table in full, and `key-1863-before.tsv` the key as it stood.

### Wrong figures in the first reading of 1862 and 1870-71

The pairs of #3125 were read on images about 900 pixels wide. On the full-size scans 43 groups read differently, most often in one figure, and six words do. `verification/fullsize/changes.tsv` lists them, with the doubtful ones marked. `pairs.txt` is the new reading of all 27 images, with pairs that had been left out. The hashed files are unchanged and still hold the old figures.

2670 and 4760 stand for names. The sense ("the restoration of King ...", "Prince ..., son of Prince Luitpold") suggests King Otto and his nephew Ludwig. **This is an inference from the context; it is not in the key.**

### Not the code of the Vienna legation

The code of the Bavarian legation at Vienna (target `bavariatelegraph1863`, pull request #3053) is another table. With its 489 values, 18 London groups are covered and **0 of 18** agree; the best of 2000 permuted keys reaches 0.222. A constant shift between the two tables was tried as well: at best 6 of 12, against up to 10 for permuted keys, so there is no sign of the same book renumbered. The protocol was hashed before the transcription (local freeze, no outside time stamp). The test used the first reading; with the settled values it is still 0 of 18. Files, in French: `verification/vienna-test/`.

## Is it the same table in 1863 and 1871?

Protocol written and hashed before the drafts of 1870-71 were opened (`verification/telegram1871/PREREG.md`), 200 permuted keys. Bar: at least 10 covered groups, score at least 0.85 and at least 0.30 above the best permuted key. The freeze is **local only**, without an outside time stamp.

| Measure | Covered | Agreeing | Best permuted key |
|---|---|---|---|
| 1. 1863 key alone against the 1870-71 pairs | 82 (34 groups) | 82 | 0.220 |
| 2. Main: frozen key (270 groups) against two held-out drafts | 22 (21 groups) | 22 | 0.091 |

Rerun from `verification/telegram1871/`: `python3 mesure.py 1 construction.txt`, `python3 mesure.py 2 controle.txt`.

These numbers rest on the first reading, with its wrong figures. The same error was made in the drafts used to build the key and in the held-out ones (3939 for 3929, 4415 for 4115), so those agreements hold for the corrected figures too. The same script on the corrected pairs gives 94 of 95 (the one difference is *un* / *une*, group 3798) and 31 of 31. **That run is after the fact and is not a second measure**: the reader knew the key and the result.

The test bears on the key. **The words of the 1871 telegram are not measured**: no clear text of it is known.

## The telegram of 10 July 1871

| Key | Groups with a value, of 103 |
|---|---|
| frozen key of 22 December (`verification/telegram1871/decryption-frozen-key.txt`) | 51 |
| the same with three values added after the measurement (#3125) | 54 |
| `key.tsv` now (`decryption/v129-130.txt`) | 57 |

New are 2363 *et* (three places, from 358-443) and 4343 *en* (from 348-338). 3963 has lost its value: *dispositions* in 358-412 looks like 3903 on the full-size scan. 46 groups, 38 distinct, have no value.

It can be followed in places only: "… si … prince … de ne pas ven… pour … de la … des … serait pas …", "… de faire … cela au prince … mais agi-se-z avec grande … dans cette …". An inference, not a reading: the King may want the Crown Prince of Prussia, then perhaps in England, not to come, and Hompesch to act with discretion. This has not been checked against a source. `reading/v129-130.md` has the annotated text.

Hypotheses, none established: 2640 Munich; 3005 *jour*; 3534 *rentrée* or *entrée*; 2187 *troupes*; 3036 *ai*; 3204 *prudence*; 3015 *che* (*sache*).

## Transcription

For the three telegrams of 1863, two readings by separate Claude agents. The files of the first do not record its model. The second reader (claude-sonnet-5-6) had only the three images and did not know the first reading; its file is `verification/reader2.tsv`, with "-" put in empty note cells.

- Groups: **165 of 165** the same.
- Glosses, before any correction: **145 of 165** the same (accents, capitals and punctuation left aside).
- The 20 differences were looked at again on enlarged images by a third agent (claude-opus-5-6), who knew both readings and the sense of the text: 18 settled, 2 left doubtful (3807 and 3855, settled since). `transcription/aligned.tsv`, left as it was on 22 December, gives both readings, the value kept and the reason for every group.

The telegram of 1871 has one reader. Its 103 groups were checked again on the full-size scan, without a change, by an agent who had the first reading in hand. That is not a blind second reading.

## Transcription doubts

- 3807, 3855 (l146) and 2832 (l156) - settled on 23 December 2026, see "Five values settled".
- 3798 (l156, line 1, fifth group) - read: un; checked: image, second reader; the image can also be read "une".
- 3214 and 3455 (l146, line 4) - read: na, u; checked: image, second reader; second reader has ta, o; the name Ber-na-u is not identified, so the sense does not help.
- 3647 (l146, line 6, fifth group) - read: cour; checked: image, decode; the end of the gloss is struck out.
- 3650 (l070, line 9, first group) - read: 3650; checked: image, second reader; the last figure could be 3 or 8 for the second reader.
- 4760 (l070, line 7, first group) - read: 4760; checked: image, second reader; the last figure could be 8 for the second reader.
- 2513 (l156, line 1, fourth group) - read: 2513; checked: image, second reader; the third figure could be 6 for the second reader.
- the other differences between the readers - read: as in `transcription/aligned.tsv`; checked: image, second reader; reason in the last column.

## Prior work

Searched on 22 December 2026: this repository (catalogue, leads, targets, open and closed pull requests), and the web in four queries. No key, edition or study of these telegrams or of this code was found. DECODE and Cryptiana were searched on the same day for `bavariatelegraph1863` (its NOTES.md, pull request #3053): the archive, the legations, Schrenck and the year 1863 gave nothing on a Bavarian telegraph code (DECODE lists 154 records for "Bavaria", none dated 1863). No separate search was made there for the London volume by name. Not opened: Barbara Jelavich, "Russia, Bavaria and the Greek Revolution of 1862/1863", *Balkan Studies* 1961, which may quote the correspondence.

For the telegram of 1871, searched on 22 December 2026: this repository, the hcportal register (2184 records), the web, the DECODE public record list (Hompesch, Eisenhart, "Gesandtschaft London", "Bayerisches Hauptstaatsarchiv"; only list rows were read) and the article index of Cryptiana with its page on the codes of the time of Napoleon III. Nothing on this telegram. Not opened: Kobell, the papers of the Cabinet of Ludwig II, the Crown Prince's diary for 1871, Böhm.

## Remaining gaps

- 2670 and 4760: no gloss. 2670 stands without one in 348-312 too (*la restauration du [2670] est jugé impraticable*), which fits a name.
- v129-130: 46 of 103 groups without a value. More glossed drafts in London 348-359 would help; the volumes are not exhausted.
- 3087 (*le*) and 2214 (*royal*) rest on context only and are not in the key.
- v129-130: a second, blind reading is owed.
- Hompesch's letter to Eisenhart of 9 July 1871 is mentioned at 359 v131; its draft has not been looked for.
- The rest of the code: the volume has clear drafts of telegrams from London to Munich (images 27, 31, 37, 81, 83, 85-86, 132-133, 144-145, 157, 166-167, 173, 195-196). If their enciphered copies survive at Munich, they would extend the key. Shelfmark not found.

## Images

The first reading of 1863 used images 1800 pixels wide supplied by Brice Dudout. The full-size scans come from the public image service of the Bavarian state archives (gda.bayern.de), found through the Deutsche Digitale Bibliothek, which marks these volumes CC0. No image is in this repository.

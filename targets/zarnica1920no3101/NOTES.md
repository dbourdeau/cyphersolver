# Odesa Cheka to Stalin, Rakovsky, Mantsev, Dzerzhinsky and Chicherin, ZARNICA telegram no. 3101, 3 May 1920

Status: in progress. Read in part from the decipherment made by the Polish Cipher Bureau in 1920: 56 of 79 words (70.9%) stand whole in the cipher as received.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.653, part 4, [PDF pp. 37-39](https://web.archive.org/web/20200703192750id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_4.pdf#page=37). Catalogue 9582.
Three sheets of teleprinter strips, sent on from Zhytomyr to Lt Kowalewski in Warsaw. The heading in clear names the
addressees; the end in clear gives the date, no. 3101 and "redeus" (Stanislav Redens).

- `transcription.txt`: 158 groups of five digits, three of them broken. The letter r between groups is a separator.
- `typed_text.txt`: the Bureau's typed Russian text, "Zarnica No 8", Warsaw, 9 August 1920, I.301.8.649, part 6, [PDF p. 63](https://web.archive.org/web/20200703172739id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_649_6.pdf#page=63).

## Key

`key.tsv`: two digits for a letter or a syllable, 85 for a space. The Bureau's own values, from its pencil interlinear on
another telegram, ZARNICA no. 9, I.301.8.655, part 5, [PDF p. 23](https://web.archive.org/web/20200704035623id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_5.pdf#page=23). Two values rest on the typed text of this telegram alone: 36 ба, 71 ии.
Five other telegrams (issue #5488 and pull request #5487, 30 December 2026) confirm 03 ча and 95 бе, correct 07 to лу (it was
set as ш from one word here, ПРО[07]У, where 67 was received as 07) and 19 to об (the interlinear has к over an 18
received as 19), and add 13 values; 46 and 76 stand in one of them only. 37 is open. `python decode.py` applies all values
but 36 and 71 and checks `decryption.txt`.

## Reading

`reading.tsv` has the 79 words with their pairs as received; `reading.md` and `translation.md` give the sentences.

| Count | Words |
|---|---|
| As received, values from the interlinear or from other telegrams (the count used here) | 56 of 79 (70.9%) |
| As received, values from the interlinear only (the count before issue #5488) | 52 of 79 (65.8%) |
| Holes: a damaged group or word space, one of the two values set from the typed text, or lost letters | 23 |

The four added words are НАЧАЛЬНИК (twice), БЕРЕГОВЫХ and ЧАСА.

The contributor compares 76 words: 55 as received, 62 with the five values, 76 after ten repaired groups. The review ran
the contributor's script and got the same figures. The three words of difference from 55 are ТРИ, sent twice as РИ, and ПРИКАЗ(Ы), whose last digit is lost: holes here.

Ten groups are repaired in the reading: 51197 as 52197, 11861 as 11961, 74156 as 84156, 12763 as 12783, 85963 as 85973,
73195 as 73185, 75743 as 85773, 62611 as 52611, 75854 as 31854, 798.. as 70098. Group 23098 was sent twice running. In a
separate check from the same transcription, a second AI reader of the contributor's made the first eight and not the last two.

## What the telegram says

The chief of staff of a division and head of the garrison, Fiyalkovsky, ordered the town commandant to apologise to the
French command for a shot fired at the French warship La Scarpe; on 3 May the ship was received in port with a guard and
the anthem. The writer asks whether the head of a garrison may give such orders. The port is not named. The contributor
points to a French letter of 8 May 1920 (Documents diplomatiques français 1920, vol. I, no. 455) on La Scarpe under fire at
Ochakov; whether it is the same event is open. The review has not checked that letter.

## Remaining gaps

- Two key values (36, 71) rest on the typed text of this telegram - blocker: no-key-material; the five other telegrams of pull request #5487 have no whole word with them.
- Repaired groups and broken digits - blocker: workable; the review compared sheet 2 (PDF p. 38) with the transcription: every group agrees, so the five repaired groups there are errors of the strips. Sheets 1 and 3 are not compared.
- About three groups lost to interference, and two broken pairs before ДИВИЗИИ - blocker: illegible; no second reception known.

## Escalation

- [x] siblings - the interlinear on ZARNICA no. 9 gives the key; five other ZARNICA telegrams used for the values (issue #5488).
- [x] clear-pages - heading and end in clear transcribed.
- [x] known-keys - the Bureau's table.
- [ ] print - no publication found by the contributor on the web; printed Soviet collections not checked.
- [x] key-rebuild - not needed, the key is the Bureau's.
- [ ] retry - the damaged groups on PDF pp. 37 and 39 to be looked at on the scan again.

## Credit

The Polish Cipher Bureau, 1920: key and decipherment (typed text signed by Lt Kowalewski). Andrew Sabo (Sydney), with
Claude: transcription, decode, comparison, reading and translation (issue #3844, 25 December 2026; text CC BY 4.0, code
MIT). Craig Vander Galien, with Gemini and Claude: key
corrected (issue #5488, 30 December 2026). Daniel Bourdeau and Cyphersolver: catalogue entry, and the match of cipher, key and typed text on 23 December 2026
(`research/hunt_2026-12-23/wbh_z1`). The scans belong to the archive and are not licensed with this folder.

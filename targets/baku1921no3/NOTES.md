# Kaspij radio no. 3 to or from Baku, 3–4 January 1921

**Status: decoded, not read.** The partial Kaspij table published in [targets/kaspij1920](../kaspij1920/NOTES.md) applies to this message unchanged. The output looks like a report on radio contact, city by city, with a rating for each group of cities. No human has checked the transcriptions, the Russian or the English. No reading is claimed and nothing enters a reading total.

This is catalogue entry 9548. It has its own folder because the replay, count and manifest in kaspij1920 are fixed to its ten documents. [kaspij1921](../kaspij1921/NOTES.md) set the same precedent for a later Kaspij message.

## Document

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.665. Two Polish receptions of one message.

- **Station 14**, [part 2 PDF p. 93](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=93), folio 232. No. 3, 133 groups announced, 4/1 at 17.10, received 5/1 at 03.35. 113 fields transcribed.
- **Station 11**, [part 4 PDF pp. 18–20](https://web.archive.org/web/20200703133211id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_4.pdf#page=18), folios 438–440. No. 3, 123 groups announced, 4/1 at 17.06, "z baku", clear date 3/1 1921, received 4/1 at 19.50. 116 fields transcribed.

The headings disagree on the group count and give the route differently (asa to aza on one, aza and asa with "z baku", from Baku, on the other). The direction is left open. In field order, 57 fields are identical in the two transcriptions. They are kept apart. No composite text is proposed.

## Key and method

[key.tsv](key.tsv) is a byte copy of the kaspij1920 table, which Craig Vander Galien rebuilt from the interlinear Russian of the Polish Cipher Bureau. It has 25 letter values. No value was added, removed or changed here.

Join the figures and read successive pairs. unpaired() from kaspij1920 chooses the isolated digits by pair membership, without letters. That gives singles at digits 11 and 564 of station 14, and 185, 308, 437 and 578 of station 11. A lone х after a rating is the 20 of the separator 14 20 and is left out of the word count.

## What comes out

Station 14 gives 10 of 40 estimated words exactly: по, Владимир, Симбирск, Самара, Саратов, Обдорск, Киев, Ростов, Дон, и; 13 with George Lasry's verified pair values (отлично, Архангельск, Севастополь; see the verification below). Station 11 gives 12 of 41 (13 with отлично): по, года, Москва, Владимир, Самара, Петроград, Батум, Киев, Дон, Оренбург, Николаев, и. Word divisions are editorial. Any repair costs the whole word.

The three rating words, отлично, хорошо and удовлетворительно, are damaged in both copies. The opening [состояние] [радиосвязи] is a repair in both. The dates and the passage before Вологда are unread. The [Форт] and [Уфа] proposals rest on 14 as ф, which the table leaves open.

[Station 14 figures](s14.txt) · [raw](s14-raw.tsv) · [words](s14-words.tsv) · [Russian draft](s14-ru.txt) · [English draft](s14-en.txt)

[Station 11 figures](s11.txt) · [raw](s11-raw.tsv) · [words](s11-words.tsv) · [Russian draft](s11-ru.txt) · [English draft](s11-en.txt)

## Measurement, 22 December 2026

One measurement, on station 14, with docs/_validate.py and the Russian adapter of kaspij1920. 225 pairs read, 59 unread. Scores are mean log probability per letter.

| Text | Score |
|---|---|
| Station 14 with the published table | −2.958 |
| 200 random permutations of the table | mean −5.674, sd 0.354, best −4.901 (z 7.7) |
| 6 tables fitted to shuffled text | mean −3.576, sd 0.069, best −3.464 (z 9.0) |

Verdict: pass. The negative control returns underdetermined, not pass. Station 11 was decoded for comparison and not tested.

**The freeze was local only.** The [protocol](PREREG.md) (in French, SHA-256 9508135b87a14e0598fabe792d392f6f21a4ddbe3333fd112c66f32723a8d8f6) was hashed before the images were opened, and the transcriptions (station 14 ff9dd4466293db6bb50c4954771ec3563524c239eff7ad25dff50e78e44bce13) before the table was applied. Neither hash left the machine before the measurement. There was no pushed commit, RFC 3161 stamp or issue comment, so this does not meet the repository's holdout convention, and no outside party can confirm the order of events. The first launch stopped on an import error under an old Python before any output. The script was not changed. The word ledgers and drafts were written after the measurement.

Run `python targets/baku1921no3/replay.py` for the output, counts and hashes. Add `--validate` to repeat the test.

## Transcription doubts

- Station 14, fields with a dot on the sheet - read: 039?1, 62?51, ?7199, ?37?7, 9?493, ?9???, 9552? and ?4066. Checked: image, transcription. One pass. Each dot is kept as ?.
- Station 14, field 86 - read: 515937. Checked: image, transcription. Six figures, the last ones crowded or overwritten. Kept as six.
- Station 14, fields 68 and 87 - read: 05085 and 37193 at the overwritten figures. Checked: image, transcription. Both agree with station 11.
- Station 11, fields 1 and 39 - read: 859382 and 805401. Checked: image, transcription. Six figures on the sheet. The first may be a false start of 85938.
- Station 11, p. 19 - read: ??478 and 7121?. Checked: image, transcription. Dots on the sheet kept as ?.

Each text was transcribed once by one AI model. There was no second independent pass.

## Bureau pencil

Faint Russian pencil runs under the first fields of station 11, p. 18, and stops at 59669. It seems to include радиосвязи. The Bureau had therefore started on this message. On 22 December 2026 all 140 pages of part 3, where most of its workings are kept, were searched as thumbnails, with nine likely pages opened at readable size. No working or translation of no. 3 was found. Whether the Bureau finished it elsewhere is not known. See [PRIOR_ART.md](PRIOR_ART.md).

## What is open

- A human check of both transcriptions and of the Russian.
- The dates, and the passage between the date and Вологда. George Lasry reads them ("с 15 декабря по 1 января 21 года"), but on figure letters (кш, кжкш) and bracketed values that no table here confirms.
- A comparison with [132/op of 16 December 1920, part 3 pp. 135–136](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=135), which shares runs of groups with no. 3.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts are of our reading; the verified part of his is counted since the check below.

- CAW-WBH, I.301.8.665/2, p. 93, 4 January 1921, 17.10: https://www.ww1ciphers.com/m/15216 (Groups read: site 113 of 113; Cyphersolver about 10 of 40 words). Credit asked: Modern decryption by George Lasry, December 2026, after a partial decoding by Brice Dudout (Cyphersolver, 22 December 2026) with the Kaspij table of Craig Vander Galien

## Verification of George Lasry's readings (30 December 2026)

His reading of station 14 (ww1ciphers m/15216) was checked word by word against our `s14.txt`, `key.tsv` and our
pair alignment (`lasry_verification.tsv`, `lasry_verification.md`). His 113 groups are ours.

- Pair values verified by consistency (two or more places that make sense, no clash with `key.tsv`): 08 ч (отлично,
  Челябинск, двоеточие; bureau glosses ч=2), 48 ш (хорошо and the figure letters; gloss ш=1), 65 ь (Казань,
  Архангельск, Севастополь, удовлетворительно; gloss ь=1), 69 е (двоеточие, Смоленск, Севастополь). `replay.py`
  applies them (`LASRY`) to the letters of both receptions; the pair alignment still uses `key.tsv` alone.
- Not verified: 14 ф (one letter place, Уфа; our table reads 14 only inside the separator 14 20); 92 о in
  удовлетворительно (against `key.tsv` 92 = а); every letter he brackets, which also disagree between places
  (95 м and с, 91 о, б and а, 88 л and у); the dates, which rest on figure letters with no table.
- Words: station 14, ours 10 of 40; his claim 113 of 113 groups; verified 3 more (отлично, Архангельск, Севастополь):
  13 of 40 (0.325). Station 11: 12 -> 13 of 41 (отлично). Both stay decoded, not read: the opening, the dates and 15
  of 25 city names still need repairs. No fraction_read is measured for this target.


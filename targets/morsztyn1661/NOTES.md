# morsztyn1661: Jan Andrzej Morsztyn to Jerzy Sebastian Lubomirski, [Kraków, between 25 December 1660 and 22 January 1661], deciphered at the time (DECODE R7518; lead 441)

Status: already solved (deciphered at the time, printed in 2002). 16 of 16 cipher words are given by the key rebuilt from the decipherment of the time.
This letter was deciphered when it was received, and its words are printed solved in the 2002 edition. What this
folder adds is the transcription with its marks, the key table as far as the letter shows it, and the explanation.

**Result first.**
- Two short cipher passages, 52 groups, 16 words. Every group carries a gloss of the time, and the key built from the
  glosses gives every word: "He himself, however, **signed** only **the first script**, as all are now **admitted**"
  and "A few hours ago **Bogusław sent to me** that if it should **ever** come **to war, he will at once come over to
  us**; in this I ask for secrecy."
- The key differs from the one of R7517 (`targets/morsztyn1660`): neither reads the other.
- In this letter Morsztyn says that his earlier letters use "the cipher that Father Woiński left your lordship, in two
  kinds" (*Cyfra ta iest ktorą JmX. Woinski dwoiaką WMMMPanu zostawił*). The 2002 edition identifies Woiński as
  Stanisław Jan Wojeński, archdeacon of Pilica, Lubomirski's confidant (note to no. 121).

**Prior readers.** The glossator of the time deciphered every group (the hand of the interlinear words). Stefania
Ochmann-Staniszewska, *Listy Jana Andrzeja Morstina* (Wrocław 2002), no. 121, pp. 185-186, prints the letter from the
autograph and the copy Biblioteka PAN w Krakowie MS 1065, pp. 185-186, with all the cipher passages solved, and dates it
between 25 December 1660 and 22 January 1661. Nothing in our reading is new; the edition prints the numbers without
most of their marks.

Related: `targets/morsztyn1660` (R7517, 1660, another key), `targets/lubomirski1663` (R7519, 1663, another key).

## Document
Archiwum Narodowe w Krakowie, Archiwum Sanguszków, teka 247/13, ff. 161-163, DECODE record R7518 (2 images). Morsztyn's
own hand, signed "Morstin Ref. Kor." (Referendarz Koronny). One cipher passage at the foot of page 1 (runs 1.1-1.4, 22 groups)
and one on page 2 (runs 2.1-2.4, 30 groups); groups are divided by vertical strokes. The archive's images are not
shipped here.

## How the cipher works
Two-digit numbers, each with or without a mark. Plain numbers are letters: the glossed ones fit a 24-letter alphabet
without ą and ę at 22-45 (e 26, l 32, n 34, o 35, p 36, r 38, s 39, t 40, w 42, y 44, z 45) and a second run of the
same alphabet at 02-13 and 46-57 (l 12, m 13, n 46, r 50, s 51, u 53, w 54). Four plain values are glossed outside that
order: 17 d, 18 b, 81 o, 60 *ad*. Two dots, a bar or a wedge make a syllable: ¨12 cri, ¨17 ła, ¨24 mi, ¨27 na, ¨29 ni,
¨41 pi, ¨42 po, ¨46 przy, ¨54 ra, ¨64 sa, ¨81 szy, ¨95 tu; ¯29 dy, ¯30 do, ¯48 dzie, ¯67 gu, ¯92 ki; ^24 wo, ^33 za.

Worked example, run 2.4:

| 35 | 46 | ^33 | ¨54 | 45 | ¯30 | ¨27 | 39 | ¨46 | ¯48 |
|---|---|---|---|---|---|---|---|---|---|
| o | n | za | ra | z | do | na | s | przy | dzie |

*on zaraz do nas przydzie*, "he will at once come over to us". The glossator wrote it as *on zaraz przydzie do nas*.

`key/key.tsv` holds only the values the glosses give. The rest of the table is not needed for this letter and is not
filled in here.

## What was happening
- The letter's clear text (our reading, and the edition): the council's resolution is sent by the Chancellor; a
  "dictatorial" power is sent to Lubomirski for the war; the court leaves Kraków on 22 January for Częstochowa and
  Jarosław, for the Ruthenian convocation of 26 February; dietines on 28 March, the Sejm on 2 May. The King and Queen
  ask him to come to the convocation with Chmielnicki and his colonels, and to attend the dietine, without which "the
  business of the election" would go badly.
- Bogusław Radziwiłł, named in the cipher, was Lithuanian Master of the Horse (edition, note 14 to no. 121). The
  Elector of Brandenburg had seized three posts and couriers, and his envoy Hoverbeck would not discuss it (clear text).
- The election in question is the Queen's plan to have a successor elected in the King's lifetime, which the Sejm of
  1661 rejected (edition, introduction, pp. 16-19).

## Transcription
`transcription/R7518.txt`: 52 groups with the gloss of each run. The first reader transcribed all of them; a second
agent transcribed runs 2.1-2.4 (30 groups) blind from the images, as a random sample. The digits agree throughout. The
marks the blind reader did not record (¨46 in 2.1, ^24 in 2.3, ^33 in 2.4) sit under gloss ink; see Transcription doubts.
`scripts/count.py` decodes each run and compares it with the gloss (`test/count_output.txt`): every run gives the
gloss's letters, except that the cipher writes *mni* for *mnie* (¨29 is *ni*, used also for *nie*) and puts *do nas*
before *przydzie*.

## Reading
`reading/reading.pl.md` (the letter, cipher in bold), `reading/translation.en.md`, `reading/decryption.txt` (the key's
output), `reading/reading_lines.txt` (cipher spelling, for `docs/_replay.py`: 16 of 16 words exact).

## Remaining gaps
- none: every cipher word is given by the key; the doubtful marks below do not change a word.

## Escalation
- [x] siblings: R7517 and R7519 of the same file (other keys); nos. 119 and 120 of the 2002 edition (same period; no. 119 appears to use this key, no. 120 another) are known only from the print here.
- [x] clear-pages: the glosses are the decipherment of the time; the edition's brackets give the same words from the copy.
- [n/a] known-keys: the letter carries its own decipherment of the time, so no outside key is needed.
- [x] print: Ochmann-Staniszewska 2002, no. 121, read on the page.
- [n/a] key-rebuild: every group is glossed; the key is the glosses' table.
- [n/a] retry: nothing is unread.

## Transcription doubts
- ¨46 (run 2.1, *przysłał*) - read: ¨46 (przy); checked: image, decode, transcription; two blobs at the foot of the gloss letter P; the blind reader gave 46 with no mark. The gloss gives *przy*.
- ^24 (run 2.3, *woyni*) - read: ^24 (wo); checked: image, decode, transcription; a stroke over 24 cannot be told apart from the W of the gloss *Wojny*; the blind reader gave no mark. The gloss gives *wo*.
- ^33 (run 2.4, *zaraz*) - read: ^33 (za); checked: image, decode, transcription; a caret stands over 33 inside the gloss line; the blind reader took it for part of the gloss. The gloss gives *za*.
- 26 (run 2.3, *kiedy*) - read: 26 (e); checked: image, decode, transcription; the second digit is small and raised, like the writer's 0; both readers and the print give 26; 26 is e in run 1.1 too. The gloss gives *e*.
- 39 (run 2.1) and ¯30 (runs 2.1, 2.4) - read: 39, ¯30; checked: image, decode, transcription; 39 (s) and ¯30 (do) give the gloss's letters; gloss strokes cross the second digits; both readers read 39 and 30.
- 18 (run 2.2, *Bogusław*) - read: 18 (b); checked: image, decode, transcription; the 1 is lost in the flourish of the gloss; both readers give 18; the print has 18.

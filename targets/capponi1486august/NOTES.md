# Piero Capponi to Lorenzo de' Medici, 2 and 14 August 1486 (ASF, MAP XLIII, docs. 10 and 12)

Status: read in part, open avenues. 970 of 1047 cipher words (92.6%): doc. 10 457 of 496 (92.1%), doc. 12 513 of 551 (93.1%).
Key state: recovered (Gabbrielli, volume 1, key 24, with five signs added from the sense).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 2555 (doc. 10, cc. 22r-22v, [scan](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56223)) and 2556 (doc. 12, cc. 26r-27r, [scan](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56231)). Capponi was the commissioner of Florence with the army of the League in the war of the barons of Naples. The letter of 22 June 1486 (doc. 8) is in another cipher, key 21: see `targets/capponi1486`.

[Signs, doc. 10](transcription_doc10.txt) · [signs, doc. 12](transcription_doc12.txt) · [key](key.tsv) · [script](decode.py) · [output 10](decryption_doc10.txt) · [output 12](decryption_doc12.txt) · [Italian 10](reading_doc10.md) · [Italian 12](reading_doc12.md) · [English 10](translation_doc10.md) · [English 12](translation_doc12.md)

## What they say

**2 August.** The Duke of Calabria begs Lorenzo not to let "that heretic" go. Lorenzo must say yes or no: "se direte di sì, il grado fia vostro; se direte di no, il carico fia publico". In every dispute Florence is put in the wrong, because the great contracts made in Naples "danno opinione che la cità nostra [habbi] le mura d'oro". The duke says that Capponi is the reason why he did not take the pope. Men-at-arms are running away, and money must come at once.

**14 August.** King Ferrante will not give Nola unless the holder swears never to be against him. Capponi would give it to the son: "li huomini si tengono meglio per amore che per forza". On Sarzana "il tempo sarebe hora, perché habiamo l'arme in mano"; if Lorenzo waits, Milan and the king should first pledge their help. Capponi excuses himself: his charge is to carry out "et non di consigliare".

The heretic is not named. The contributor takes ‹M~› for Niccolò Orsini, count of Pitigliano and Nola, and ‹NU› for Genoa, from the sense; the readings leave both open.

## History of the work

- Brice Dudout (#610) listed Gabbrielli's key sheets. Malcolm McBratney (PR #1178) named key 24 for both letters.
- Andrew Beling (PR #1367) read passages of c. 22r and two lines of c. 26v: [research/capponi_1486_august_passages](../../research/capponi_1486_august_passages/README.md).
- Vincent Johansson, with Google Gemini (issue #4289, 26 December 2026): all 72 lines. Second look at the images on 27 December: about 50 signs corrected on c. 22r lines 7-15, c. 27r lines 2-6, c. 26r and c. 26v, and six places of the English. On c. 22r line 8 a sign left out before (`tt`) gives *tronbetto* (trombetto, a trumpeter or herald, or a name), later on 27 December; the event is not identified.

## The key

Key 24 of volume 1 of P. D. Gabbrielli's keys, "an. 1486, Capponius Petrus" (Yale, Ilardi microfilm 58, frame 58-28, [doi:10.60600/YU/XKVOWE](https://doi.org/10.60600/YU/XKVOWE), CC0). 113 of its signs are used here. The clear postscript of 2 August says "Questa è scripta con la Ciffra de' Dieci", and the sheet cites the files of the Ten.

- Five signs are not on the sheet: `3^s` fi (8 times), `B^o` iu (3), `LOOP` d (9), `LOOP2` n (2) and `A^o` io (10). They count as read. As gaps they would give about 89.5%.
- `A^o` was first copied as `Lo`, the sign for "Signorie Vostre" on the sheet. The contributor compared the shapes: in the letters it is a pointed capital A with a small o above; on the sheet it is a stroke with a loop and a small o below.
- `o/^o` (c. 22r lines 12-14, three times), a small circle with a slanting bar, is not on the sheet. The sentences are complete without it, so it may be a null. It counts as a gap.
- One shape stands for i and for fa, and one for ca and for d. The transcription separates them by the sense.

## Checks in the review (26 December 2026)

- The key gives the contributor's output on all 72 lines (first version: 2,734 signs, 2,679 of them on the sheet; corrected version: 2,735 and 2,664).
- Its 114 values are the same as in the separate copy of key 24 in `targets/lorenzo1485/attempt_fauxnatty/second_reading/key24.tsv`.
- Model `it-cinquecento`, word signs left out: -2.02 per letter (doc. 10) and -1.94 (doc. 12). Best of 300 tables shuffled within their classes: -3.38 and -3.45.
- The words were divided again so that every letter of the key output is kept. A word that needs a change is a gap.
- These scores are from the first version. The corrected lines were decoded and counted again on 26 December.
- Not compared with the scans: the terms of the archive do not allow us to download them. No person has checked the signs or the reading.

## Transcription doubts

- `9` / `q` - read: i or fa by the sense; checked: image seen by the contributor only (ASF server did not answer us), decode; one shape on the sheet
- `xd` / `x` - read: d or ca by the sense; checked: image seen by the contributor only (ASF server did not answer us), decode; one shape on the sheet
- `[?plain_5]`, `[?invT]`, `[?9_or_3_crease]`, `[?10_bare]` (doc. 10) - read: nothing; checked: image seen by the contributor only (ASF server did not answer us), decode; the contributor could not name them

## Remaining gaps

- Places that still give no sense (c. 22r lines 9, 11 and 15, the end of c. 27r line 5) and words with a slip - blocker: illegible; read twice on the images by the contributor
- Signs for names with no value (M~, H~, M^a, o/^o, K, S, Z^a and those used once) - blocker: no-key-material; not on key 24

## Escalation

- [x] siblings: docs. 3, 6, 8 and 13 of the same filza are in the cipher of key 21; MAP LXXII doc. 216 shares key 24 and some of the signs that are not on the sheet
- [x] clear-pages: no decipherment on the leaves (catalogue check of 13 November 2026)
- [x] known-keys: key 24 is the key
- [x] print: Tomokiyo, DECODE, Pontieri (prints only the glossed letters) and Vito 2025 searched on 13 November 2026, one web search on 26 December: no reading; the notes of Lorenzo's Lettere, vols. 7-9, were not seen
- [x] key-rebuild: five signs added from the sense
- [x] retry: second reading of the weak lines on the images (contributor, 27 December 2026)

## Open avenues

1. Compare the signs for names with MAP LXXII doc. 216 and other letters in key 24.

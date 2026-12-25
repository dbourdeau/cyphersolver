# eck1532aug: Leonhard von Eck to Landgrave Philipp of Hesse, 26 August and 8 September 1532 (Eck's third key)

Status: read in part, open avenues

Catalogue 563 (the Eck cipher letters of HStAM 3 Nr. 1450); this folder covers the two letters in Eck's third key.
Two cipher letters of Leonhard von Eck (c. 1480-1550), chancellor of the dukes Wilhelm IV and Ludwig X of Bavaria,
to Landgrave Philipp of Hesse:

- 26 August 1532, Hessisches Staatsarchiv Marburg (HStAM), Best. 3 Nr. 1450, f. 113r-113v (images 0120 right page,
  0121 left page). f. 113r is cipher throughout (27 lines); f. 113v has seven more cipher lines, then a block in
  clear with code signs, then a block in clear with cipher words, ending "Datum 26 Augusti" in clear.
- 8 September 1532, same volume, f. 123r (image 0129 right page): 27 lines of cipher with a few clear words
  ("pro secundo", "mutatis mutandis", "v.") and the clear date "Datum 8 Septembris". A later hand wrote "Sept 8"
  above.

Images: https://digitalisate-he.arcinsys.de/hstam/3/1450/hstam_3_nr_1450_0120.jpg (and _0121, _0129); key sheet
https://digitalisate-he.arcinsys.de/hstam/3/1452/hstam_3_nr_1452_0056.jpg (and _0055).

## The key: a third Eck key, not the sheet of 11 February 1532

The signs are not those of the key sheet of 11 February 1532 (`targets/eck1532`, the letter of 8 December 1532)
nor of the March 1532 key (eck1532mar, worked in a separate folder): a different set of homophones, with word
division kept. The hessen lane of the 24 Dec 2026 hunt (an AI agent lane of this project, not a person;
`research/hunt_2026-12-24/hessen/held.json` in the hunt checkout) recovered the values first from two words glossed
above the first line of f. 113r ("welher gestalt") and from the ciphertext, and then found the archive's key sheet:
the sheet headed "das alte ..." filed under 2 July 1533 in HStAM 3 Nr. 1452, images 55 and 56 (two copies; image 56
is the clearer), with letters, double letters, word signs, persons and a row of nulls. The lane checked its values
against the sheet sign for sign.

This folder transcribed the sheet afresh (key.tsv: 82 entries from the sheet; its null row is not entered) and both letters sign by sign. Every
letter value used in the letters is on the sheet. Two signs that occur in the letters are not on it:

- a large θ (circle with a bar), six times, always where the sense needs **Wirtenberg** (the sheet's small θ is y,
  and y never fits there);
- a hand-like sign, thirteen times, always where the sense needs **E.f.g.** (Euer fürstliche Gnaden).

Both values come from context; key.tsv marks them so. The sheet's G1 (two slanted strokes with a bar) looks like a
#; the letters use it before k where later spelling has ck ("practigk", "schigken", "Megkelburg", "Tenmargk",
"Praunschweigk"): kept as the key gives it, as the clerk's gk spelling.

Image terms: HLA Verwaltungskostenordnung (landesarchiv.hessen.de/nutzen-forschen/kosten-gebuehren/verwaltungskosten-hla)
Nr. 445: use and reuse of reproductions published on the internet for non-commercial purposes is free of charge.
Credit: Hessisches Staatsarchiv Marburg, Best. 3 Nr. 1450 f. 113r (image 0120), via Arcinsys Hessen (and likewise
for the other images), as on docs/eck1532.html.

## Prior art

Nothing printed reads these letters.

- Wille, *Philipp der Großmüthige von Hessen und die Restitution Ulrichs von Wirtemberg* (1882): full OCR searched.
  It cites "Eck an Philipp, 25. August 1532" and a letter of "13. September 1532 (Nuremberg)" with contents
  different from these, and prints no Eck cipher letter (its appendix V has only Philipp's letter of 11 July 1532
  and pieces of 1534).
- Küch's calendar of the Politisches Archiv and the Arcinsys descriptions (Archivportal-D
  PPXFFW5UJVN3MKEBEKOOXV6TO5K4HY5Z): a calendar entry only, no text.
- DECODE: no record (`known.py`). Tomokiyo: nothing.
- Not checked: *Deutsche Reichstagsakten, Jüngere Reihe* 10 (Aulinger 1992, the Regensburg diet of 1532), not
  online.

## Contents

26 August: how, through Eck's son, the plan of certain princes and cities to extend the Swabian League was averted;
Alexander von der Tann will report; Philipp should have Duke Christoph of Württemberg's writings printed and brought
to the Frankfurt fair so they reach the Empire and Württemberg; a contact who knows the Württemberg country people
writes that "our party" stands well there; who among the princes should stand by Christoph at the diet; Philipp
should get the King of Denmark, Saxony, Brunswick, Lüneburg and Mecklenburg to send envoys, since France and Hungary
will ask Bavaria for support; Eck will send his opinion on how Duke Ulrich should write to certain princes. f. 113v
then reports an answer from Hungary to Saxony, Hesse and Bavaria, and that a Bavarian servant has come from
Constantinople (left 3 July) with a commission from Gritti and the promise that [King John] stays king in Hungary.

8 September: an English envoy has come to Bavaria on a credence, to stay as resident, asks Bavaria to send one to
England, and says his master has sent likewise to Saxony; Bavaria wants Philipp's advice and to know what Saxony
will do. Eck sends two draft copies: Duke Ulrich should write to the bishops of Bamberg and Eichstätt and to
Margrave Georg of Brandenburg as the first copy shows, Philipp should write to each as well, and to the
[archbishop] of Salzburg as the second copy shows.

## Method

1. Key: the lane's values (glossed words plus ciphertext, before the sheet was found), then the 1452 sheet,
   transcribed here (key.tsv).
2. Transcription by shape from the full-size scans, enlarged, with the lane's reading open beside it: this is a
   plaintext-guided transcription, not a blind one. f. 123r was rotated 2.4 degrees to level its lines.
3. Decryption: `python replay.py` (key.tsv on transcription.txt) gives decryption.txt, the unedited key output.
4. Reading (reading.md) and translation (translation.md). `python docs/_replay.py eck1532aug`: 400 counted
   cipher words, 385 exactly as the key gives them, 12 with marked letters, 3 unread, 5 holding an unread sign.
5. No second, blind transcription and no person check of the signs.

Read share (holes by words, every word with a mark or an unread sign counted as a hole): 26 August 229 cipher words,
15 holes (93.4%); 8 September 155 words, 6 holes (96.1%); together 363 of 384 words (94.5%). The replay's own
count (400 words, open-code words left out of the rate) gives 96.2%; the strict count is the one used.

## Transcription doubts

- UNR1 (f113r.L01, etli?er) - read: [ch]; checked: image, decode; an n-like sign where ch is needed, not on the sheet.
- UNR2 (f113r.L03, erstre?kt) - read: [c]; checked: image, decode; a d-like sign with a flat top, the shape of ICH.
- UNR3 (f113r.L04, end of "pundst..") - read: unread; checked: image, decode; lane also left it open.
- E3 K1 (f113r.L05, e[c]kung) - read: erstr-e[c]kung; checked: image, decode; no c sign at the line break.
- UNR4 (f113r.L09, her?zog) - read: [c]; checked: image, decode; an o with a cross, not on the sheet.
- UNR5 (f113r.L09, schri?ten) - read: [f]; checked: image, decode; a 3-like sign, not the sheet's f.
- UNR6 T1 (f113r.L13, the word after "einen") - read: unread; checked: image, decode; perhaps "rat", not settled.
- A2 LL E2 (f113r.L14, "alle") - read: alle; checked: image, decode; the double-l sign is close to R2.
- UNR7 UNR7 (f113r.L16, after "aber") - read: unread; checked: image, decode; two signs, blotted.
- A2 B1 E2 R1 (f113r.L16, "aber") - read: aber; checked: image, decode; a fifth, 3-like sign may stand before R1.
- T2 H2 A1 N2 (f113r.L07, Than) - read: Than; checked: image, decode; a trailing stroke at a blot.
- G1 E3 H1 E2 B1 T1 (f113r.L17, gehebt) - read: gehebt; checked: image, decode; H1 faint.
- S2 (f113r.L18, unser) - read: s; checked: image, decode; shape between S1 and S2.
- T1 E3 R1 (f113r.L10, end of Francforter) - read: ter; checked: image, decode; at the margin, faint.
- f113v.L01 end (peista..) - read: peista[nt]; checked: image, decode; the last letters lie in the gutter.
- f113v.L02 end (pos..) - read: pos[t]; checked: image, decode; gutter.
- f113v.L03 end (he..) - read: he[rzog]; checked: image, decode; signs crowded into the gutter.
- f113v.L05 end (unbedach..) - read: unbedach[t]; checked: image, decode; gutter.
- UNR8 (f113v.M03) - read: unread; checked: image, decode; one cipher word in the clear block.
- f113v.B06-B07 (gened.. / ?w?rerung) - read: unread; checked: image, decode; perhaps "genedige warnung", not settled.
- UNR10, UNR13, UNR14 (f123r.L01, L14, L15) - read: left out; checked: image, decode; single signs standing alone where no
  word is needed; likely nulls, but not matched to the sheet's null row.
- UNR11 (f123r.L08, i?nen) - read: i[n]nen; checked: image, decode; an ɛ-like sign.
- UNR12 (f123r.L12, bedenke?) - read: bedenke[n]; checked: image, decode; a 2-like sign with a cross where n is needed.
- UNR15 (f123r.L22, ander?n) - read: ander[e]n; checked: image, decode; a hooked sign (W1 shape) where e is needed.
- E2 for e and G1 for g (passim) - read: by context; checked: image, decode; both look like #; e.g. f123r.L09
  "hierinen" ends N2 E2 N1.
- f123r.L11 "allerlerlei" - read: kept as the key gives it; checked: image, decode; the clerk wrote "rle" twice.
- f123r.L21 "ietlichs" - read: ietlichs; checked: image, decode; the first sign (barred q) is I2 or P1; the lane had
  "heimlichs(?)".
- f123r.L22 "theten" - read: theten; checked: image, decode; T2 H1 E3 T1 E2 N1; the lane had "themen(?)".

## Remaining gaps

- f113r.L04, L13, L16: three unread words (UNR3, UNR6, UNR7) - blocker: workable; a blind second transcription or a person
  check of the enlarged signs.
- f113r.L01, L03, L09: four words with one supplied letter at a sign not on the sheet (UNR1, UNR2, UNR4, UNR5), and f113r.L05 e[c]kung, where the clerk wrote no c sign - blocker: workable;
  compare the same signs in the 1533 letters in this key (f. 95, f. 101 of Nr. 1452).
- f113v.L01, L02, L03, L05: four line ends in the gutter - blocker: needs-physical-access; the letters are in the
  binding and the scan does not show them.
- f113v.M03, B06, B07: three cipher words in the clear blocks of f. 113v - blocker: workable; a palaeographer's
  reading of the clear text around them would give the context.
- f113v middle block: the clear text was not transcribed here (only its code signs) - blocker: workable.
- f123r.L01, L08, L12, L14, L15, L22: six single signs (UNR10-UNR15) - blocker: workable; match against the sheet's null row
  on image 55 at a higher enlargement.

## Escalation

- [x] siblings: the 1452 letters of October 1533 in the same key (f. 95, images 98-99; f. 101, image 104) were named by
  the lane and not transcribed here; they are open avenues for the unsettled signs.
- [x] clear-pages: no clear copy of either letter in Nr. 1450 (the lane looked; f. 113v's clear blocks are part of
  the letter, not a copy); the only gloss is "welher gestalt" on f. 113r.
- [x] known-keys: the key sheet of 11 Feb 1532 (eck1532) and the March 1532 key do not fit; the 1452 sheet does.
- [x] print: Wille 1882 (full text), Küch / Arcinsys calendar, DECODE, Tomokiyo: nothing. RTA JR 10 not online, not
  checked.
- [ ] key-rebuild: the two context signs and UNR1-UNR15 could be checked against the October 1533 letters.
- [ ] retry: a blind second transcription of the doubtful lines.

## Open avenues

- Transcribe the October 1533 letters in this key (HStAM 3 Nr. 1452 f. 95 and f. 101, 26 October 1533): they are
  unread siblings, outside this target's counted documents, and would test the context values for Wirtenberg and
  E.f.g. and the unsettled signs.
- A blind transcription of f. 113r L01-L16 and f. 113v, and a person check of UNR1-UNR15.
- The clear text of f. 113v's middle block.

## Siblings and related folders

- `targets/eck1532` (8 December 1532): Eck's first key, the sheet of 11 February 1532 - a different cipher, with its
  own page.
- eck1532mar (March 1532 letters): Eck's second key, worked in its own folder - a different cipher.
- HStAM 3 Nr. 1452: the letters of 26 June, 1 July (glossed) and of 14 September - 1 November 1533 (with clear copies)
  were listed by the lane as in the key of images 55-56; the October letters f. 95 and f. 101 are named above.

## Credits

The key recovery from the gloss and the identification of the 1452 sheet are the hessen lane's (an AI agent of
this project's 24 Dec 2026 hunt, not a person). Transcription, key table, reading and translation in this folder:
Claude (Opus 5.5), 24 Dec 2026. No human check.

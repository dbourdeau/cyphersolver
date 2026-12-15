# sanguszko1771: Józef Sanguszko to his mother Barbara Sanguszkowa, 4 November [1768-1771], a sign cipher with its decipherment of the time (DECODE R7523; part of catalogue 444)

Status: in progress (key rebuilt from the period decipherment and passed a held-out test; cold check made 11 Dec 2026).

**Result first.** We rebuilt the key from the decipherment written between the lines by its first reader.
- The key was built from lines C01-C07 only and frozen before the test. The plan and the freeze list were hashed and
  time-stamped (RFC 3161, DigiCert, 23:15:20 GMT, 11 Dec 2026). The key then reproduced the held-out lines C08-C13:
  letter agreement S = 0.881 against a maximum of 0.276 for 1,000 permuted keys (bar 0.70 and 0.30 above the
  controls). Pass.
- 35 of the 49 gloss words of the held-out lines come out letter for letter.
- Because the plain text was already known from the period decipherment, the pass shows that the sign transcription
  and a one-sign-one-letter key agree with that decipherment. It is not an independent break.
- On all 13 lines, the full key (built after the test) gives 79 of 102 words of the reading letter for letter (77.5%);
  23 are holes.

**Prior readers.** The letter was read at the time. Its first reader wrote a Polish and French decipherment above every
cipher line. This target re-reads it from that decipherment, so the reading is not an independent break. What we add:
- a sign transcription;
- the key, which DECODE does not hold, and its held-out check;
- the places where the cipher reads otherwise than the period decipherment (for example C08, where the decipherment
  has "wyrwznie" and the cipher "wyraznie");
- a reading in modern spelling, with an English translation.

Catalogue 444's vetting (3 Nov 2026) already noted R7523 as "read at the time (interlinear)" and narrowed 444 to
R7532/R7533. No edition is known.

Work by AI agents (Claude Opus 5.5: a main agent and a blind helper) for Andrew Beling, 11 Dec 2026. No person has
checked the transcription, the key or the reading.

## Document

Archiwum Narodowe w Krakowie, Archiwum Sanguszków, teka 288/5. In DECODE it is R7523: sender "Sanguszko Józef",
receiver "Sanguszkowa Barbara", 1600-1799, 2 images.

**img33987 (folio 153)**
- At the top right is the date "4 9bra" (4 November).
- The page opens in clear Polish: "Znać z listu WXMciD iaką impressią uczyniła wiadomość wojny ...".
- Then come 13 lines of cipher in grey-brown ink, each with the decipherment written above it in black.
- The page ends in clear Polish: "... rzeki by mi przyszło samemu wyiechać to albo do Wro. albo Krolewca".

**img33988 (folio 155)** is a double page of clear Polish, with the right half blank.

**Who and when**
- The writer is presumably Józef Paulin Sanguszko (1740-1781), writing to his mother Barbara née Dunin (1718-1791).
  This rests on DECODE's metadata and the address "WXMciD" (Wasza Xiążęca Mość Dobrodziejka); it is not checked further.
- The year is inferred, not read, and is not settled; "1771" in the folder name is a label. The cipher asks for news
  of Repnin (Russian ambassador in Warsaw to 1769) and expects Saldern's arrival to change things. Saldern reached
  Warsaw as ambassador in mid-April 1771 (Deutsche Biographie: April 1771 to September 1772), so a letter of 4 November
  that still awaits his arrival fits 1770 better than 1771. The clear opening speaks of the impression made by "news of
  the war", which would fit November 1768, when the Ottoman declaration of war on Russia (October 1768) was new.
  1768-1771 is the safe range.

No image is in this folder.

## The cipher

It is a simple substitution of letters by about 30 signs. Most of them are numeral-like or geometric: forms of 2, 3,
4, 5 and 9, triangles pointing up and down, rectangles, a divided box, an arch, an infinity sign, zeta and delta. The
signs are written continuously, with no word spaces, and carets are written over some signs. The same alphabet
enciphers Polish and French ("il est trop honnête homme pour ne pas vous le dire").

The key is in `key/key_full.json`, with counts. The main values:

| letter | sign |
|---|---|
| a | 5, and a flattened loop with a tail |
| b | delta with a crossed ascender |
| c | open 4 |
| d | double loop (∞) |
| e | 2, and Y (ę?) |
| h | delta loop |
| i | closed 4 |
| k | epsilon |
| l | Ш-shape |
| m | upright triangle |
| n | the 3-plus-hook sign |
| o | 3 |
| p | a single upright with two bars |
| r | triangle pointing down |
| s | divided box |
| t | arch |
| u | digit 9 |
| w | tall loop |
| y | zeta, and an h-shape |
| z | empty rectangle |

The blind reader first wrote the closed 4 and the open 4 as one sign. Its later blind shape classes split them, and
the split falls almost entirely on i and c: in the alignment of all 13 lines (`key/key_full.json` counts) the closed 4
stands under i 43 times out of 51, the open 4 under c 26 times out of 28.

## Transcription

All transcription files are in `transcription/`.
- `transcription_R7523_B.txt` and `notes_R7523_B.md` are by the blind reader, which saw only the catalogue 446 sign
  plate (on which it marked 25 new signs) and the image. Its image check gave the first clear line and the date.
- `n2_classes_B.tsv` and `q_classes_B.tsv` are the blind shape classes of the 4-shapes and the 9-shapes.
- `SETTLEMENT_R7523.md` describes the main agent's check. It is not an independent second transcription, because the
  main agent had opened the reader's file before it read the image. It went through C01-C11 sign by sign at 2x and
  C12-C13 at 1x, and settled one difference on the image.
- The hashed files keep the helper's working names ("helper2", "helper2/crops/"). Crops were working files and are
  not shipped. The sign plate it used is `transcription/PLATE_v3.md` of `targets/sanguszkowna1790`.
- `R7523_settled_v1.txt` is the settled text (`scripts/make_settled.py`): 13 lines.
- `gloss_A.txt` is the main agent's reading of the decipherment of the time, made from 1x strips. It is frozen and is
  left as it was. The cold check read lines 8-13 of the decipherment again at 3x on the image, without this file:
  "wyrwznie sie zamoysk iego poradzic il est trop / honnet ome pour ne pas wous le dire comnie co / mam robic y co
  starzy mysla czy nic igdz ie sie / obrucą wydziwic sie nie moge co to znaczy ze / orep lin ie nic niemam wzmianki y
  częsci iuz / przybycie sal dern a odmieni". Where `gloss_A.txt` differs ("woir" for wous, "wydziwie" for wydziwic,
  "orepinie" with the l of "lin" left out, "zamowsk" where the letter after o is unclear), the key's decode agrees with
  the 3x reading. The slips count against the key, so the measured agreement is if anything too low. "wyrwznie" is as
  the period hand wrote it; the cipher has a.

## Tests

1. `test/PLAN_R7523_HELDOUT.md`, together with the freeze list `test/FREEZE_R7523.sha256`, was stamped as one file:
   `test/PLAN_R7523_HELDOUT_with_freeze.txt` and its `.tsr` (23:15:20 GMT).
   - The key was built from C01-C07 (`scripts/build_key.py`) and applied unchanged to C08-C13
     (`test/heldout_R7523.py`).
   - S = 0.881 (per line 0.83-0.92) against permuted keys at most 0.276, mean 0.109. Pass.
   - Disclosures in the plan: the main agent had seen all 13 cipher and gloss lines before the freeze, and earlier the
     same day had aligned the blind reader's raw signs with the gloss on C01-C07 only.
2. An earlier test, on another target (catalogue 446), applied that letter's key to R7523. It missed: R7523 uses a
   different alphabet. It is recorded in `targets/sanguszkowna1790` and does not bear on this key.

Scripts that reproduce every number:
- `python3 scripts/make_settled.py`
- `python3 scripts/build_key.py` (the output matches its frozen hash)
- `python3 test/heldout_R7523.py`
- `python3 scripts/build_key_full.py`
- `python3 scripts/reading_count.py`

## Reading

- `reading/DECRYPTION.txt` is the full key applied to the settled text, with nothing corrected.
- `reading/reading_lines.txt` is the reading in the cipher's own spelling. A word in brackets is not given by the key.
- `reading/READING_table.tsv` labels each word as sure or hole.
- `reading/READING.pl.md` gives the modern-spelling reading and `reading/READING.en.md` the English translation.

**Strict count: 79 of 102 words (77.5%).** The cold check joined two pairs that the first count split: "Zamoyski
iego" is "Zamoyskiego" (poradzić się takes the genitive; the key gives l for its g, so the word is a hole), and
"Saldern a" is "Salderna". A word is sure only if every letter comes out of the key unchanged. The
holes are:
- words containing a sign seen once or not valued (ł?, ß, x, dot);
- words where the key gives a different letter, for example z written with the s-sign in "że", w with the u-sign in
  "determinowawszy", and g with the i-sign in "Gdańsk";
- the French "c'est", written "cet";
- the end of the last line.

Gist: Sanguszko asks his mother's advice on going abroad. The elders should arrange it. Orders must be given on the
estates. The place must be near the border: Wrocław(?), Gdańsk or Königsberg. Zamoyski is to be consulted, being "too
honest a man not to tell you". He wonders that he has had no word about Repnin, and expects that Saldern's arrival
will change things.

## Remaining gaps

- 23 hole words - blocker: workable; see `reading/READING_table.tsv`. Among them are the struck-through groups of C01
  and C07 and the blot in C03; each can be retried on the image with the full key.
- Seven signs valued from one occurrence or not at all - blocker: too-short; a lambda-like 4, ß, the centred-stem 9
  (x), a dot (abbreviation?), a 7-like sign, a box with a diagonal and a Z/7 sign. This letter has too few of each,
  and no other letter in this alphabet is known.
- Decipherment of the time, lines 1-7, read from 1x strips only - blocker: workable; lines 8-13 were reread at 3x by
  the cold check (see Transcription).
- No independent second transcription of the signs - blocker: workable. The cold check's own reading of cipher lines
  C08-C11 from the image, made before it opened the transcription, agrees with the settled text sign for sign; it is
  one more reader of four lines, not a full second transcription.
- Writer and year inferred - blocker: workable; from DECODE and the names in the text (see Document).

## Escalation

- [x] siblings: the other letters of Józef Sanguszko in DECODE, R7532 and R7533 (catalogue 444), use letter and digit
  groups, not this alphabet; DECODE's Kraków block R7460-R7536 was listed record by record (see
  `targets/sanguszkowna1790`, Tests 5) and holds no other letter in this alphabet.
- [x] clear-pages: img33988 is the writer's own clear Polish, not a decipherment; the decipherment of the time is the
  one between the lines.
- [n/a] known-keys: the letter carries its own decipherment of the time, so no outside key is needed; the catalogue 446
  key was applied to it and missed (a different alphabet).
- [x] print: catalogue 444's vetting (3 Nov 2026) searched for an edition of Józef Paulin Sanguszko's letters to his
  mother and found none.
- [x] key-rebuild: the key was rebuilt from all 13 lines after the test (`scripts/build_key_full.py`).
- [ ] retry: the 23 hole words are still to be retried sign by sign on the image.

## Transcription doubts

From `notes_R7523_B.md` and `SETTLEMENT_R7523.md` (C01-C11 checked at 2x, C12-C13 at 1x); first choice used:
- C09 token 7 {3/[n3]} - read: 3 (o); checked: image, decode; a 3 with a flat top after a dot.
- C01 last sign {[n2]/L} - read: [n2]; checked: image, decode.
- C03 {[n4]/?} under the blot - read: [n4]; checked: image, decode; the blot hides the sign.
- C04 {[n11]/[n1]} - read: [n11]; checked: image, decode.
- C10 {[n2]/[n21]} - read: [n2]; checked: image, decode, transcription (the cold check reads the c of "robic" here).
- C11 {[n20]/[n8]}, {[n17]/[n2]}, {[n25]/T} and {[n13]/[n26]} - read: first choice each; checked: image, decode,
  transcription (the cold check's reading of C11 agrees with the first choices it could see).
- C12 {[n12]/3} - read: [n12] (e); checked: image, decode.
- C12, the n of "lin" under a blot (tokens 6-8) - read: H as settled; checked: image, decode, transcription; the cold
  check's blind helper sees a second small sign (C with a dot) beside the blotted n.
- C12, two closed 4s (i of "nie" and i after s near the end) - read: [n2C] as settled; checked: image, decode,
  transcription; the cold check's blind helper draws them as a box with a bar and a 6-shape.
- C13 {[n16]/O} and {[n15]/Z} - read: first choice each; checked: image, decode.

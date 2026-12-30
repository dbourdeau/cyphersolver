# sanguszko1771: Józef Sanguszko to his mother Barbara Sanguszkowa, 4 November [1768-1771], a sign cipher with its decipherment of the time (DECODE R7523; part of catalogue 444)

Status: read in part (state left to the maintainers). With the contemporary interlinear decipherment written above the cipher lines, 100 of 104 cipher words count as read (96.2%, 4 holes; see "Recount of 30 December 2026"). By key v2 alone, 98 of 104 cipher words come out letter for letter (94.2%, strict count of 19 Dec 2026), with every remaining hole blocked from outside (signs seen once, a blot, an unglossed last mark). Key rebuilt from the period decipherment and passed a
held-out test (11 Dec 2026); the v2 key of 19 Dec 2026 is not covered by that test (see Tests).

**Result first.** We rebuilt the key from the decipherment written between the lines by its first reader.
- The key was built from lines C01-C07 only and frozen before the test. The plan and the freeze list were hashed and
  time-stamped (RFC 3161, DigiCert, 23:15:20 GMT, 11 Dec 2026). The key then agreed with the decipherment of the held-out lines C08-C13:
  letter agreement S = 0.881 against a maximum of 0.276 for 1,000 permuted keys (bar 0.70 and 0.30 above the
  controls). Pass.
- 35 of the 49 gloss words of the held-out lines come out letter for letter.
- Because the plain text was already known from the period decipherment, the pass shows that the sign transcription
  and a one-sign-one-letter key agree with that decipherment. It is not an independent break.
- On all 13 lines, the full key (built after the test) gave 79 of 102 words letter for letter (77.5%, 11 Dec 2026).
- The image re-check of 19 Dec 2026 (`transcription/SETTLEMENT_R7523_v2.md`) split three sign classes off the lumped
  4-shapes and boxes (g, a, ż), settled eight single signs and corrected the reading of C05 and C10. Key v2 then gives
  98 of 104 words letter for letter (94.2%). Six holes remain: four words with a sign seen once, one under a blot, and
  the last mark of C13, which is counted as one unread word (without it, 98 of 103, 95.1%).

**Prior readers.** The letter was read at the time. Its first reader wrote a Polish and French decipherment above every
cipher line. This target re-reads it from that decipherment, so the reading is not an independent break. What we add:
- a sign transcription;
- the key, which DECODE does not hold, and its held-out check;
- the places where the cipher reads otherwise than the period decipherment (for example C08, where the decipherment
  has "wyrwznie" and the cipher "wyraznie");
- a reading in modern spelling, with an English translation.

Catalogue 444's vetting (3 Nov 2026) already noted R7523 as "read at the time (interlinear)" and narrowed 444 to
R7532/R7533. No edition is known.

Work by AI agents (a main agent and a blind helper) for Andrew Beling, 11 Dec 2026; image re-check and v2 reading by
another AI agent session, 19 Dec 2026. No person has checked the transcription, the key or the reading.

## Document

Archiwum Narodowe w Krakowie, Archiwum Sanguszków, teka 288/5. In DECODE it is R7523: sender "Sanguszko Józef",
receiver "Sanguszkowa Barbara", 1600-1799, 2 images.

**img33987 (folio 153)**: DECODE file IMG_R7523_I33986_P1.jpg (2541 x 3315). The labels img33987 and img33988
used in this folder are local labels; the DECODE record serves the two images as IMG_R7523_I33986_P1 and _P2.
- At the top right is the date "4 9bra" (4 November).
- The page opens in clear Polish: "Znać z listu WXMciD iaką impressią uczyniła wiadomość wojny ...".
- Then come 13 lines of cipher in grey-brown ink, each with the decipherment written above it in black.
- The page ends in clear Polish: "... ieżeli by mi przyszło samemu wyiechać to albo do Wro: albo Krolewca".

**img33988 (folio 155)**, DECODE file IMG_R7523_I33986_P2.jpg, is a double page of clear Polish, with the right half blank.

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

The key is in `key/key_v2.json` (19 Dec 2026), with counts; `key/key_full.json` is the v1 key of 11 Dec 2026. Dots,
colons and a small dotted stroke ([n22], [n23]) are taken as punctuation; the colon after *Wro* is the
abbreviation mark. The main values:

| letter | sign |
|---|---|
| a | 5, a flattened loop with a tail, and a long knotted diagonal (twice) |
| b | delta with a crossed ascender |
| c | open 4; also [n2], the 4-shape left unsplit (3 times) |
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
| ż | the z-rectangle with an inner stroke (twice, both in *że*) |
| g | a large printed-form 4 with a long stem below the line (5 times) |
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
3. Not a test: key v2 (19 Dec 2026) was built after the held-out test from a transcription settled by an agent who knew
   the decipherment, and no new frozen test was run. What speaks for its three new classes from outside the
   alignment: the g class is the set of 4-shapes transcriber B marked "printed-4 form" blind, before any key (four of
   five g; the fifth was B's Ш); the a and ż classes have two occurrences each, all where the decipherment has a and z.

Scripts that reproduce every number:
- `python3 scripts/make_settled.py`
- `python3 scripts/build_key.py` (the output matches its frozen hash)
- `python3 test/heldout_R7523.py`
- `python3 scripts/build_key_full.py`
- `python3 scripts/make_settled_v2.py` and `python3 scripts/build_key_v2.py` (v2, 19 Dec 2026)
- `python3 scripts/reading_count.py` (v2: key/key_v2.json on settled v2)

## Reading

- `reading/DECRYPTION.txt` is the full key applied to the settled text, with nothing corrected.
- `reading/reading_lines.txt` is the reading in the cipher's own spelling. A word in brackets is not given by the key.
- `reading/READING_table.tsv` labels each word as sure or hole.
- `reading/READING.pl.md` gives the modern-spelling reading and `reading/READING.en.md` the English translation.

**Strict count (v2, 19 Dec 2026): 98 of 104 words (94.2%).** `scripts/reading_count.py` applies `key/key_v2.json` to
`transcription/R7523_settled_v2.txt` and aligns it with `reading/reading_lines.txt`. A word is sure only if every
letter comes out of the key unchanged. The reading is in the cipher's spelling: *suiwant*, *wieux* and *wous* with w for
French v, *Wro:* as the writer's abbreviation (the clear text below the cipher writes "do Wro: albo Krolewca").
The v1 count of 11 Dec 2026 was 79 of 102; what moved it:
- the g-sign split from the closed 4 (granicy, Gdańsk, Zamoyskiego, gdzie): 4 words;
- the h-shape and zeta read for y (wyiazd, myslec, y in C12; granicy needed both g and y): 3 words;
- the knotted diagonal for a (sta-, zas), the z-box with a stroke for ż (że twice), w in determinowawszy, d in dire,
  i in przybycie, and the h-sign in chodzi read as one sign: 8 words;
- reading only: *et cela* (not *c'est cela*), *suiwant*, *Wro:*: 3 words; and the word *y* before *gdzie*, missing
  in v1, is added;
- the bare [..] at the end of C13, skipped by the v1 count, now counts as one unread word (104 words).
The six holes:
- *ułożyć* (C01): the ß-sign occurs only here and perhaps in the last mark; the decipherer wrote a T-like letter over it;
- *bardziej*, second half (C03): a blot covers the cipher and the decipherment;
- *vieux* (C05): the centred-stem 9 (x) occurs once (the decipherer wrote "aieux");
- *mogę* (C11): the writer wrote 5 (a) for o, and the T-sign (ę?) occurs once;
- *części* (C12): the Z/7 sign occurs once, beside a sign retouched in dark ink;
- the last mark of C13 after *odmieni.*: the ß-like sign with a z-stroke over it, unglossed by the decipherer, and not
  clearly cipher or clear text by its ink.

## Recount of 30 December 2026

Daniel Bourdeau decided in PR #4889 (and PR #4993) that a cipher word spoilt by the clerk or resting on a single-occurrence sign counts as read when the contemporary decipherment written over the cipher gives it clearly. Two of the six key-alone holes stand unambiguously in the interlinear decipherment (`transcription/gloss_v2.txt`, lines G11–G12, checked at 3x by the cold check of 11 Dec 2026): *moge* (C11, `wydziwic sie nie moge co to znaczy`) and *częsci* (C12, `nic niemam wzmianki y częsci iuz`), listed in [clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv).

| Text | Cipher words | By key v2 alone | With the interlinear decipherment |
|---|---:|---:|---:|
| DECODE R7523 (`img33987`) | 104 | 98 (0.942, 6 holes) | **100 (0.962, 4 holes)** |

Four holes stay open: *ułożyć* (C01: the decipherer wrote a T-like letter, `uT ozycz`, not a clear *ł*), *bardziej* second half (C03: an ink blot covers cipher and decipherment alike), *vieux* (C05: `gloss_v2.txt` reads *aieux* against `gloss_A.txt` *vieux*), and the unglossed last mark of C13. No image was opened for this recount; `python3 targets/sanguszko1771/recount.py --check` checks `clear_words_2026-12-30.tsv` and `profile.json` against `reading/READING_table.tsv` and `transcription/gloss_v2.txt`. `scripts/reading_count.py` and `docs/_replay.py sanguszko1771 --check` stay unchanged and pass. The state `read in part` and `reading_review` are left as they were. No person has checked this recount.

Gist: Sanguszko asks his mother's advice on going abroad. The elders should arrange it. Orders must be given on the
estates, "et cela suivant les vieux". The place must be near the border: Wro: (Wrocław?), Gdańsk or Königsberg. Zamoyski is to be consulted, being "too
honest a man not to tell you". He wonders that he has had no word about Repnin, and expects that Saldern's arrival
will change things.

## Remaining gaps

- *ułożyć* (C01, the ß-sign) - blocker: too-short; the sign occurs here and perhaps in the last mark of C13, and in
  no other letter of this alphabet; the decipherer's letter over it is T-like, not a clear ł.
- *bardziej*, second half (C03, tokens 2-4) - blocker: illegible; an ink blot covers the cipher and the decipherment of
  the time; no other image.
- *vieux* (C05, the centred-stem 9) - blocker: too-short; the x-sign occurs once, and the gloss rereading gives *aieux*.
- the last mark of C13 (after *odmieni.*) - blocker: too-short; the ß-like sign with a z-stroke over it has no value
  (the ß-sign occurs only here and in *ułożyć*), the decipherer wrote nothing over it, and the ink does not tell whether
  it is cipher or the first letter of the clear sentence that follows.

Not gaps in the reading: *mogę* (C11) and *części* (C12), which stand clearly in the interlinear decipherment written above the cipher lines (`transcription/gloss_v2.txt`; `clear_words_2026-12-30.tsv`). The single-occurrence T-sign and Z/7 sign still need another letter in this alphabet to settle their key values independently.

## Open checks (not unread text)

These do not change the count and are not gaps in the reading; they are listed so that they are not lost.
- No independent second transcription of the signs: the 19 Dec 2026 re-check was made by an agent who knew the
  decipherment of the time. The new g class rests on transcriber B's blind notes; the other settlements do not. A blind
  check of the eight settled tokens and the three new classes (a `sign_check` sheet) is the next step.
- Writer and year inferred from DECODE's metadata and the names in the text (Document); Saldern's arrival in April
  1771 does not settle 1768-1771. The other letters of teka 288/5 in Kraków may date it (needs the archive).

## Escalation

- [x] siblings: the other letters of Józef Sanguszko in DECODE, R7532 and R7533 (catalogue 444), use letter and digit
  groups, not this alphabet; DECODE's Kraków block R7460-R7536 was listed record by record (see
  `targets/sanguszkowna1790`, Tests 5) and holds no other letter in this alphabet.
- [x] clear-pages: img33988 is the writer's own clear Polish, not a decipherment; the decipherment of the time is the
  one between the lines. The clear text below the cipher gives the abbreviation "Wro:".
- [n/a] known-keys: the letter carries its own decipherment of the time, so no outside key is needed; the catalogue 446
  key was applied to it and missed (a different alphabet).
- [x] print: catalogue 444's vetting (3 Nov 2026) searched for an edition of Józef Paulin Sanguszko's letters to his
  mother and found none.
- [x] key-rebuild: key v2 rebuilt from all 13 lines of settled v2 (`scripts/build_key_v2.py`), and again from the
  reread decipherment (`transcription/gloss_v2.txt`), with the same result.
- [x] retry: all 23 v1 hole words retried sign by sign on the full-resolution image (19 Dec 2026,
  `transcription/SETTLEMENT_R7523_v2.md`); 18 now read, 5 stay holes with the blockers above; the
  last mark of C13 was looked at too and stays unread.

## Transcription doubts

From `notes_R7523_B.md`, `SETTLEMENT_R7523.md` (C01-C11 checked at 2x, C12-C13 at 1x) and `SETTLEMENT_R7523_v2.md`
(19 Dec 2026, full resolution, 2x-7x, gloss ink masked; not blind); first choice used:
- C03 token 32 {[n1]/Q} - read: [n1] (w); checked: image, decode; a tall narrow slanted loop with a small head, as the w
  two signs before it, without the round bowl and curled tail of the 9.
- C07 token 8 {[n8]/3} - read: [n8] (y); checked: image, decode; one upstroke, one hump and a long descender.
- C08 token 23 {[n2P]/[n19]} - read: [n2P] (g); checked: image, decode, transcription (B's blind "printed-4" notes on the
  other four g); compared side by side with C07 1 and C11 23.
- C09 token 26 {[n6]/O} - read: [n6] (d); checked: image, decode; an oval split by a dark retouched vertical, as the
  retouched infinity sign of *wyiazd*.
- C11 token 36 {[n26]/[n13]} - read: [n26] (ż); checked: image, decode, transcription (B's second choice); a wide box
  with a diagonal inside, not the square divided box.
- C01 token 2 [n20] - read: [n20] (y); checked: image, decode; the h-shape, as C08 token 2.
- C01 token 43 [n2K] - read: [n2K] (a); checked: image, decode, transcription (B's note: faint diagonal with a crossing stroke).
- C02 token 29 [n8] - read: [n8] (y); checked: image, decode; faint upper stroke under the black y, dark descender below the line.
- C03 token 7 [n26] - read: [n26] (ż); checked: image, decode; wide box with an inner hooked stroke, not the square divided box.
- C03 token 16 (B's s) - read: deleted; checked: image, decode; the hook with an end dot is the right half of the h-sign at token 15.
- C03 token 37 [n2K] - read: [n2K] (a); checked: image, decode, transcription (B's note: long diagonal with a hooked cross-stroke).
- C12 token 29 [n20] - read: [n20] (y); checked: image, decode; the h-shape.
- C13 token 8 [n2C] - read: [n2C] (i); checked: image, decode; a closed 4 under the grey smear.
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

## Maintainer decisions, 20 Dec 2026

Daniel Bourdeau delegated these decisions to the session on 20 Dec 2026 and asked that no one be contacted.

- C13 last mark: kept as one unread word (98 of 104, 94.2%). It has no gloss and no clear sign, so the conservative count holds: read in part, not read. Revisit if an image check shows it is a flourish, not a word.

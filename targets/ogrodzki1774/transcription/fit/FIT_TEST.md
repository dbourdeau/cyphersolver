# Fit test: 1765 key (ZbPop 84 scans 591-593) against the cipher letters in ZbPop 84
Run 2026-12-03/04 (UTC clock of this workspace: 2026-12-03 ~14:30Z). Key v1 frozen first (key/FREEZE_KEY.txt, md5 1ba69c06c66acdf5af4699b9029abc9d).

## What the key is [checked]
- s591-593 (folios 585, 586, "1177"): heading "zum chiffriren"; one-part alphabet a..z = 1..29; French nomenclator A..V,
  326 entries read, values 42-659, sorted by value inside each initial letter. Names: Keyserling, Saldern, Panin, Repnin,
  Teplov, Golitsyn, Asseburg, Branicki Grand Général, Borch Vice-Chancelier, Młodziejowski Chancelier: the Petersburg key of the 1760s.
- s593 note (rotated): "Les trois et les zéros n'ont aucune signification et ne servent qu'à remplir les vides et à masquer le sens.
  Exemple: la lettre que vous avez accusé n'est point arrivée = 523 6683 42430 28530 6603 45133 66733 485".
  Check: none of the 326 code values contains a 3 or a 0 [measured, key/key_v1.tsv]. la 52(3), que 424(30), vous avez 285(30),
  n'est 451(33), arrivée 485 agree with the table [checked]. (lettre is 428 in the table; the example writes 668(3): unexplained, noted.)

## Ciphertext in the unit [checked on 1-594 at 240 px contact sheets and 570-593 at 800 px]
- Scans 1-581 and 590 area: bound/unbound CLEAR French copies of the Petersburg correspondence (covers: s2 1765, s201 1769,
  s310, s385, s445 later years). No figure passages seen at contact-sheet scale (not excluded inside a page).
- Cipher: s582 and s585 (1771 letter, two images), s584 (No 1, Warsaw 8 Oct 1774, Ogrodzki), s586, s587, s589 (1774 letters),
  s588 (No 3, 23 Nov 1774, Polish clear text). All Polish, from Ogrodzki in Warsaw to "Monsieur". No decipherment of the time seen.

## Test (fit/fit_tx.txt: s584 lines 1-6 = 137 groups, s582 line 1 = 23 groups)
1. Decode with key v1 after deleting digits 3 and 0 (fit/fit_result_key1765.txt): word salad
   ("Vienne p Espagne i p Młodziejowski Russie [71] l d v ..."). No sentence in French or Polish.
2. Digit 8: s584 lines 1-6 hold 376 digits and not one 8 [measured]. Key v1 codes: 80 of 904 digits are 8 (0.088).
   Non-null digits on s584 L1-6 = 376 - 64 (zeros) - 75 (threes) = 237; expected 8s = 237 x 0.088 = 21.0;
   P(no 8) = (1-0.088)^237 = 2.9e-10 (independence approximation).
Verdict: the 1765 key does NOT fit the 1771/1774 Ogrodzki letters. Branch stopped as the brief says.

## Side test (exploratory, not a result): Branicki cabinet key, ZbPop 453 scans 7-11
453:9 "Cyfra z JW. Panem Branickim Łowczym Kor." with rules: all 7s and 8s null; 409-451 and 551-599 omitted; small letters
a, b, c or dashes under a number cut 1-3 letters from start/end; ^ doubles a letter; V cuts a middle letter. These rules match the
look of s584 (no 8s, frequent bare 7, subscripts a/b/c/e). Decoding s584 L1-6 with the K-W page (453:11, partial transcription
fit/branicki453_11_partial.tsv): "się" lands on the frequent 319, but the rest is salad (fit/fit_result_branicki453.txt).
So the 1774 letters use a sibling cabinet table of the same design, not found yet.

## CORRECTION 2026-12-03 (later the same session)
The "no 8" argument above is WRONG. In these cabinet hands the digit 8 is written as a looped 'σ' that I read as 0
(confirmed on ZbPop 453:47-48 and 454:23, where 8-values in sequence such as 268, 288, 368, 868, 886 are written that way).
So s584 does contain 8s, and the 37-digit tally above is not valid evidence. The conclusion that the 1765 key does not fit
still stands on the decode (word salad) and on the null rule (3 and 0 in 1765; the 1774 letters follow a different rule),
and is now superseded by a positive identification: see FIT_SPA.md.

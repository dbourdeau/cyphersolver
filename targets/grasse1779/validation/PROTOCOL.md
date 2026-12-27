# Test of K6 (cipher of 1777) on Grasse's letter of 4 April 1779 - protocol

Written 26 Dec 2026, before the analyst opened Lerville's article or any clear text of this letter.

## What is already known, and why this is not a blind test
- The maintainer published a pilot on the pull request: K6 unchanged values 491 of 560 numbers, 0.70 of characters,
  at most 0.42 for 60 shuffled keys. The likely outcome (characters under 0.85) is therefore known.
- The contributor's agents had this letter, in cipher, when K4 and K6 were built, and made a partial reading of it.
  The admission rule asked for at least one attestation in fol. 191 and let this letter supply another. Values whose
  recorded evidence cites this letter are "set G" below.
- The clear text printed by Lerville was not known to them, as far as the contributor's record shows.

## Fixed inputs
- Key: targets/grasse1779/key_codeM_K6.tsv, 404 values, unchanged.
- Cipher (primary): targets/martinique1778/cipher_f1_groups.txt, 560 numbers, "?" dropped, unchanged.
- Cipher (secondary): the contributor's transcription of 28 Oct 2026 (559 numbers; three differences:
  P1-L5 674 682 / 574 582, P2-L9 519 given / not given, P2-L16 746 doubtful / sure).
- Reference: the letter as Lerville prints it, from the first enciphered word to the last. The address, date and closing
  formula, in clear on the leaf, are left out. Figures are written as words. Editorial notes and brackets are left out.
  No other change, even where the print looks wrong or modernised. If the print is an extract, only the part of the cipher
  it covers is scored, with the limits stated.

## Measure (the script used for K7: validate_K7.py)
- Text without case, accents, spaces or punctuation. Characters = 1 - edit distance / length of the reference.
- Words = share of reference words (split on spaces, apostrophes, hyphens) with every letter matched in the alignment.
- Numbers without a value give nothing.
- 200 control keys: the same values shuffled over the same numbers, seed 20261028.

## Bar (that of K7, the earlier test on running text)
Characters >= 0.85 AND words >= 0.75 AND both above every control. One run. Reported whatever it gives.

## Secondary figures, reported, no verdict
1. The contributor's transcription. 2. K6 without set G. 3. Both sides with old "oi" spelled "ai" (ois/oit/oient).
4. Characters over the numbers that have a value: not computed, as it needs a hand alignment.
No value of K6 is changed after the run on the strength of this letter in this pull request.

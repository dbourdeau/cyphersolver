# Van Wijngaerden, Copenhagen, 1672: the key of `wijngaerden1673` in three earlier letters

Three cipher passages in letters of the Dutch envoy in Copenhagen, D. van Wijngaerden, from 1672: Nationaal Archief, The Hague, NL-HaNA 3.01.17 inv. 1566 (scans 15 left, 30 right, 31 left, 32 right, 33 left and right; the date of the second letter is on scan 34 left). The cipher is the one of `targets/wijngaerden1673` (the 1673-1674 letters, PR #3307, found and filed by Brice Dudout with Claude Opus agents). The rule published there is applied here unchanged. Credit for the cipher and its key goes to that folder.

**Status: read in part, with a single reader.** The key is confirmed by contemporary glosses; the one passage without a gloss is read by the rule alone and no second reader has seen it.

**Prior solution: used.** The two glossed letters were already deciphered at the time (the words written between the lines). The contemporary gloss was used to read them: `reading.md` follows the spelling of the gloss and puts the glossed words in square brackets. They are not new readings. Only the three words of scan 15 left, read by the rule alone, are not covered by a gloss. See `PRIOR_ART.md`.

## System

As in `wijngaerden1673`: a 24-letter alphabet, three consecutive numbers per letter (28 to 99), shifted by an indicator from 1 to 24 written before the passage (here 14, 1 and 11); three-digit numbers are names. The table `key.tsv` lists the three indicators in use. Entries marked "glossed" were seen in a glossed word; "rule only" ones follow from the rule, and indicator 11 has no gloss at all in this volume.

## The three letters

| letter | scans | state |
|---|---|---|
| 28 May / 7 June 1672 | 15 left | 19 numbers, no gloss: read here |
| 13/23 July 1672 | 30 right, 31 left | glossed between the lines at the time |
| 23 July / 2 August 1672 | 32 right, 33 left, 33 right | glossed between the lines at the time |

The two July-August letters were deciphered at the time: a hand other than the letter's, in darker ink, wrote the words between the lines. The hand looks 17th-century and close to the notes of receipt on the back; they were probably added in The Hague on receipt. That is a judgment by eye, not proved. One gloss (138, scan 33 left) was first written as the gloss of 182, struck out and corrected, in a lighter ink.

## Test

Criterion and measure were written and hashed before any program ran (`CRITERION.md`, `CRITERION.sha256`; `mesure.py` refuses to overwrite `resultats.json`). One measurement, seed 1566, on the glossed words (135 words, 718 numbers; codes of three digits, abbreviated words and words without a gloss are outside it).

| key | agreement on the test half | best of 200 control keys | mean of controls |
|---|---|---|---|
| table learned from 67 words | 0.950 (285/300); 58 numbers not in the table set aside | 0.256 | 0.145 |
| 1673 rule, nothing learned | 0.953 (341/358) | 0.318 | 0.109 |

On all 135 words the 1673 rule agrees at 0.944 (704/746); the controls reach at most 0.321. The 49 entries of the learned table all agree with the rule. The criterion (agreement of at least 0.85 and at least 0.30 above the best control) is passed by both. Codes 138 (*Haer Ho: Mo:*, four times) and 182 (*den Co: van Denemarcken*, once) have the same meaning as in 1673.

**The test is not blind, and this is stated in `CRITERION.md`.** The transcriber had seen the published 1673 key and applied it by hand to almost all the glossed words, and to the unglossed passage, before the criterion was written. A success was expected.

## The passage without a gloss (scan 15 left)

Indicator 11, then `46 65 78 97 50 / 76 71 35 76 83 30 30 95 84 47 / 46 94 52 69` = *rycks cancellier ritz* (the Chancellor of the Realm, Ritz).

- The indicator, two dotted 1s, was first read as 22; that gives nothing. Of the 24 possible indicators only 11 gives Dutch.
- No gloss in this volume uses indicator 11: this reading rests on the rule, not on the learned table.
- The text itself calls Ritz the Chancellor of the Realm. Who he was has not been verified: no source in this folder identifies him, and an earlier guess made from memory has been withdrawn.
- The clear words around it fit: the envoy had "d'eere gehad van een visite t'ontfangen van den Heer" [the 19 numbers] "die seer wel scheen geinclineert te wesen tot den staet van H. Ho. Mo." (scan 15 left).
- Nineteen numbers, three words: too short for a statistical test of its own.

## Differences from the glosses

33 of the 135 words differ from the gloss (`ecarts.tsv`). Most are spelling (*orlog* for *oorlog*, *tuschen* for *tusschen*). About a dozen look like slips of the cipher clerk (28 for 82 in *munster* and *aldereersten*, 71 for 41 in *openbaeren*, 56 in *geene*). Nothing was corrected: `decryption.txt` is the plain output of the key. One word, *aggresseren* (scan 32 right), has no gloss.

## Limits

- One transcription, by a Claude agent that knew the key. No second reader, and no person has checked the numbers or the reading. A second, blind reader is still to do, scan 15 left first.
- The test is not blind (see above).
- The last sentence of the 13/23 July letter was re-translated after a reading by the maintainers: the Dutch names no subject, so "he" is supplied in `translation.md`.
- On the 67 words used for learning, 17 were skipped because the number of numbers and the number of letters differ.
- Prior work not searched: DECODE, printed editions, the 1672 registers of the States General (NL-HaNA 1.01.02). This repository holds nothing on inv. 1566 as of 28 December 2026; no open pull request does.
- `lecture.py` (the decryption, run after the measurement) was started without `-I`; the measurement was started with `python3 -I -B`.
- For catalogue entry 377 (NL-HaNA 1.01.02 inv. 12586.93-94, letters of 1671-1672, not digitised): the notes of `wijngaerden1673` call it another cipher. The same rule was in use from late May to early August 1672, so it is worth trying first there. That it reads 12586.94 is only a hypothesis.

## Files

`transcription.tsv`, `key.tsv`, `decryption.txt`, `ecarts.tsv`, `reading.md`, `translation.md`, `PRIOR_ART.md`; the hashed test: `CRITERION.md`, `CRITERION.sha256`, `mesure.py`, `resultats.json`, `lecture.py`.

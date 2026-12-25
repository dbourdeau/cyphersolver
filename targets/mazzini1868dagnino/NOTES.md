# Mazzini to Felice Dagnino, 1868–1869: two letters in a stanza of Ariosto (catalogue 11065)

Status: read in part. 10 of 14 cipher words with nothing supplied (71%). The letter of 7 January 1868 is read (7 of 8 words, one hole, short-text
floor). The letter of 21 May 1869 (catalogue 11065) has 3 of 6 words and is decoded, not read. Every gap needs the autographs.

Contributed by warrofua, with Claude (issue #3609, 24 Dec 2026; CC BY 4.0 for all of warrofua's Mazzini issues, comment of 24 Dec 2026 in
#3600). Reviewed by an AI agent for the maintainers. No person has checked the reading against the page images.

## What it is

- VMMMDCXLVI, to Felice Dagnino, Genoa, [London], 7 January 1868: vol. LXXXV pp. 314-315 (n327-n328 of scrittieditiedin85mazz); autograph: Istituto Mazziniano, Genoa, per the edition. 8 groups, 39 numbers.
- VMMMDCCCXCVI, to Felice Dagnino, Genoa, [Zurich], 21 May [1869]: vol. LXXXVIII p. 4 (n17 of scrittieditiedin88mazz); autograph: Istituto Mazziniano, Genoa, per the edition. 6 groups, 28 numbers.

Printed in Mazzini, Scritti editi ed inediti, Edizione Nazionale, with the cipher as bare numbers. The passages were listed, unread, in
Malcolm McBratney's census (research/mazzini_epistolario_census_2026-12).

Dagnino was one of Mazzini's men in Genoa. In January 1868 Mazzini asks for moulds, nails and ammunition.
In May 1869, after police searches, he wants a man sent to Milan, to ask there for Ravizza at the office of the newspaper L'Unità.
The clear text around the second letter's cipher says that Mazzini pays the journey, the return and a week's stay.

Ravizza: warrofua cites clear mentions in vol. LXXXVIII pp. 38 and 83 and a police report in vol. XC p. 100 that calls "Ravizza Achille di
Milano" a known conspirator. The index of vol. LXXXVIII lists an Alessandro Ravizza for the same pages, so the first name is not settled.

## The system and the key

Mazzini's book cipher: a Roman numeral picks a line of a text, each Arabic number a letter of that line, letters only; the line holds
until the next Roman numeral. ", etc." is his own abbreviation mark. Key: Ariosto, Orlando furioso XLI 8 (KEY_TEXTS.md).

warrofua, with Claude, guessed words such as munizioni and Milano, got letters of lines IV and V, and searched verse for the pattern (issue
#3609, 24 Dec 2026). Some first guesses were wrong and the key corrected them. An earlier attempt on 11065 with four known keys had
failed (PR #2606).

No source names a key for these letters. warrofua found that one stanza of Ariosto reads them; control.py tests the match on the first letter and the second.

Orlando furioso XLI 8 gives 10 of 14 words with nothing supplied. Names agree with clear passages: 'Quando Font[ana] era tra voi' (Mazzini to Dagnino, 30 May 1868, vol. LXXXVII p. 103) and 'Eccovi per Font[ana]' (9 Nov 1868, p. 204), both checked in the archive text.

## Transcription doubts

Printed type. warrofua's transcription was compared number by number with the page images in the review: no difference.

- 7 Jan 1868 g05 `V.9.8.16.III.4., etc.` - read: gua[r]d.; checked: image, decode, transcription; the key gives guad. Supplied, marked.
- 21 May 1869 g01 `II.13.14.15.16.7.30.20.` - read: opera[i]o; checked: image, decode, transcription; the key gives operaao. Marked.
- 21 May 1869 g02 `IV.3.6.11., etc.` - read: [b]om.; checked: image, decode, transcription; the key gives iom. The page breaks the line after IV.3., and IV.30 is the only b of line IV, so a 0 may have been lost there. Marked.
- 21 May 1869 g06 `VIII.10.30.31.6.` - read: un[i]ta; checked: image, decode, transcription; the key gives unta. Marked.

## Remaining gaps

- 7 Jan 1868 g05 (guad, read gua[r]d) - blocker: needs-physical-access (No number for r is printed; the autograph is in the Istituto Mazziniano, Genoa.)
- 21 May 1869 g01 (operaao), g02 (iom), g06 (unta) - blocker: needs-physical-access (Each needs one letter: an i for the second a of g01 (II.5 or II.21 for II.30), a b for the first letter of g02 (IV.30 for IV.3), an i in g06. The autograph in the Istituto Mazziniano, Genoa, would show whether the numbers are misprinted.)

## Escalation

- [x] siblings: warrofua tried the known keys on the bare passages of the 57 letter volumes; no other letter in this key is reported.
- [x] clear-pages: the clear text around the cipher fits the decoded words.
- [x] known-keys: every other Mazzini key in the repository (15 key tables) was applied on 24 Dec 2026: no word of the reading, and at most two groups per letter that look like a dictionary word by chance.
- [x] print: the edition prints the numbers without a reading; no other reading was found (PRIOR_ART.md).
- [x] key-rebuild: not needed, the key is a complete text.
- [x] retry: every marked letter comes from one changed or one missing number; nothing in the print decides more.
- [ ] physical: the autograph was not seen.

## Checks

- `python docs/_replay.py mazzini1868dagnino --check`: reproduces, every difference marked.
- `python control.py`: 10 of 10 checkable words with the real key; 2,000 shuffles of the letters inside each key line give at most 1.
- In the review the letters were decoded again with a separate script, with the key typed from the source text: the same output.

## Who

warrofua (GitHub), with Claude (Anthropic): search, key, transcription, reading and translation. The review and this folder: Claude, for the maintainers.

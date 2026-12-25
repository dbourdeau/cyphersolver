# Mazzini to Giuseppe Petroni, 6 January 1871: a contact in Rome (not in the catalogue)

Status: read. 6 of 7 cipher words with nothing supplied; 1 more with one marked letter, a hole. Read under the short-text floor (README Conventions: under 40 cipher words, at most 2 holes).

Contributed by warrofua, with Claude (issue #3602, 24 Dec 2026; CC BY 4.0 for all of warrofua's Mazzini issues, comment of 24 Dec 2026 in
#3600). Reviewed by an AI agent for the maintainers. No person has checked the reading against the page images.

## What it is

- VMMMMCCCCXIV, to Giuseppe Petroni, Florence, [London], 6 January 1871: vol. XC p. 229 (n246 of scrittieditiedin90mazz); autograph: Fratini family, Terni, per the edition. 7 groups, 50 numbers.

Printed in Mazzini, Scritti editi ed inediti, Edizione Nazionale, with the cipher as bare numbers. The passages were listed, unread, in
Malcolm McBratney's census (research/mazzini_epistolario_census_2026-12).

The letter belongs to the preparation of Mazzini's weekly in Rome, La Roma del Popolo (warrofua, from the letter to G. Libertini of
25 December 1870, vol. XC p. 204). In clear, Mazzini writes that the administrator is already in Rome and should be taking the office, that Petroni should hurry his journey, and
that the shares should be printed by now. The cipher at the end names a contact.

Via dell'Angelo Custode was a street near today's Via del Tritone (warrofua, from romasegreta.it; not checked). "The five" are not
explained in the letter.

## The system and the key

Mazzini's book cipher: a Roman numeral picks a line of a text, each Arabic number a letter of that line, letters only; the line holds
until the next Roman numeral. ", etc." is his own abbreviation mark. Key: Manzoni, Il cinque maggio, lines 1-14 (KEY_TEXTS.md).

warrofua, with Claude, found the poem by trying verse (issue #3602, 24 Dec 2026). A search of a large verse collection had failed because the
poem was not in it. A later scan of verse from it.wikisource also ranked this poem first (reported by warrofua).

No source names a key for this letter. warrofua found that a printed poem, Manzoni's Il cinque maggio, reads it; control.py tests the match.

Il cinque maggio gives six whole words that fit the clear text (dottore, Pastorelli, farmacia, Salfagiani, Angelo, Custode). A Dr Pastorelli chaired the Circolo Popolare Centrale of Rome on 7 August 1871 (vol. XCI p. 152, editors' note; page image not seen, archive text only).

## Transcription doubts

Printed type. warrofua's transcription was compared number by number with the page images in the review: no difference.

- g07 `V.1.4.16.IX.5.6.2.` - read: ci[n]que; checked: image, decode, transcription; the key gives cioque; 17 for 16 gives n. Kept as printed, counted as a hole.
- g04 `3.12.VI.1.XIII.5.11.8.3.IX.4.1.15.` - read: salfagiani; checked: image, decode, transcription; a name that was not identified.

## Remaining gaps

- g07 (cioque, read ci[n]que) - blocker: needs-physical-access (V.16 is printed, V.17 gives n. The autograph (Fratini family, Terni) would show whose slip it is.)

## Escalation

- [x] siblings: the other cipher letter to a Petroni (Raffaele, 20 Nov 1871, targets/mazzini1871marco) uses another system.
- [x] clear-pages: the clear text around the cipher fits the decoded words.
- [x] known-keys: every other Mazzini key in the repository (15 key tables) was applied on 24 Dec 2026: no word of the reading, and at most two groups per letter that look like a dictionary word by chance.
- [x] print: the edition prints the numbers without a reading; no other reading was found (PRIOR_ART.md).
- [x] key-rebuild: not needed, the key is a complete text.
- [x] retry: every marked letter comes from one changed or one missing number; nothing in the print decides more.
- [ ] physical: the autograph was not seen.

## Checks

- `python docs/_replay.py mazzini1871petroni --check`: reproduces, every difference marked.
- `python control.py`: 6 of 6 checkable words with the real key; 2,000 shuffles of the letters inside each key line give at most 1.
- In the review the letters were decoded again with a separate script, with the key typed from the source text: the same output.

## Who

warrofua (GitHub), with Claude (Anthropic): search, key, transcription, reading and translation. The review and this folder: Claude, for the maintainers.

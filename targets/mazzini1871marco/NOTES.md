# Mazzini to “Marco”, 20 November 1871: a pharmacy in Milan (catalogue 11067)

Status: read. 8 of 9 cipher words with nothing supplied; 1 more with one marked letter, a hole. Read under the short-text floor (README Conventions: under 40 cipher words, at most 2 holes).

Contributed by warrofua, with Claude (issue #3605, 24 Dec 2026; CC BY 4.0 for all of warrofua's Mazzini issues, comment of 24 Dec 2026 in
#3600). Reviewed by an AI agent for the maintainers. No person has checked the reading against the page images.

## What it is

- VMMMMDCXVII, to Raffaele Petroni (“Marco”), Rome, [Lugano], 20 November 1871: vol. XCI pp. 275-276 (n288-n289 of scrittieditiedin91mazz); autograph: Fratini family, Terni, per the edition. 9 groups, 47 numbers.

Printed in Mazzini, Scritti editi ed inediti, Edizione Nazionale, with the cipher as bare numbers. The passages were listed, unread, in
Malcolm McBratney's census (research/mazzini_epistolario_census_2026-12).

Raffaele Petroni, whose name in the conspiracy was Marco (edition's note), is addressed in Rome. In the clear text Mazzini asks the republicans to
close ranks around their programme, and says that the initiative can come only from them, not from the International. This is not the verse cipher with line numerals: every number
from 1 to 60 is a place in one running text, a stanza by Giovanni Prati.

A Milanese pharmacist Giuseppe Pozzi is known to the editors too: a note in vol. XC p. 90 says that Mazzini gives the address of the
man's house in the letter to Libertini of December 1870.

## The system and the key

One number stands for one letter: its place in a running text (KEY_TEXTS.md).

The text is the ninth stanza of Giovanni Prati's ballad "Gelosia orientale" (Canti lirici, canti per il popolo e ballate, vol. II, Milan 1843, p. 139),
counted straight through from "Or dunque fu donna!". warrofua found it on 25 Dec 2026 (issue #3999). 25 of the 26 letters recovered before stand exactly at their places.
The one miss is 60: the stanza has l there, and the g of "gel" is letter 61. The review compared the stanza with the page image and decoded all nine groups again.
The key had been recovered from the address before the poem was known, so the poem is an independent check. The count of words read does not change.

warrofua, with Claude, found the address in clear in another letter and set groups 1-7 against it (issue #3605, 24 Dec 2026). An earlier
attempt with four known Mazzini keys had failed (PR #2606).

Mazzini gave the same address in clear to G. Libertini on 25 December 1870 (vol. XC p. 204). warrofua set groups 1-7 against it and so recovered 24 key letters.

Groups 1-7 repeat a number 15 times and 14 repeats agree on the letter; in 200,000 sets of random words of the same lengths at most 8 agree (control.py). Groups 8 and 9 are not in the address: SIC comes only from letters already fixed, and in FATTI f, a and t are fixed. Mazzini's own note on the double letter explains possi for Pozzi.

## Transcription doubts

Printed type. warrofua's transcription was compared number by number with the page images in the review: no difference.

- g06 `50.8.5.17.2.36.15.` - read: vene[z]ia; checked: image, decode, transcription; 2 is r in farmacia and porta, so the table gives veneria. Counted as a hole.
- g02 `18.1.29.31.28.` - read: possi, that is Pozzi; checked: image, decode, transcription; 29 and 31 are both s. Mazzini's next sentence tells the reader to put a double Z; the edition prints a double stroke there.
- g09 `9.15.21.44.49.` - read: fatti; checked: image, decode, transcription; 44 and 49 occur only here. They first rested on the sense; the stanza by Prati has t and i at these places (issue #3999).

## Second copy (issue #4468, 27 December 2026)

Claude agents for Brice Dudout copied groups 1 to 7 from the image of p. 275 before they opened `key.tsv`. All 39 numbers agree, and the key gives the same output, *veneria* included. They had seen a few lines of `profile.json` before, also on how part of the key was found. That order is their own statement; the time-stamp is not from outside. One model, one pass. No person looked at the image. Groups 8 and 9 (8 numbers) were not part of this check.

## Remaining gaps

- g06 (veneria, read vene[z]ia) - blocker: needs-physical-access (17-2 gives r in farmacia and porta; the autograph (Fratini family, Terni) would show whose slip it is.)

## Escalation

- [x] siblings: no other letter with these numbers without line numerals was found by warrofua; not searched again here.
- [x] clear-pages: the clear text around the cipher fits the decoded words.
- [x] known-keys: the Mazzini verse keys need line numerals; four of them were tried in PR #2606.
- [x] print: the edition prints the numbers without a reading; no other reading was found (PRIOR_ART.md).
- [x] key-rebuild: 26 letters recovered; the text was then found (Prati, issue #3999, 25 Dec 2026).
- [x] retry: group 6 needs a letter z. The stanza has no z in its first 60 letters. 29 (s, written for z as in Pozzi) for the printed 2 would give venesia; this is a guess.
- [ ] physical: the autograph was not seen.

## Checks

- `python docs/_replay.py mazzini1871marco --check`: reproduces, every difference marked.
- `python control.py`: In groups 1-7, 14 of 15 repeated numbers agree on the letter; 200,000 random word sets of the same lengths give at most 8 (mean 1.27).
- In the review the letters were decoded again with a separate script, with the key typed from the source text: the same output.

## Who

warrofua (GitHub), with Claude (Anthropic): search, key, transcription, reading and translation; key text found (issue #3999). The review and this folder: Claude, for the maintainers.

# Mazzini to Agostino Bertani, 26 August 1869: “the initiative of the South” (not in the catalogue)

Status: read. 6 of 6 cipher words with nothing supplied.

Contributed by warrofua, with Claude (issue #3610, 24 Dec 2026; CC BY 4.0 for all of warrofua's Mazzini issues, comment of 24 Dec 2026 in
#3600). Reviewed by an AI agent for the maintainers. No person has checked the reading against the page images.

## What it is

- VMMMDCCCCLXXIX, to Agostino Bertani, [Zurich], 26 August [1869]: vol. LXXXVIII pp. 144-149 (n161 of scrittieditiedin88mazz); autograph: Museo del Risorgimento, Rome, fondo E. Nathan, per the edition. 6 groups, 23 numbers.

Printed in Mazzini, Scritti editi ed inediti, Edizione Nazionale, with the cipher as bare numbers. The passages were listed, unread, in
Malcolm McBratney's census (research/mazzini_epistolario_census_2026-12).

Mazzini presses Bertani to support a rising before the end of the year. He complains that he is left alone and that he lacks money. The cipher hides only where the rising would begin.

## The system and the key

Mazzini's book cipher: a Roman numeral picks a line of a text, each Arabic number a letter of that line, letters only; the line holds
until the next Roman numeral. ", etc." is his own abbreviation mark. Key: Manzoni, Il Conte di Carmagnola, chorus, lines 1-6 (KEY_TEXTS.md).

warrofua, with Claude, tried the known Mazzini keys on 144 passages that the edition prints as bare numbers; this one read at once (issue #3610,
24 Dec 2026).

The key was known for other correspondents (Mario 1859, Venturini 1867, and the letter of issue #2778). warrofua found that it also reads this letter, for which no source names a key.

The chorus gives six words that complete the clear sentence, with nothing supplied. Mazzini writes about the same plan in clear in October 1869: 'Fra cinque giorni io saprò se la Sicilia persiste nell'iniziativa promessa' (to D. Narratone, vol. LXXXVIII p. 211, cited by warrofua, not checked here).

## Transcription doubts

Printed type. warrofua's transcription was compared number by number with the page images in the review: no difference.

- g03 `15.17.22.` - read: sud; checked: image, decode, transcription; the group has no Roman numeral and goes on with line I.
- g06 `22.12.8., etc.` - read: nap.; checked: image, decode, transcription; no Roman numeral, goes on with line V.

## Remaining gaps

- none in the text

## Escalation

- [x] siblings: same key: the letter of 20 July 1866 (issue #2778), not filed here because that issue has no licence statement yet; and catalogue 11066 (18 Sept 1869), which the key gives as monteone, pal. and cont. (note below).
- [x] clear-pages: the clear text around the cipher fits the decoded words.
- [x] known-keys: every other Mazzini key in the repository (15 key tables) was applied on 24 Dec 2026: no word of the reading, and at most two groups per letter that look like a dictionary word by chance.
- [x] print: the edition prints the numbers without a reading; no other reading was found (PRIOR_ART.md).
- [x] key-rebuild: not needed, the key is a complete text.
- [x] retry: no hole to retry.
- [ ] physical: the autograph was not seen.

## Checks

- `python docs/_replay.py mazzini1869bertani --check`: reproduces, every difference marked.
- `python control.py`: 6 of 6 checkable words with the real key; 2,000 shuffles of the letters inside each key line give at most 1.
- In the review the letters were decoded again with a separate script, with the key typed from the source text: the same output.

## Same key, not filed here

- Letter of 20 July 1866 (VMMMCCIII, vol. LXXXII): read with this key by Hasan Aktürk (Marabunta159) in issue #2778, 10 of 14 words by our count.
  That issue has no licence statement yet. When it comes, the letter goes into this folder: one key, one entry.
- Catalogue 11066 (18 September 1869, vol. LXXXVIII pp. 181-182, page images seen): in the review of issue #3610 the key was tried on it, with
  the next two lines of the chorus (VII Ecco appare un drappello schierato, VIII Ecco un altro che incontro gli vien). The three groups give
  III.3.5.I.13.9.7.2.13.VII.1. = monteone, II.13.9.25., etc. = pal. (Palermo) and IV.3.VIII.4.6.9., etc. = cont. ("Il cont[inente] va a seconda
  dei nostri desideri"). Monteone is probably a person and is not identified. Noted in the catalogue entry; not written up.

## Who

warrofua (GitHub), with Claude (Anthropic): search, key, transcription, reading and translation. The review and this folder: Claude, for the maintainers.

# Mazzini to Emilie Hawkes, 29 June 1856: the letter is its own key (not in the catalogue)

Status: read. 7 of 7 cipher words with nothing supplied.

Contributed by warrofua, with Claude (issue #3600, 24 Dec 2026; CC BY 4.0 for all of warrofua's Mazzini issues, comment of 24 Dec 2026 in
#3600). Reviewed by an AI agent for the maintainers. No person has checked the reading against the page images.

## What it is

- MMMMCCCCXCV, to Emilie A. Hawkes, London, [Genoa], 29 June [1856]: vol. LVI pp. 284-288 (n302-n304 of scrittieditiedin56mazz); autograph: Museo del Risorgimento, Rome, per the edition. 7 groups, 47 numbers.

Printed in Mazzini, Scritti editi ed inediti, Edizione Nazionale, with the cipher as bare numbers. The passages were listed, unread, in
Malcolm McBratney's census (research/mazzini_epistolario_census_2026-12).

Mazzini had come to Genoa in secret; "it is the second day of my arrival", he writes. "The Government being already on the alert, I must
really be cautious." He asks Emilie Hawkes (born Ashurst) in London to write little and carefully, and gives in cipher the address to use.
The edition prints the cipher as bare numbers, in the English text and again in the Italian translation. Hawkes noted on the back:
"written in Genoa. Received July 3.rd, 1856" (edition's note, vol. LVI p. 284).

"Rue Neuve" is probably Turin's Contrada Nuova, now Via Roma (warrofua; not checked). "24. Minoli" is in Mazzini's word list of 1858 for
the Genoa group (vol. LXI p. 143, cited by warrofua, not checked), and an Ottavio Min[o]li is named in cipher in a letter of 8 September
1869 (targets/mazzini1868lemmi). It may be the same family or the same man; the first name here begins with O. Principiano is not identified.

## The system and the key

Mazzini's book cipher: a Roman numeral picks a line of a text, each Arabic number a letter of that line, letters only; the line holds
until the next Roman numeral. ", etc." is his own abbreviation mark. Key: the letter's own clear text (KEY_TEXTS.md).

warrofua, with Claude, tested possible line starts of the letter's own text (issue #3600, 24 Dec 2026). One start of line IX gave "tailleur"
and "turi", one start of line II gave "rue" and "neu", and the other lines followed.

The key text is the clear text of the same letter. warrofua found the line starts by testing where each line must begin for its numbers to give words; no other source was used for the key.

Nine line starts give 47 letters and seven words (principiano, marchand, tailleur, rue, neuve, turin, minolli); every start is at the beginning of a word and the starts are in order. Mazzini himself describes such a key: to Piero Cironi, 8 Aug 1856, 'con base le linee della lettera stessa' (vol. LVII p. 4, cited by warrofua, not checked here).

## Transcription doubts

Printed type. warrofua's transcription was compared number by number with the page images in the review: no difference.

- p. 285 to p. 287: the cipher runs over three pages and is printed twice, in the English text and in the Italian translation below it - read: seven words; checked: image, decode, transcription; both printings have the same numbers wherever both are on pp. 285-287.

## Remaining gaps

- line breaks of the autograph - blocker: needs-physical-access (The breaks are inferred from the cipher. The autograph in the Museo del Risorgimento, Rome, would show them, and where lines VI and VIII begin.)

## Escalation

- [x] siblings: no other letter with this key can exist: the key is the letter itself.
- [x] clear-pages: the clear text around the cipher fits the decoded words.
- [x] known-keys: every other Mazzini key in the repository (15 key tables) was applied on 24 Dec 2026: no word of the reading, and at most two groups per letter that look like a dictionary word by chance.
- [x] print: the edition prints the numbers without a reading; no other reading was found (PRIOR_ART.md).
- [x] key-rebuild: not needed, the key is a complete text.
- [x] retry: no hole to retry.
- [ ] physical: the autograph was not seen.

## Checks

- `python docs/_replay.py mazzini1856hawkes --check`: reproduces, every difference marked.
- `python control.py`: 7 of 7 checkable words with the real key; 2,000 shuffles of the letters inside each key line give at most 1.
- In the review the letters were decoded again with a separate script, with the key typed from the source text: the same output.

## Who

warrofua (GitHub), with Claude (Anthropic): search, key, transcription, reading and translation. The review and this folder: Claude, for the maintainers.

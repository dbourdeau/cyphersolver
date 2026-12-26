# Telegram stamped at Bilbao, 7 August 1936: twenty million pesetas by air to Llanes (not in the catalogue)

Status: read. 25 of 26 words (96.2%); the last sign, a single D, is not explained. The contributor calls it a proposed reading: no person and no native speaker has checked it.

Key and reading by Andrew Sabo with Anthropic Claude (issue #4202, 26 December 2026, text CC BY 4.0, code MIT). The telegram was published by Klaus Schmeh.

## The document

Fundación Sabino Arana, Archivo del Nacionalismo (stamp on the image; no shelfmark seen). The printed strip has "BILBAO MADRID 136. 137. 7 16/19", then 71 groups of four figures. The round stamp reads Telégrafos Bilbao, 7 Aug 1936.

- Klaus Schmeh, [Wer knackt dieses Telegramm aus dem spanischen Bürgerkrieg?](https://scienceblogs.de/klausis-krypto-kolumne/2015/05/23/wer-knackt-dieses-telegramm-aus-dem-spanischen-buergerkrieg/), Cipherbrain, 23 May 2015, with the [image](https://scienceblogs.de/klausis-krypto-kolumne/files/2015/05/Spanish-Telegram.png) (614 x 320 pixels; linked, not copied).
- Luis Alberto Benthin Sanguino set it as the MysteryTwister challenge [Spanish Strip Cipher, Part 3](https://mysterytwister.org/challenges/level-x/spanish-strip-cipher-part-3) and proposed the system: two-figure numbers, several for one letter.

That Madrid sent it to Bilbao is an inference from the content and the stamp.

## The cipher

Homophonic: 55 numbers for 20 letters; LL and Ñ are letters of their own. In the Spanish strip cipher the numbers of a letter stand in one column under a sliding alphabet; the order of the letters on the strip is not recovered. `key.tsv` has the values.

## How the key was found

By the contributor, from the ciphertext alone: a solver with a Spanish letter model and a word list of the period reached 128 of the 142 letters; 12 numbers (14 places) were then corrected by the sense.

## Checks

- `decode.py` applies the key: every number has one letter. 36 of the 55 numbers occur more than once and keep their letter.
- The 142 numbers were compared with the image in the review, in all four lines: they agree.
- Size of the problem: a free key of 55 numbers over 22 letters is about 245 bits; 142 letters of Spanish carry about 3 bits of redundancy each, about 430 bits. So the text is long enough to fix the key in principle, by some margin.
- Statistical test (`docs/_validate.py`, model es-modern): weak, because the text is short for 55 numbers. The reading scores -2.26 per letter; 200 random keys -6.21 on average; a key fitted to shuffled numbers -2.46 at best and -2.69 on average (2.7 standard deviations, where 3 are asked for a pass). A key fitted to the real numbers from a random start reaches -2.40, below the reading.
- By the contributor, not run again here: a second agent with its own solver agreed on 126 of 142 letters, but it had been told parts of the reading; on shuffled numbers a key fitted afresh to the same text reaches 74 of 142 (run again in the review: the same).
- 19 numbers occur once. For eight of them the word could be another by the letters alone: 02, 30, 58 (*cuatro*), 41 (*sale*), 73 (the second *para*), 62 and 65 (*España*), 11 (*la*). The sentence chooses.
- Background, by the contributor and not checked here: Llanes had an airfield in Republican hands; other sources name money sent by air to San Sebastián and twenty million pesetas reaching Bilbao in August 1936. None names this flight.
- No earlier reading was found by the contributor or by a web search in the review.

## Transcription doubts

- none: all 142 numbers were compared with the image in the review and agree, and every number has one value.

## Remaining gaps

- The last sign D - blocker: too-short; it may begin the next sheet or fill the last group. The last sentence has no verb.

## Escalation

- [x] siblings: none found by the contributor
- [n/a] clear-pages: none
- [n/a] known-keys: key recovered; no strip table for Bilbao known
- [x] print: web searches in English, Spanish and German
- [x] key-rebuild: a value for every number
- [n/a] retry: every number read

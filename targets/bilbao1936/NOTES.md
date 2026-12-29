# Telegram stamped at Bilbao, 7 August 1936: twenty million pesetas by air to Llanes (not in the catalogue)

Status: read. 25 of 26 words (96.2%); the last sign, a single D, is not explained. The contributor calls it a proposed reading: no person and no native speaker has checked it.

Key and reading by Andrew Sabo with Anthropic Claude (issue #4202, 26 December 2026, text CC BY 4.0, code MIT). The telegram was published by Klaus Schmeh.

## The document

Fundación Sabino Arana, Archivo del Nacionalismo (stamp on the image; no shelfmark seen). The printed strip has "BILBAO MADRID 136. 137 7 16/10-" (the last figure is a worn 0, not a 9: Bryce Adams, issue #4990, on the larger image in the MysteryTwister PDF; seen there by the maintainers, 29 December 2026), then 71 groups of four figures. The round stamp reads Telégrafos Bilbao, 7 Aug 1936.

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
- Outside check, 29 December 2026 (issue #4990): Bryce Adams, with Antigravity / Gemini, copied all 142 numbers from the larger image (1149 x 591 pixels) in the [MysteryTwister PDF](https://mysterytwister.org/media/challenges/pdf/mtc3-sanguino-03-SSC-03-en.pdf) before opening the files here, by their account: no difference. An AI model did this under a person's direction.
- Spacing of the numbers (idea of Bryce Adams, issue #4990; run again by the maintainers with their own script). In a Spanish strip cipher the numbers of a letter stand in rows that rise from about 00 to 99, so two numbers of one letter seldom lie close together. The solver, as described, did not use this. Split 00-99 in four quarters: in this key only 3 pairs of numbers of one letter fall in the same quarter; when the 55 numbers are dealt out at random the mean is 13.9, and none of 20,000 trials had 3 or fewer (the issue reports 1 in 100,000). The smallest gap inside a letter is 24.3 on average, reached in 5 of 20,000 trials. This supports the key as a whole. It does not settle single letters, and the measures were chosen after the key was known.
- The strip may give 16.10 as the time of sending on the 7th, which would go with *cuatro tarde*. This is an interpretation.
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

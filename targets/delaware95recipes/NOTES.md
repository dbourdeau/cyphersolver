# delaware95recipes: the vowel cipher in an Italian recipe book, University of Delaware, MSS 95, item 15, ff. 17r-25v

Status: read. 298 of 308 cipher words = 96.8%; 10 doubtful or open.
Catalogue 13081. Method: key recovered from ciphertext-only (by this project, 23 December 2026). All words copied and read by Tarruck Wheeler with Claude (issue #4781, 28 December 2026, CC BY 4.0).

[Cipher words](transcription.tsv) · [straight output of the key](decryption.txt) · [six recipes in Italian](reading.md) · [English](translation.md) · [check](decode.py)

## The source

Newark, University of Delaware Library, MSS 95, item 15, 15th century. [Images on OPenn](https://openn.library.upenn.edu/Data/0029/html/mss_0095_015.html), Public Domain Mark; f. 17r is image 6453_0040, f. 25v is 6453_0057. Recipes for metals, solder, writing in gold, ink, waters that etch iron, and hardening iron. The materials are often in cipher, the rest is clear Italian. Cipher words stand on 17 of the 18 pages from f. 17r to f. 25v, none on f. 24r.

## The key

Only the vowels change, and a stroke or dot above the letter marks it: p = a, s = e, t = i, q = o or u (also u for v). The same letters without the mark are p, s, t, q. The choice between o and u is made by the word.

This project found the key on 23 December 2026 from the cipher and the clear words around it, and read words on five pages (`research/hunt_2026-12-23/penn/delaware95_15_reading.md`). Tarruck Wheeler knew the key; this is not a second independent solution. New: the words of all 17 pages, and three words that the draft left doubtful: *cauda equina* (f. 20r, horsetail; the draft had "cauda suina?"), *almizadir* (f. 17v, taken for sal ammoniac) and *serpete* (f. 17r).

## Evidence outside the cipher

- On f. 19v an old hand wrote the word *marchisita* (or *marchiseta*) in the margin beside `mp^rchp^st^tp^`, marchasita. Seen in the review.
- The red headings on f. 17r have *arzento uiuo*, *senaprio* and *solfero* in clear above recipes that have the same words in cipher. Seen in the review.

## What was checked in the review

- The key was run by script over all 308 cipher words (898 marked signs): every reading follows from the key, except the word that is not read.
- 64 of the 308 words (f. 17r upper part, f. 19v, f. 21r upper part) were compared with the OPenn images by an AI agent: no difference.
- The clear text of the pages is copied only for the six recipes. No person has checked the signs or the reading.

## Transcription doubts

- `q^qs^s^ndt^nts^`, f. 21r column a - read: not read; checked: image, decode; the signs look as copied, no word found.
- `sp^l?t^trp^`, f. 18v column b - read: sal?itra; checked: image (the contributor's second pass, not the review), decode; ink from the other side.
- `q^chs^`, f. 24v column b - read: oche; checked: image (the contributor's second pass, not the review), decode; last letter unclear.

## Words counted as holes

- f. 17r, column a: `ss^rps^ts^` - serpete: taken for serpente
- f. 17r, column a: `cp^rt^rp^` - carira: taken for calira
- f. 17r, column b: `ps^sq^` - peso: last letter doubtful, perhaps pesce or pese
- f. 17v, column a: `q^t/rt^q^lq^` - utriolo: one i left out by the scribe (uitriolo)
- f. 18r, column b: `zqchp^rt^nq^` - zqcharino: the first q has no mark (zucharino)
- f. 18v, column b: `sp^l?t^trp^` - sal?itra: one letter not legible (salnitra)
- f. 20v, column a: `sqcq^` - sqco: the first q has no mark (suco)
- f. 21r, column a: `q^qs^s^ndt^nts^` - [not read]: signs doubtful
- f. 23r, column b: `fq^lzt^ns^` - fulzine: meaning not sure, perhaps soot
- f. 24v, column b: `q^chs^` - oche: last letter unclear

## Remaining gaps

- f. 21r, `q^qs^s^ndt^nts^` after "orpiumento giaro" - blocker: too-short; the word stands once
- the other 9 doubtful words above - blocker: too-short; slips of the scribe or words that stand once

## Escalation

- [x] siblings: item 18 of MSS 95 has another cipher (`targets/mellon29`, `research/hunt_2026-12-23/penn`); it gives nothing for this one.
- [x] clear-pages: the same materials stand in clear in headings and recipes of the same pages.
- [x] known-keys: the key was already known here.
- [x] print: two web searches by the contributor and one by this project; studies of Italian colour recipes were not searched.
- [x] key-rebuild: complete, four signs.
- [x] retry: the contributor compared each word with the images a second time.

## Credit

This project (Daniel Bourdeau, with Claude): the find and the key. Tarruck Wheeler with Claude (Anthropic): the transcription, the reading and the translation. Files and counts: the review (AI agent).

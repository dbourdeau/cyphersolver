# Cipher paper of the Count of Nieva, Italy, early 1536 (BNE Mss/1757, f. 36)

Status: read in part. 181 of 194 cipher words (93.3%); the holes are slips of the writer: single letters, missing or wrong on the paper.
Key state: recovered (21 signs, every sign with a value).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11978. Madrid, Biblioteca Nacional de España, Mss/1757, f. 36r-v ([scan](https://bnedigital.bne.es/bd/es/viewer?id=87962e33-0e02-45ca-8c39-3eded2e35e73&page=40), image 40, right half; f. 36v on image 41): 16 lines of cipher, 773 signs. The last words of f. 36r and three lines on f. 36v are in clear.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says

The emperor's return to Spain is in doubt and a journey to Germany is feared. The Duke of Urbino is to be called as captain general. The Duke of Alba wants to stay in Rome as vicar of the Empire and is said to have offered Cobos and Granvelle a hundred thousand ducats for it. A courier has just come: the King of France has taken a place ("Ginba", perhaps Geneva) from the Duke of Savoy, so war is at hand. The clear lines ask that the paper be burned.

## Folio, date and place

The printed inventory gives fol. 35 and joins the paper to Nieva's letter from Arnedo of 16 January. The contributor separates them: the paper is f. 36, it says "a Arnedo no escrivo nada desto", names "el que fuere aquí visorrey", and gives the French attack on Savoy as news. So it was written in Italy, probably Naples, about February or March 1536. This is an inference from the content.

## Key

- One sign for each letter; words nearly always kept apart; no nulls and no code words.
- The alphabet is shifted in blocks: m-s are written a-g, d-g are written r-u, a-c are q, p, o.
- One sign is *q* before *u* and *s* elsewhere. *ñ* is written as double n.

## How it was found

Carlos Ortega (coforfe), with Claude Code, set lines 12-16 aside, made the table from lines 1-11 through short repeated words, and tried it once on the rest. Of three predictions written before the test, one failed: 55% of the letters fell in known words, 60% was expected (contributor's record).

## What was checked

- The review applied the key to all 16 lines: 773 signs, 21 shapes, the same output as the contributor's.
- The reading has the letters of the key output and nothing else outside the brackets.
- On lines 12-16 the repository's Spanish model gives -2.41 per letter; the best of 500 shuffled tables gives -4.44.
- `docs/_validate.py` on all lines ([pairs](validation.tsv)): -2.16 per letter, verdict pass. The solver, started from random tables, reached the same score to two decimals; on shuffled signs its best was -3.74.
- 27 December 2026: all 16 lines compared with the image of f. 36r in the contributor's repository (`docs/img/papel_en_cifra.jpg`, 1236 x 1400), by an AI agent for Brice Dudout that knew the text. No sign differs from `transcription.txt`. The 13 words were enlarged one by one; see the next section.
- 27 December 2026: Carlos Ortega looked at the 13 words again on the BNE image, enlarged 3 to 4 times, separately from Brice Dudout's check (issue #4272, [figure](https://github.com/coforfe/carta-nieva-1536/blob/main/docs/img/revision_13_palabras.jpg)). The result is the same: all 13 are slips on the paper. On *ginba* the two differ a little: Ortega sees a stain over *g i* but no room for another sign.
- No person has checked the signs or the reading.

## The 13 words on the image

The rule was written before the image was opened: a word counts only if the sign on the paper is the one the word needs; a slip of the writer stays a hole. **All 13 are written as transcribed, so the count stays 181 of 194.**

| words | on the paper |
|---|---|
| *llamr*, *genral*, *certficado*, *gerr*, *sennria*, *trenueua* | a letter is missing; no trace of a sign and no gap for one |
| *muoha*, *cfrecido*, *mqui*, *m* | one sign is the letter meant, left in clear: *c* in mucha, *o* in ofrecido, *a* in aquí, *a* alone |
| *dor* | a clear sign for *d* where *p* is meant |
| *tomse* | a letter is missing; the *m* is thick, perhaps written over another sign, and is read as transcribed |
| *ginba* | *g i n b a*; a smear over the *g*, and before the word a stroke like an insertion mark with a blot above it. A sign may be lost under the blot |

So four of the five words with a wrong sign have one cause: the writer forgot to encipher a letter. This was noticed after the rule was fixed. It explains the slips but gives those signs a second value, which the README counts as a hole. It also suggests *a tomado* ("has taken", with *a* for *ha* as in *a cfrecido*) for the word printed as "m [ha]".

## Prior work

None found by the contributor. Archives and printed editions were not checked. The draft in clear on f. 40 (item 21) is of another letter, about the stay in Naples and the army (contributor, who looked at it after the reading).

## Transcription doubts

- *Ginba* (36r.12) - read: as written; checked: image, decode (by the contributor); smudged at the start, perhaps Ginebra (Geneva), open; a stroke like an insertion mark and a blot stand before it (image, 27 December 2026)

## Remaining gaps

- 12 slips of the writer (*muoha*, *llamr*, *genral*, *dor*, *certficado*, *cfrecido*, *tomse*, *mqui*, *trenueua*, *m*, *gerr*, *sennria*) - blocker: needs-physical-access; the signs are right as transcribed. Only a draft or a decipherment by the addressee, if one survives, could show the words
- *ginba* - blocker: needs-physical-access; the original could show whether a sign lies under the blot

## Open avenues

None on the image: the 13 words were looked at on 27 December 2026 and none is a misread sign. A draft or a decipherment of this paper would be needed.

## Escalation

- [x] siblings: the draft on f. 40 looked at, another letter
- [x] clear-pages: the clear lines of ff. 36r-36v used
- [x] known-keys: none needed; the key was made from the text
- [x] print: not found by the contributor; archives and editions not checked
- [x] key-rebuild: every sign has a value
- [x] retry: the 13 words on enlarged images (27 December 2026): all as transcribed

## Provenance and licence

Transcription, key, reading and translation: Carlos Ortega (coforfe) with Claude Code, issue #4272, CC BY 4.0 (https://github.com/coforfe/carta-nieva-1536).

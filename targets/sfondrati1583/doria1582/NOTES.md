# doria1582: Juan Andrea Doria to Philip II, Genoa, 29 October 1582 (AGS, EST,LEG,1416, nos. 190 and 191)

Part of `targets/sfondrati1583` (same key); the profile is there and is not touched. Two of the letters of catalogue 745.

Status: **read in part** with Philip II's general cipher Cg.12, the key published in `targets/sfondrati1583`, used unchanged. By sense 615 of 649 cipher words (94.7 %); certain for both readers 550 (84.7 %). Our threshold for "read", written beforehand, is 95 %, so the letter is not called read. Every step was done by AI models (Claude); no person has checked the copies, the reading or the translation.

Images: PARES, Ministerio de Cultura (Spain). No image or crop is in this folder.

## Documents
- 190 (PARES 3579006, 6 images), the letter sent; cipher on images 1-4. 191 (PARES 3579013, 8 images), marked "Dup.do", the duplicate; cipher on images 3-6. Same text, different line breaks.
- Mixed: opening and closing formulas in clear, the body in cipher (64 lines, 1,153 signs in 190).
- Nothing is written in clear above the cipher or in the margins. On the back of 190 a chancery hand notes the sender, the date, "Resçibida en Lisboa a 29 de noviembre" (our reading of the day is not sure) and an order or note to decipher ("Desçifrese" or "Desçifrose"). So a decipherment was made or ordered at the time; it is not on the images and we have not looked for it elsewhere.

## What it is about
Doria advises the king to give up **Tabarca**, the small island off the coast of Barbary held by the Lomellini of Genoa for its coral. It has no harbour, and the 3,000 escudos a year that the Lomellini ask for are too much. The one risk is that the French, who have already taken "Massacaresa" for the coral fishery, might take it too. The place should be dismantled in summer. He then recommends Julio Centurion for a company of horse, warns of "humours" at Genoa, and ends with a notice just received from Felipe Lomelin. See `translation.md`. The identification of the island and the family is from the text and general knowledge; "Massacaresa" is left as spelled.

## Copies
Four blind AI copyists, two for each letter, from enlarged strips cut at two heights; no key, name, language or purpose. Agreement before arbitration: 190, 1,140 of 1,156 signs (98.6 %); 191, 1,105 of 1,154 (95.7 %). One further blind copyist for each letter settled the 16 and 47 open spots. Merged copies: `copies/190/`, `copies/191/`, hashed before decoding.

**190 against 191:** 1,093 of 1,153 signs are the same in our merged copies (94.8 %). The 59 places that differ were looked at again on both images by a blind copyist (`copies/differences.txt`, `copies/decisions.txt`): 31 are slips of ours, 13 are real differences between the exemplars (mostly a dot, or `|` against `+`), 15 cannot be decided. `copies/established/` is the text used for the reading, on the lines of 190; a/b marks what 191 shows.

## Test (PROTOCOL.md, hashed before any copy; one run, MEASURE.txt)
Measured on the merged copy of 190 only: 191 is the same text and would not be a second test. Four published keys were tried and all are counted.

| key | signs with a value | score | best of 200 shuffled consonants / vowels | word share | rule |
|---|---|---|---|---|---|
| Cg.12 (`sfondrati1583`) | 1,062 of 1,139 (93.2 %) | -2.039 | -2.941 / -2.550 | 0.435 (controls at most 0.222) | met |
| Cp.30, the Genoa table of 1577 (`genova1580`) | 89.6 % | -4.976 | -3.845 / -4.684 | 0.010 | not met |
| Doria 1572 (`doria1572`) | 12.2 % | -2.616 | -2.042 | 0.041 | not met |
| Doria 1592 (`ibarra1592doria`) | 5.5 % | -1.744 | -1.513 | 0.529 | not met |

Score = mean log-probability per letter, order-4 letter model on *Don Quijote*. Word share = part of the decoded letters covered by Spanish words of five letters or more. For Cg.12 each half of the letter alone also beats all its controls. The scores of the last two keys rest on a handful of signs and mean nothing. 1,139 is 1,153 less the signs cancelled by a small ring.

Limit: the author of the protocol had seen the pages, knew the published keys and expected Cg.12 (`sfondrato1582` had already named it as likely for these two letters). The copies, the run and the controls were blind to that; the choice of the first candidate was not.

## Reading (COUNT.txt, reading.md)
Two independent AI readers, given the mechanical decoding and the code words published before from other letters (`CODES.tsv`, frozen). Consensus on 649 words: certain 550; by sense 615, of which 44 are code words published before; restored 19; not read or not agreed 15. Without code words 571 of 582 (98.1 %).

What keeps it under 95 % is code words, and a few places where the readers divide or spell the same letters differently (*de lla / della*). After the fact, 13 of the 19 restored words are inflected or variant forms of code words already in the repository (*tanto, otros, otras, muchos, mucha, franceses* five times, *Flandes, embaxador*); adding them would give 628 of 649 (96.7 %). That count was not foreseen in the rule and is not used.

## Proposals for the key (hypotheses, nothing added to key.tsv)
From the sense of this letter; the last column is what the alphabetical order of the code words, found by coforfe (#5498), says. The order was looked at after the readings.

| sign | proposal | place | readers | order |
|---|---|---|---|---|
| Ji, Jo | importancia, inconveniente | p2 L13, L02 | both | fits, before *me* instruccion |
| ni: | Italia | p3 L18 | both | fits, after *me* instruccion |
| ne | isla ("en aquella isla") | p2 L15 | neither (both read *me*) | fits, between instruccion and Italia; in `doria1585`, where *ne* is open, "ministro de otro ne" does not obviously help |
| vu | municion | p2 L15 | both | fits, after *va* mucho |
| dum | soldado | p3 L09 | both | fits, between *dem* siempre and *fim* sospecha |
| gam | sueldo | p3 L14 | A; B has *partido* | fits, between sospecha and *hem* Su Santidad |
| nem | turco | p2 L08, L10 | B; A has *moros* | fits, between *lim* tiempo and *rum* V.Md. |
| rim: | voluntad | p3 L20 | both | fits, just before *rum* V.Md. |
| hi | hombre (already proposed in `olivares1585`) | p2 L09, "abundancia de hombres" | A has *navios*, B none | fits, before Ji importancia |
| 56 | artilleria ("el artilleria y municiones") | p2 L15 | not read by either (*ju*) | fits, between 54 armada and 57 assi; 5@ = ju is the published value of the same shape |
| q | e, a homophone of 7 (*ella, este, el*) | p1 L05, L06, L11; p2 L05, L15 | both | - |

Also: 6 alone is *g* before a consonant here (*gran, agravio*), while the key has 6 = en.

## Limits
- DECODE, CODOIN, Devos (1950) and the PARES notices were not consulted for an edition or a decipherment. We make no claim that the text is unknown.
- The hashes were made on one machine, with no outside time stamp.
- The PARES images are about 990 x 1420 pixels; dots and small ticks are at the limit of what they show.

## Deviations
- The four copyists said that they had not done the full second pass asked for; each strip was seen once, doubtful places twice.
- One copyist ran a shell command to count its lines, and the blind check of the 59 places used enlarged crops of the first set of strips only.
- The frozen list `CODES.tsv` matched signs exactly, so *Jum, fal^, va^, 61=, 92=, 98=, hi^* reached the readers without a value though the repository has one for a sister form.
- The sign copied `2?` at p1 L09 looks, on a later view, like the Z-shaped sign of the key (`{` = y), which suits the sense ("y haviendose de gastar"). It was not changed and is counted as not read.

## Transcription doubts
- `2?` (p1 L09) - read: 2; checked: image, decode; probably `{` = y; not counted as read.
- `18|` in 190, `18+` in 191 (p1 L04) - read: *va, no me parece*; checked: both images; 191 would give *vi*; the sense and 190 agree.
- `19@` (p2 L18), `19.` (p2 L21), `14|` (p2 L23) - read: *se, seria, hacer*; checked: decode, both exemplars, which have the same signs; the key gives *su, soria, tacer*, so they look like slips of the clerk; probable.

## Remaining gaps
- Code words without a published value (table above) - blocker: open-codes; another letter with the same words, or the decipherment made at the time, would settle them.
- `56 17 vu` (p2 L15), *hi^* (p2 L09) - blocker: open-codes.

## Escalation
- [x] known-keys: four published keys tried, Cg.12 fits.
- [x] second exemplar: 191 compared sign by sign.
- [ ] siblings: Doria's other letter of the same day, which this one mentions ("la que aqui va"), and 1416, no. 183 were not looked at.
- [ ] clear-pages: the decipherment ordered on the back was not looked for.
- [ ] print: CODOIN and Devos not consulted.

## Credits
tttzqw (the Cg.12 key and decoder); Satoshi Tomokiyo (next-letter rule, Cryptiana); coforfe (#5498: code words and their alphabetical order); CraigVG (#5493: code words). Work by Brice Dudout with Claude agents, 31 December 2026.

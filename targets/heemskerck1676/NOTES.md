# Heemskerck and Chièze to the King of Spain, Madrid, 15 February 1676

A French memoir by the two Dutch envoys, Coenraad van Heemskerck and Sébastien de Chièze, sent in copy to Grand Pensionary Gaspar Fagel. The King of Spain addressed is Charles II (Carlos II, king 1665–1700). Its last paragraph is in cipher: 370 numbers, 25 lines, with no decipherment on the page (Nationaal Archief, NL-HaNA 3.01.18 inv. 387, scan 0032).

It says that the Dutch cannot pay the subsidies of the allies. If the King cannot pay them either, both should make a tolerable peace without letting their weakness show.

**This text was not lost, and no first reading is claimed.** A clear copy of the memoir is in Heemskerck's report to the States General (NL-HaNA 1.01.02 inv. 8585, scan 98, no. 51). We found it after the decode was frozen, and it agrees (`verification/clear_copy_8585.md`). This folder adds the key and the transcription.

State of the text `1677-05-05`: read since 29 December 2026 (56 of 58 cipher words, 96.6%). No person has checked it.

State of the text `1676-04-06`: read since 30 December 2026. 107 of 108 cipher words count as read (99.1%), 101 (93.5%) by the key alone; see "Recount of 29 December 2026". No person has checked it.

30 December 2026: `1676-04-06` set to read by the rule of issue #4889 (words given by a clear copy of the same message count).

## System

One number per letter, several numbers for each letter, a stop after most words. No nulls and no code words in this passage. The numbers run in blocks:

- consonants: three consecutive numbers each (22-24 p, 31-33 q, 34-36 b, 37-39 f, 40-42 l, 43-45 r, 46-48 x, 49-51 c, 52-54 g, 55-57 m, 58-60 s, 61-63 y, 64-66 d, 67-69 h, 70-72 n, 73-75 t);
- vowels: 0 a, 2-5 i, 6-9 u, 10-13 a, 14-17 o, 18-21 e, then 79-92 (79-80 i, 81-82 u, 83-84 a, 85 o, 86-87 e, 88 a, 89 e, 90 i, 91 o, 92 u).

An overlined 6 and 55 stand for V. M. on scan 0048. In the passage read here V. M. is written with ordinary u and m.

## Key

From scan 0048 (memoir of 24 March 1676), which has a decipherment of the time in the margin: 461 groups, 75 codes, no conflict. Eight more values come from the blocks of three (32 q, 47 and 48 x, 52 and 54 g, 62 y, 67 h, 80 i); `key.tsv` marks them. The target uses five of them. 32, 48 and 80 are confirmed on scan 0045; 47 (one group, "exposer") and 62 (three groups, y) rest on the block and on sense.

## Test

Rule, key and scripts were hashed before the match with scan 0045 (memoir of 3 March 1676, deciphered between the lines at the time). The hashes are local; there is no public registration.

| scan 0045, right page | result |
|---|---|
| groups agreeing with the gloss | 461 of 484 (95.2%; bar 95%) |
| words the same | 93 of 100 |
| best of 200 shuffled keys | 17.4% |

The rule counts a word as wrong in full when the gloss spells it with another length. All seven differences are spelling (tems/temps, prix/pris, allies/alliez, ditte/dite ...). The same agent read the numbers and the gloss, so the two are not blind to each other.

## Reading

All 76 cipher words come straight from the frozen key, with no correction. A second Claude agent transcribed the page blind: 370 of 370 groups the same.

## Prior art, 23 December 2026

- This repository, its issues and pull requests: nothing on this letter. The inventory line of inv. 387 ("some letters partly in cipher") is a raw hit in the project's harvest of 11 November 2026 (`research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`, line 4071); it never became a lead. Issues #3243 and #3244 (inv. 365 and 367) are other letters in other systems.
- DECODE, public search: no record for Heemskerck, Heemskerk or Chieze.
- F. J. L. Krämer, *De Nederlandsch-Spaansche diplomatie vóór den vrede van Nijmegen* (1892), used Heemskerck's report and lists the memoir by its date (p. 254). In the machine-read text we found neither the passage nor this key. For the fourth piece it is different: on pp. 279-280 Krämer retells in Dutch what the extract of 5 May 1677 says (Don Juan, the Spanish Netherlands given up against Roussillon, Messina returned, Pinerolo and the valleys near it) and cites Chièze's letter to the Grand Pensionary "in cijfer, dd. 5 Mei". So the content of that extract has been in print since 1892 (seen in the machine-read text, 27 Dec 2026).
- Not consulted: Japikse's edition of the correspondence of William III, Spanish archives.

## Transcription doubts

- 81 (line 15, last number, blotted) - read: 81; checked: image, decode, transcription; both transcriptions give 81, the word is "commune".
- 23 (line 10, third number, blotted) - read: 23; checked: image, decode, transcription; "pour".
- 73 (line 19, overwritten) - read: 73; checked: image, decode, transcription; "quellement" ends on it.
- 34 (1677-05-05, line 8, first number, second figure written over another) - read: 34; checked: image, decode, transcription; 34 and 35 are both b, "bonne".
- 13 (1677-05-05, line 12, last number of "sona") - read: 13; checked: image, decode, transcription; clear on the page, the clerk's slip for 73-75 (t).
- 92 (1677-05-05, line 19, after a stroke) - read: 92; checked: image, decode, transcription; a stroke and 92, not 192: "vallees".
- 56 (1677-05-05, line 21, fourth number) - read: 56; checked: image, decode, transcription; not 58: "commodes".
- 84 (1677-05-05, line 21, after "commodes") - read: 84; checked: image, decode, transcription; 84 or 88, both a: "au".

## Second document: Chièze to the King of Spain, Madrid, 6 April 1676

Inv. 388, scan 0035 right and the first line of scan 0036 left: a memorial in Spanish, 478 numbers scattered through the clear text, no decipherment on the page. Files in `1676-04-06/`.

Chièze says that the 40,000 florins a month cover only the bread wagons and that the States can carry no more. There is little hope of the promised army of 22,000 men, since Villahermosa asks the States for eight more regiments.

**Not lost either.** The next leaf has a Dutch translation of the time, and Heemskerck's report has the Spanish text in clear (1.01.02 inv. 8585, no. 103). We saw the nature of the Dutch leaf before the decode, and read it only afterwards. The Spanish copy was found after the freeze.

The key above was used unchanged. 100 of 108 cipher words come straight from it. One more, *hazar*, follows since 29 December 2026 from 76 = z, which another letter of Chièze has under a period gloss (*alliez*, `targets/chieze1676_1678`, 0014R 17): 101 of 108. The other seven are listed in `1676-04-06/uncertain_words.md`: slips of the pen and two numbers on which the two transcriptions differ. The clear copy settles all seven; six of them count as read since the recount below. The state "read in part" was set on the count by the key alone (93.5%); it is read since 30 December 2026. On 29 December we looked at the doubtful numbers again on the full-size image, and a third AI agent copied them without the key or the reading; none of the seven could be closed.

**Recount of 29 December 2026.** Daniel Bourdeau decided in PR #4889 that a word spoilt in the cipher counts as read when a clear copy of the same message gives it, and not when the clear text is another message with other wording.

| text | by the key alone | with the clear copy of the same message |
|---|---:|---:|
| 15 February 1676 | 76 of 76 | 76 of 76 |
| 6 April 1676 | 101 of 108 (93.5%) | 107 of 108 (99.1%) |
| 5 May 1677 | 56 of 58 (96.6%) | not recounted |

- **6 April 1676.** No. 103 of inv. 8585 is this memorial: same language, same date (Madrid, 6 April 1676), signed Chieze, and the same words from end to end but for a few small variants (*la carga* for *les la carga*, *a una* for *en una*, *hazer* for *hazar*). It gives *possibilidad, nuevamente, instancia, perdida, los, aprietos*, listed in [1676-04-06/clear_words.tsv](1676-04-06/clear_words.tsv). *Quarenta* stays a hole: the copy has the figure 40 there, not the word.
- **5 May 1677.** The two clear copies are of Chièze's letter in the first person; the cipher is a version in the third person (*avis qu'il avoit veu de ses yeux* for *que j'ay veu de mes yeux*). Whether that is the same message or other wording is open, so *sont* and *Italie*, which both copies have at the place, are not counted. The text is read without them.

No image was opened for the recount.

True key -7.563 per letter on Spanish trigrams, best of 200 shuffled keys -9.877. A second agent transcribed the numbers blind: 476 of 478 the same.

What it adds to the key: 76 = z ("hazer"), one group here and one in `targets/chieze1676_1678`; `key.tsv` is left as it is, and `1676-04-06/decode.py` takes the value from that folder. 47 = x is now confirmed by the clear copy ("inextricable", "perplexidad"). 62 = y ("veinte y dos mil") still rests on sense, since the clear copy has "22.^m".

## Third piece: the States General's instruction for Heemskerck, 25 November 1675

NL-HaNA 1.01.02 inv. 3950, scans 72 right to 80 left: the instruction for his mission to Madrid, in Dutch, almost wholly in cipher, in the same key plus three-digit codes. Files in `1675-11-25_instruction/`.

**Already known in clear.** The clear text is in the same bundle, just before: "Instructie", dated in the margin 25 November 1675, from scan 61 right to scan 70 left. The end of another copy of it is on scan 60. We found it on 23 December 2026 by opening the neighbouring scans. Only scan 72 right is transcribed here (one reader), with the clear text of scans 61 right and 62 left (two readers, blind to the cipher and to each other).

| scan 72 right, `key.tsv` unchanged | result |
|---|---|
| numbers of one or two digits with a value | 935 of 955 |
| decoded letters found in order in the clear text | 95.2% (bar 90%) |
| best of 1,000 shuffled keys | 62.6% |

The page had been decoded before the clear text was found, and one scan of the clear text (69) had been looked through, so only the two copyists were blind. Rule and script were hashed locally before the copies were made.

What it adds: 21 three-digit codes for names, titles and small words (119 their High Mightinesses, 178 Spain, 280 Heer, 348 *ende* ...), in `codes.tsv`, and four numbers outside `key.tsv`: 25 = w, 28, 29 and 30 = k. They come from this page alone and are not tested on another, so `key.tsv` is left as it is. Scan 76 was set aside for such a test and has not been transcribed.

## Fourth piece: extract of Chièze's letter of 5 May 1677

NL-HaNA 1.01.02 inv. 3965 (minutes of the secret resolutions of the States General, April and May 1677), scan 222 right: 22 lines in French, 263 numbers, with a few words in clear and no decipherment on the page. Files in `1677-05-05/`.

**It was readable at the time, and no first reading is claimed.** The same extract is in clear in two volumes of the States' own ambassadors: the report of the embassy to England (inv. 8589, scan 369) and the annexes to the report of the embassy to the Nijmegen peace congress (inv. 8596, scan 639). The leaf before the cipher has the Dutch summary (inv. 3965, scan 221). We found the clear copies after the decode. What this section adds is the link between the four pages, the transcriptions and three code words.

**How the cipher works.** One number stands for one letter, and each letter has several numbers. The first word is 49 14 7 43 45 15 5 75 = c o u r r o i t. A few three-digit numbers stand for a whole name: 169 = France.

**What was happening.** Chièze, the Dutch envoy in Madrid, wrote to Grand Pensionary Fagel on 5 May 1677 (heading of the copy in inv. 8589). He had heard that Don Juan meant to make peace with France: Spain would give up the Low Countries, and receive Roussillon, Messina and Pinerolo. Don Juan José of Austria had been chief minister in Madrid since January 1677 ([Wikipedia](https://en.wikipedia.org/wiki/John_Joseph_of_Austria)); French troops had been supporting Messina's revolt against Spain ([Wikipedia](https://en.wikipedia.org/wiki/Messina_revolt)). On 31 May the States General ordered the extract sent to Van Beuningen in England, and to Van Beverningh and Van Haren at Nijmegen (inv. 3965, scan 221). That is why it is in the papers of both embassies. No such exchange followed: Spain made peace with France on 17 September 1678 and lost Franche-Comté and more of the Low Countries ([Wikipedia](https://en.wikipedia.org/wiki/Treaties_of_Nijmegen)).

**The cipher is not Chièze's own text.** It says "avis qu'il avoit veu de ses yeux" where his letter says "que j'ay veu de mes yeux", and "courroit" for "court". The Dutch summary is underlined from "een gerucht" to "naer Italien", exactly the part that is in cipher on the next leaf. So this looks like the States General's own version, put into the third person and into cipher for the letters to the ambassadors. That is our inference; no page says it. The clerk's corrections on the cipher page fit a draft.

| 58 cipher words | read | share |
|---|---|---|
| `key.tsv` alone, unchanged | 53 | 91.4% |
| with 169, already in `1675-11-25_instruction/codes.tsv` | 54 | 93.1% |
| with 186 and 135, glossed in other letters (`targets/chieze1676_1678`) | 56 | 96.6% |
| with 227 from the clear copies | 57 | 98.3% |

By the rule used for the other documents (what only a clear copy settles is a hole) 56 of 58 words are read, 96.6% (29 December 2026; 93.1% before). 186 and 135 no longer rest on the clear copies: nithinnagarajan's work on Chièze's letters found both under period glosses. Two holes stay, 227 (Italie) and one slip: the numbers give "sona", with 13 where "sont" needs a t; both clear copies have "sont". Nothing in the sense is open.

Of the 53 words from the key, 49 are the same word in the clear, small spelling differences aside (tapis/tapit, etendue/estendue). The other four are the change to the third person: courroit/court, qu'il/que j', avoit/ay, ses/mes. In exact form and order 45 of 54 spelled words match, against 3 for the best of 1,000 shuffled keys (`test_clear.py`).

New code words, in `1677-05-05/codes.tsv` and not in `key.tsv`: 186 = Don Juan, 135 = Païs Bas, 227 = Italie. Each occurs once here. Since 27 December 2026 135 (five times) and 186 (three times) are confirmed by Chièze's letters in `targets/chieze1676_1678`; 227 is not tested on another text.

Two AI agents transcribed the numbers. The first had seen the archive's machine transcription; the second worked without sight of the first, the key or the clear copies. They differed on four numbers (34 or 35, 88 or 84, 92 or 192, 56 or 58), settled on the enlarged image. The clear copies were transcribed by one agent and checked on the images by the other, who had the first copy in hand. No person has checked any of it.

## Remaining gaps

- The other cipher passages of inv. 387 have period decipherments and are not transcribed here, scans 0045 (right) and 0048 aside. The Dutch letters of April 1676 (scan 0053) add three-digit codes; not studied, but `1675-11-25_instruction/codes.tsv` may open them.
- Inv. 3950: scans 73-80 in cipher, and the rest of the clear text (scans 62-70), are not transcribed. DECODE was not searched for this piece.
- Inv. 388 (Chièze, 1676-1679, 226 scans): all scans were looked at, small (900 px). Every other cipher passage we saw has its decipherment of the time, between the lines or in the margin; short undeciphered groups could have escaped us. Those passages are not transcribed here; twelve letters are in `targets/chieze1676_1678`, with the three-digit codes of 1677 and 1678.
- Chièze's extract of 5 May 1677 (`1677-05-05/`): the letter Fagel received was not found, so we do not know whether Chièze himself put this passage in cipher. Seven scans of inv. 388 were looked at for it (50, 55-58, 65, 80); scan 55 right has a short personal letter of that day, without cipher. 227 rests on one occurrence; a second text with this code and its clear would settle it (135 and 186 are confirmed by `targets/chieze1676_1678`). The numbers sent to the ambassadors were not looked for. DECODE was not searched for this piece.
- DECODE's public search for Chieze was made for the first document and not repeated.

No image is copied here. The archive's file for inv. 8585 marks it as public domain; its general terms allow reuse unless stated otherwise.

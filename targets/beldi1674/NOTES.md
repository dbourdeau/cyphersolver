# A letter to Béldi Pál in figures, 3 November, probably 1674 (Sibiu, Benigni_02 nr. 118; DECODE R4943 = R4818)

Status: read in part. 165 of 264 words by the strict count (62.5%). Catalogue 11320. The letters are solved; 80 words are code words without a value, and they hide most of the names.
Key state: recovered from the ciphertext alone for the letters; two code words set from context, the others open.

First reading by AI models (Claude Opus 5.6). **No person has checked the transcription, the key or the Hungarian.**

## How the cipher works
- **1-29 are consonants, y, ü and ö.** Mostly one figure to a letter: 13 = n, 17 = r, 20 = t. 19 is sz, 3 is cs.
- **The round hundreds are the vowels:** 100 i, 200 e, 300 u, 400 o, 500 a. The catalogue took them for nulls or a second layer.
- **30-99 and forms such as 102, 206, 304 are code words.** Apart from *az* and *hogy*, 36 different numbers fill 80 places. Hungarian endings are added to them in letters: {96}t, {201}nek.
- **The scribe leaves plain letters inside words** in lines 2-15 of the leaf, 102 of the 956 signs.
- 32 = *az* (21 places, also inside *azt* and *azonba*) and 38 = *hogy* (7 places) come from context and hold everywhere.

Line P3.27, on the photograph:

| figures | 9 28 13 14 27 | 32 | 102 | 200 20 | 97 | 13 500 9 |
|---|---|---|---|---|---|---|
| value | k ö n j ü | az | ? | e t | ? | n a k |
| English | (it is) easy | the | [102] | (object) | [97] | to |

## The address
In clear on the outside, with a red seal: *Tekintetes Nemzetes Béldi Pál Uramnak ő kegyelmének, kedves bizodalmas Uramnak Bátyámnak adassék* (abbreviations expanded): "To be given to the honourable and noble Pál Béldi, my dear trusted lord and elder kinsman."

## What it says
The letter is an instruction for seizing someone, {96}, called a "bad tyrant". His affair must not wait until after the diet. People are given places to be for two weeks. Six hundred horse are to be ready. {97} and probably Lázár are to set out on 14 November ("novembris decima quarta die"). If {96} is caught, he can be guarded for the diet. It ends "tertia novembris" at a place written *sorostej*, and four code words follow.

The letter gives no year, and neither the writer nor {96} is named in readable signs.

## What was happening (inference, not in the letter)
The letter fits the plot against Dénes Bánffy in November 1674, for these reasons:

| In the letter | In print |
|---|---|
| Addressed to Béldi Pál | Béldi was one of the leaders of the league against Bánffy [1][2] |
| Written at *sorostej*, 3 November | Miklós Bethlen says Mihály Teleki called him to Sorostély and told him the plan, "about 1 or 2 November" as he remembers, or later [3] |
| Not after the diet; {96} may be at Csanád or on the road | Bethlen was told to take Bánffy on his way to the diet called for 18 November, and to look over his house at Csanád [3] |
| Lázár (probable) to Csík | Béldi was to bring out Háromszék and Csík [3] |
| Gergely {47}, probably at Bún | Bethlen went to Bún to have Gergely Bethlen sign [3] |
| Set out on 14 November | The attack at Koppánd came on 15 November 1674; Bánffy escaped, was taken later and beheaded in December [1] |

The same collection, Benigni no. 2, holds letters of 16 and 26 November 1674 about these events (ff. 111 and 109) [1].

So 1674 is well supported, and {96} is very probably Bánffy. **Both remain inferences:** no source found mentions this letter, and we have not put {96} = Bánffy into the key. Teleki is an obvious candidate for the writer, since Sorostély was one of the places he wrote from [4], but nothing in the readable text proves it.

[1] Zsuzsánna Balogh, "Bethlen János levele I. Apafi Mihálynak a Bánffy Dénes elleni vádakról (1674)", *Lymbus* 2023, pp. 167-184, here pp. 168-169 with notes 8-9, https://epa.oszk.hu/01500/01500/00021/pdf/EPA01500_lymbus_2023_167-184.pdf. [2] Farkas Deák, *Uzoni Béldi Pál 1621-1679* (1887), ch. VII, https://mek.oszk.hu/05600/05699/html/index.htm. [3] Miklós Bethlen's memoirs, year 1674, https://mek.oszk.hu/06100/06152/html/bethlen0020001.html. [4] *Teleki Mihály levelezése* VI, no. 299 (Sorostély, 6 April 1673). All read on 22 Dec 2026.

## What did not go to plan (read first)
- **The planned solver failed.** Annealing with a letter model alone put *e* and *t* everywhere (`frozen/solve.log`). A letter-frequency term was added after that failure (`frozen/solve2.py`).
- **The held-out test is not fully blind.** The whole letter was transcribed before the protocol was written, and *periculum* (P3.31) and *nélkül* had been recognised in the held part. The hashes were kept on our machine only, not in the registry (#1023).
- **An earlier look.** On 30 October 2026 our agents had counted figures on a four-line sample of this leaf. Nothing was read then.
- **Key values changed from context before the freeze:** 1, 2, 14, 15, 16, 19, 23, 27, 28, 29, 300. The note on 15 = p in `frozen/key.tsv` says it had no support in the training lines; that is wrong (*petky*, *supra*).
- **Changed after decoding:** 5 = f, 21 = ty, 3 = cs (solver: s), and 29 also read j. `key.tsv` has these; `frozen/key.tsv` does not.

## How the key was found
1. The key of the sibling sheet R4950 has the same build but other values. Applied unchanged it scored -5.851 per letter; the best of 2,000 permuted keys scored -4.468 (rank 1619 of 2001).
2. Annealing on P3.01-25 with 4-grams from Hungarian Gutenberg texts, under two hypotheses. Hundreds as nulls: -2.302. **Hundreds as letters: -0.972** (both with the frequency term). 25 of 29 signs were the same in all 8 starts.
3. The key was corrected from context on those lines only, then frozen.
4. **Held-out test, one run,** P3.26-36 and P1 (329 signs):

| | score per letter |
|---|---:|
| frozen key | -2.406 |
| best of 2,000 permuted keys | -4.376 |
| best of 2,000, vowels and consonants permuted apart | -3.572 |

Rank 1 of 2001 both times. Repeated afterwards without the *periculum* line: -2.393 against -4.376 and -3.541, still rank 1.

## Second transcription
A second instance of the same model transcribed the photographs blind: no key, no reading, no first transcription. The rule was hashed first (`second_reading/SECOND-READING-RULE.md`). 954 of 956 signs agree (99.79%, `second_reading/compare.py`). The two differences, 209 / 20 9 (P3.08) and i / t (P3.14), fall in words that were already holes.

**Limit:** the second reader was given the same convention for cutting the figures (102 is one number, 622 is 6 22). The cutting is therefore not tested independently.

## The count
| | words |
|---|---:|
| sure | 165 |
| a letter the key does not give, or a value used once | 7 |
| probable | 10 |
| not resolved | 2 |
| code word without a value | 80 |
| **all** | **264** |

- Our own count, fixed before the second transcription, was 172 sure (65.2%). The seven words fewer follow this repository's rule on marked letters: *jelentenek, csenadon, tudositsak, kaphattyak, jöjjön, akarja, fogad*.
- 27 of the 165 rest on the two context values 32 and 38. Without them 138 words are sure (52.3%).
- Of the 157 words written in letters, 138 are sure (87.9%).

## Who read it before
Searched on 22 December 2026; no earlier reading found.
- **This repository** at c2583d09dda, with all pull requests and issues: only the catalogue entry, and `benigni05`, which says R4943 "was not worked".
- **DECODE** record 4943, public page: Status "N/A", dates 1650-1700, no sender, receiver or document listed. R4818 is the same photographs (catalogue vetting).
- ***Teleki Mihály levelezése* VI (1672-1674) and VII (1675-1677)**, read as text from https://eda.eme.ro. No letter of 3 November 1674 to Béldi; volume VI goes from 2 to 8 November. A spelling-tolerant match of the reading against every page gives at most 0.05 of its seven-letter pieces, against 0.81 for a damaged copy of a printed page.
- **Deák 1887, Bethlen's memoirs and Balogh 2023**, same match: nothing.
- **Not consulted:** *Erdélyi országgyűlési emlékek* XV, *Török-magyarkori állam-okmánytár* V, Torma 1881, Gergely 1912, Zsinka 1914. An earlier reading there cannot be excluded.

## Transcription doubts
- 1? (P3.17, second word) - read: 1; checked: image, decode, transcription; both readers mark it doubtful; the word stays a hole.
- i? (P3.14, after 101) - read: i; checked: image, decode, transcription; the second reader has t?; the word stays a hole.
- 302 t 209 (P3.08) - read: 209; checked: image, decode, transcription; the second reader has 20 9; code word either way.
- 17? (P1.06, *sorostej*) - read: 17, overwritten; checked: image, decode, transcription; both mark it; the word is only probable.
- p? (P3.09, *csipjek*) - read: p; checked: image, decode, transcription; the second reader has p without a mark; the word is only probable.
- 6?, 206?, 22?, z?, 400?, 73? (P3.05, 08, 09, 13, 14, 32) - read: as given; checked: image, decode, transcription; marked by the second reader only, and the same in both.

## Remaining gaps
- 80 words that are or contain code words (30-99, 101-107, 201-209, 302-304) - blocker: no-key-material; the nomenclator or another letter in this key is needed.
- Ten probable words, mostly names: *Lázár* (twice), *Petky*, *Pánit*, *Bún*, *Gyéres*, *Mikola*, *Sorostély*, *csipjek*, *sasosit* - blocker: no-key-material.
- *eais* (P3.13) and *?on* (P3.17) - blocker: no-key-material; the signs give no word we recognise.
- Seven words with a letter outside the key, or with 5 or 21, used once - blocker: no-key-material; a second letter in this key would settle them.
- Year, writer and the persons behind the codes - blocker: no-key-material.

## Escalation
- [x] siblings: R4950 tried, it does not fit; R4944 (`targets/benigni05`) uses other values (there *t* is 2, here 20).
- [x] clear-pages: leaf, closing block and address read; no gloss.
- [x] known-keys: R4950 only; the catalogue vetting found the keys of `teleki1678` to be of another kind.
- [x] print: see "Who read it before", with what was not consulted.
- [x] key-rebuild: every letter sign has a value; the code words need outside material.
- [x] retry: second blind transcription, 22 Dec 2026.

## Catalogue corrections (entry 11320)
- The address names **Béldi Pál**, not "Biro ... Pal".
- The leaf has 36 lines, not about 40; the closing block has 7, not about 6.
- The hundreds are vowels.
- Date: 3 November, probably 1674, against "undated" and the year 1662.

## Files
`transcription.txt`, `key.tsv`, `decryption.txt` (`decrypt.py`), `reading.md`, `translation.md`, `COUNTS.json` (`count_words.py`), `replay.py`. `frozen/` holds the protocol, scripts, logs and first reading as hashed, in French. Its `FREEZE.sha256` also names a private French summary (`RESULT.md`) that is not included. The Gutenberg texts of the letter model are not included, and their ids were not recorded, so the scores cannot be repeated exactly from this folder.

## Sources and credits
- Photographs: DECODE (de-crypt.org), records 4943 and 4818, from the Romanian National Archives, Sibiu, J. Benigni von Mindenberg collection. Not included. There is no key or decipherment on DECODE.
- Catalogue entry 11320 and its vetting: Daniel Bourdeau, 18 Dec 2026.
- Work by Brice Dudout with AI agents (Claude Opus 5.6), 22 Dec 2026.

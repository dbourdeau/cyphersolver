# berghman1803: Benedictus Berghman (New York) and the Council of the American Colonies, 1803-1806: the BEST cipher, and Governor Berranger's AMEN letter

Status: read in part. The key gives **1,316 of 1,533 cipher words letter for letter (85.8%)** in 41 documents: the council's eight letters to Berghman (98C), which have no clear words, **141 of 156 (90.4%)**; Berghman's own letters and two enclosed lists (98A), **1,130 of 1,268 (89.1%)**; Governor Berranger's letter written wholly in cipher with key word AMEN, **45 of 109 (41.3%)**: decoded, not read. The council's letters were not known in clear; Berghman's letters were already read at the time (see Earlier readers). Several letters survive in two or three copies (Orig., Dupl., Tripl.); each letter is counted once, its other copies used as witnesses.

Contributed by Andrew Beling (ajbeling), with AI agents. Source: **Nationaal Archief, The Hague, 2.01.28.02** (Raad der Amerikaanse Koloniën en Bezittingen, 1801-1806), **inv. 98A** (letters received by J. C. van der Kemp from Captain B. Berghman, 1803-1806), **inv. 98C** (Berghman's correspondence to and from New York, 1803-1805), with **inv. 98B** (Berghman's copybook, clear), **inv. 51 and 56** (secret minutes, 1804) and **inv. 72** (secret letter book) as clear context. Images from the archive's viewer (https://www.nationaalarchief.nl/onderzoeken/archief/2.01.28.02/invnr/98A, .../98C); not included here, since the record states no licence.

## The correspondence
In August 1803 the Council of the American Colonies of the Batavian Republic sent Captain Benedictus Berghman to New York (secret resolutions of 4 and 16 August 1803, inv. 55) to supply its West Indian colonies through neutral American shipping, to forward dispatches, and to buy powder and shot. He arrived on 4 December 1803 and worked through the house of Le Roy, Bayard & McEvers, with bills on W. & J. Willink of Amsterdam. Demerary, Essequibo and Berbice had capitulated to the British in September 1803; Suriname followed on 5 May 1804; Curaçao repulsed a British landing in February 1804 and was blockaded. Berghman's cipher letters run from December 1803 to January 1806; the Council's secretary, J. C. van der Kemp, wrote to him in the same cipher, and the governor of Suriname, Pierre Berranger, wrote once wholly in cipher with another key word.

## The system
A Vigenère table on a 25-letter alphabet without j (a b c d e f g h i k l m n o p q r s t u v w x y z; plain j is written i, Dutch ij is the one letter y). Key word BEST: each plain letter is moved forward by the place of its key letter counted from a=1 (B 2, E 5, S 18, T 19). The key starts again at B after every word in ordinary letters and after a figure, and runs on over consecutive cipher words (spaces, dots, commas, line ends and line-filling dashes do not stop it). Governor Berranger's letter of 23 December 1803 uses the same table with key word AMEN (1, 12, 5, 13), running through the whole letter.
The restart rule is stated by van der Kemp himself on a slip filed with letter No 28 (98C scan 97): "Gy zult wel zien, dat wanneer er tusschen de woorden, die in cyffer geschreeven zyn, een ander woord met ordinaire letters geschreeven tusschen beide komt, ik het volgende cyfferwoord wederom van boven af begonnen heb. vdK". The key word was found by an earlier agent on the archive's machine text; the system was written down and hashed (frozen/FREEZE.sha256) before the council's letters were decoded. Clarifications made later are dated and listed in frozen/CLARIFICATIONS.md, with their effect on the count.

## Earlier readers
- The receiving clerk in The Hague wrote the clear words above most cipher words of Berghman's letters of 1804 (98A); the key decode agrees with them in 756 of 792 glossed read words (11 more are split words where the clerk wrote half a word), and in the 25 that differ the clerk misread (or, in 3 of the words gained in the last blind round, the reading may be at fault) (e.g. "Budhinoo" for Buschman).
- Berghman kept clear copies of his own letters in 98B.
- A slip filed in 98C (scan 98), probably in Berghman's hand, lists the clear words of the council's letter of 5 January 1804, word for word as the key gives them.
- Berghman wrote a "Translaat" of Berranger's cipher letter (98C scans 18-19); Berranger's covering letter of 24 December 1803 (98C 3) repeats its first part in clear.
- No modern reading was found: nothing in this repository (targets, issues, pull requests, 25 Dec 2026), nothing in a web search.
So the content of Berghman's own letters was known at the time and is in the archive; the council's letters to him (98C) have no clear copy in these volumes, and their decisions appear only in summary in the secret minutes.

## How the count was made
- **Transcription.** Every document was transcribed twice from the images by AI agents; for the council's letters the second transcription was blind (no decodes, no other reading), and the differences were settled on the image, with the other copies of the same letter, before decoding. For Berghman's letters two independent transcriptions (one copying the clerk's words above, one ignoring them), a third blind reading of 105 failing words in the early letters, and the other copies of each letter were merged: where they differ, every reading is kept as an alternative (transcription/<id>.txt: [ab] one sign, (x|y) two spellings).
- **Running the scripts.** They look for the folders `code/`, `settled/`, `work/` and `reading/R_<id>.tsv` of the contributor's project: here these are `scripts/`, `transcription/`, the word lists in `scripts/` and `words/`. Copied to those names, `control.py real` gives the table below (checked on review, 26 Dec 2026).
- **Decoding and counting** (scripts/): the frozen key decodes each run; among the alternatives written down before decoding, the path through the run with most words is taken (scripts/tiers.py). A word counts as read when the decode is a Dutch word, a name, an initial or a period spelling (the word list is built from the archive's own machine text, scripts/lexicon.txt, with hand lists scripts/short_words.txt and scripts/lexicon_extra.txt), or when it equals the clerk's word above it letter for letter. Tiers in words/<id>.tsv: **R** read, no doubtful sign (398); **B** read, a doubtful sign or spelling settled by the key among the listed alternatives (918). Not counted: one key letter skipped by the writer (3), one sign differs (12), writer's slip (3), not read (122), reads only at another key position (13), Berranger's letter not settled (64). Hand judgements with reasons: words/JUDGEMENTS.tsv.
- **Rules declared after freezing** (frozen/CLARIFICATIONS.md, dated): line-filling dashes do not restart the key; in Berghman's hand g/q and one family of curled capitals (I, J, T, F, S, C, E, G, K, L, Z) are not reliably distinct and are treated as alternatives; the single f before the cipher of Elmina is the cipher of d (d'Elmina); split words count once; the word list was tightened after an independent check.
- **Checks.** Agreement with the receiving clerk: of 792 read words in Berghman's letters with a clerk's word above them, 756 agree (650 exactly, 106 up to spelling), 11 are split words where the clerk's word covers one half, and in the 25 that differ are the clerk's misreadings where the key is right (the ship Aurora, not "Augusta"; the brig Marietta, not "Marianne"; the ship John, not "Tom"; Buschman, not "Budhinoo"; Rink, not "Trinte"). The council's letter of 5 January 1804 agrees word for word with the period slip (98C 98). An AI agent that built none of the counts re-decoded them with its own code (check files kept with the project): it reproduced every count and every one of the 1,239 readings then counted, and its corrections to about 35 tiers were applied before the final count.

## Strict and full count, and what chance gives
Four rules were declared after the first decodes had been seen (frozen/CLARIFICATIONS.md): in Berghman's hand g and q are taken as one sign (3); his curled capitals, read by the transcribers as I, J, T, F, S, C, E, G, K, L or Z, are taken as one family (6, 9); the single f before the cipher for Elmina is the cipher of the d of d'Elmina (10). The table counts every group both ways, mechanically (the same alternatives and word test, no hand judgements; the published count adds the hand judgements in words/JUDGEMENTS.tsv).

| group | cipher words | without rules 3, 6, 9, 10 (mechanical) | with them (mechanical) | published (with hand judgements) |
|---|---|---|---|---|
| council letters (98C, 8 letters) | 156 | 141 (90.4%) | 141 (90.4%) | 141 (90.4%) |
| Berghman's letters (98A, 30 letters, 2 lists) | 1,268 (1,262 without rule 10) | 975 (77.3%) | 1,126 (88.8%) | 1,130 (89.1%) |
| Berranger's letter (98C 17) | 109 | 45 (41.3%) | 45 (41.3%) | 45 (41.3%) |
| all | 1,533 (1,527) | 1,161 (76.0%) | 1,312 (85.6%) | 1,316 (85.8%) |
The rules touch only Berghman's hand; the council letters and Berranger's letter do not change. The hand judgements add a few words and remove others (split words counted once, names the clerk confirms, and three council words read again on every copy) and are listed with reasons in words/JUDGEMENTS.tsv.

**Control.** The same transcriptions, alternatives and word test were run under 1,000 random wrong keys (four shifts drawn from 1 to 24; scripts/control.py). With the declared rules the 1,000 wrong keys give on average 41 words of 1,533 (council 2 of 156, Berghman 31 of 1,268, Berranger 8 of 109); the highest is 138. Without the rules: average 29, highest 117. The highest wrong keys share the first two shifts of BEST (2 and 5), which alone turn many short words (de, en, te) into words; among the 838 keys that share no shift with BEST in place, the highest is 90. The real keys give 1,312 (1,161 without the rules). Chance therefore accounts for a few dozen words at most, about 3 % of the count.

## The council letters' open words
Each word was read again by shape, blind, in all three copies (Orig., Dupl., Tripl.); the readings below agree in every copy unless stated. "Signs off" = how far the cipher as written is from the encipherment of the meant word at the same key position.

| letter, word | cipher (all copies) | key gives | word meant | signs off |
|---|---|---|---|---|
| C02 9 | gszynxvyp | engelscen | Engelschen | the h left out by the encipherer |
| C06 6 | fkhyehx | depecce | depeches | h left out and one sign off |
| C06 10 | Pgpsgwc | nlwyork | Newyork | 1 (2nd sign) |
| C06 17 | Uhbi (Orig, Tripl), uhbi/Uhbi | scip | schip | the h left out |
| C06 19 | xkktgswcpl | verzendinf | verzending | 1 (last sign) |
| C06 22 | Awofyu | guines | Guinea | 1 (last sign) |
| C06 23 | xkkngpcyp | vertekken | vertrekken | the r left out |
| C07 6 | gswytgtuu | enderbaas | onderbaas | 1 (1st sign; g, not q, in all copies) |
| C07 19 | xwatgsw | (after a skipped key letter) duyzend | duyzend | 0: the encipherer skipped one key letter (S) after duy |
| C07 20 | awgwypx | guldens on the shifted key | guldens | 0 on the shifted key (g/q at letter 3) |
| C07 21 | my | te on the shifted key | te | 0 on the shifted key |
| C07 22 | gthypkf | eopenen on the shifted key | openen | one sign too many at the start |
| C07 28 | kfgyp | haxen / haoen | a cask measure before "rhum" (not identified) | unknown |
| C07 42 | Rkkwgsn | percenu | percent | 1 (last sign) |
| C09 6 | Mzlt | kusz | kust | 1 (last sign; l or t, no n in any copy) |

Strict count of the council letters: **141 of 156** (three words were added by the blind re-reading, and its readings entered as alternatives in the sources: C04 Suriname, letter 4 read c in all three copies where the first two transcriptions had e; C06 gouverneur, ...fyww in all copies; C07 schip, U for the capital).
The README rule for one-digit slips (14 Nov 2026) covers code groups read with a surviving period key; this key was rebuilt here, so the rule does not apply as written. By analogy only: the 6 one-sign slips seen the same in every copy would give **147 of 156**; the 3 words on the skipped key letter would give 150. Neither figure replaces 141.

## A last blind reading of Berghman's open words (one round)
The 212 cipher words of Berghman's letters that were not read after two transcriptions were located on the page by their scan and the clear words of the line (inv. 98B and the clerk's words served only to find the place) and read once more, blind, from enlarged crops by a reader who had seen no transcription, gloss or decode (fresh/R3.txt in the project). Each new reading was added as one more alternative to its word. After that round and an independent check of every gain (9 lucky fits or misplaced readings removed, 10 readings spoiled by a merge fault restored) 73 more words read; the reading stopped there, as planned. Left: 138 words in Berghman's letters (mostly words no listed reading turns into a word, 13 that read only at another key position, 7 one sign off), one of them damaged by a hole in the paper (98A scan 83).

## Remaining gaps
- **Council letters, 15 cipher words** (C02 1, C06 6, C07 7, C09 1) - blocker: illegible; enciphering slips, letters left out, a skipped key letter and one unidentified word, the same in every surviving copy (see the table above). No clear draft of these letters was found in inv. 50-53, 56-57 or 72. Blocker: the encipherer's errors; a clear draft in the secretary's papers would settle them.
- **Berghman's letters, 138 cipher words** (after one blind re-reading of all 212 that were open) - blocker: illegible; signs of his hand (c/x, k/h, D/O, minim counts, curled capitals) that two or three readers did not read as the key requires, list lines where the key position cannot be fixed, and words under ink or a hole. Their text is known from the clerk's words and from Berghman's copybook (inv. 98B). Blocker: a person's palaeographic reading of the flagged signs (illegible for AI readers).
- **Berranger's letter, 64 cipher words** - blocker: illegible; the running key loses its place where three readers disagree about letter counts in long s, raised hooks and runs of minims; each line decodes in AMEN at some position. Blocker: a palaeographer's count of those strokes; Berghman's Translaat (98C 18-19) gives the text.
- **Not found in these volumes** - blocker: no-key-material; Berghman's cipher letters to the governors (one to Berranger of 3 March 1804 sent "geheel in 't Chijfer" is copied in clear in 98B), the governors' own archives for 1803-06, and the cipher given to Governor Changuion of Curaçao. Not attempted here.

## Escalation

- [x] siblings: all cipher letters of inv. 98A and 98C are in the folder, with their duplicates and triplicates as witnesses
- [x] clear-pages: Berghman's copybook (98B), the slip on 98C scan 98, the Translaat (98C scans 18-19) and the secret minutes (inv. 51, 56, 72) compared; no clear draft of the council letters found
- [x] known-keys: BEST and AMEN tried on both hands; the cipher of Governor Changuion was not found
- [x] print: one web search and this repository; nothing found
- [x] key-rebuild: the key word from the clerk's words, the restart rule from Van der Kemp's slip (98C scan 97)
- [x] retry: one last blind reading of the 212 open words of Berghman's letters; the 15 council words read again in every copy

## Transcription doubts
- Council letters (98C) - read: as settled in transcription/C0*.txt; checked: image, decode, transcription; every difference between the two transcriptions was settled on the enlarged image of the base copy and, where unclear, on the other copies of the same letter; the settled readings and the doubts left open (as [ab]) are in transcription/C0*.txt with a header saying what settled each. The capital that serves both I/J and T in the clerks' hands (Tftx = raad, Izbggf = Guinea) is left open as [ti].
- Berghman's letters (98A) - read: as the alternatives listed in transcription/98A*.txt; checked: image, decode, transcription; doubtful signs are kept as alternatives, not settled one by one: g/q, the curled capital family, (ix|x) where an i-stroke may be the lead-in of his x, and every sign on which the two or three transcriptions disagree. Each transcriber's own doubts are in the comments of transcription/98A*.txt. No person checked the images.
- Berranger's letter - read: as in transcription/S1803.txt; checked: image, decode, transcription; three readings (two complete, one of the 47 doubtful words); the letter-count doubts are listed in the transcription file.
- All documents - read: as above; checked: image, decode, transcription; none checked by a person: the readings were compared with the receiving clerk's words (Berghman) and with the period slip (council letter No 1) only.

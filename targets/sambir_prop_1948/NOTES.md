# OUN Propaganda Report for Sambir, Turka and Stryi (1947–1948)

- **Catalogue ID:** #13064
- **Archive / Shelfmark:** Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 372, vol. 14, ff. 23–25 and 36–37
- **Scan:** `https://avr.org.ua/viewDoc/11512` (56 pp.; ciphered passages on PDF pp. 1–3 [ff. 23–25] and pp. 14–15 [ff. 36–37])
- **Date:** 1 July 1947 to 30 June 1948
- **Language:** Ukrainian (embedded verbatim as fractions inside the MGB's typed Russian translation)
- **Status:** read in part, open avenues (190 of 218 cipher words exact = 87.2%; 27 words with a wrong, missing or extra letter, nine of them without a bracket in the aligned text (`replay.json` does not see these); 1 word with the open sign `9/2`; 1,401 of 1,402 tokens valued)
- **Not a first break:** Daniel Bourdeau (22 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-22/avr2/held.json`, with a transcription (`research/hunt_2026-12-22/avr2/readings/n11512.txt`, the same 1,402 tokens) and a key (`key_11512.json`). That key has other values for about 31 of the 95 signs, nearly all rare ones; they have not been settled one by one. The work in this folder was done without it.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

> **The names.** The people in this file stand under cover names, which are kept, and no private person is named, so nothing was masked here (looked through by the maintainers, 31 December 2026).

## Cipher System

Homophonic book/key-text fraction substitution (`line/letter`) over a Ukrainian key text of at least 47 lines. Across the two ciphered passages (1,402 tokens total: 1,399 fraction tokens + 3 clear two-digit years `47`, `48`, `48`), 96 distinct fraction signs appear, of which 95 are uniquely recovered and 1 (`9/2`, occurring once in `[..]айк`) remains open.

Reassembling the recovered letters by key-text coordinate reveals coherent Ukrainian words in the underlying key text itself — e.g. line 1 begins `на суді вия...`, line 2 begins `ті в які робила...` — providing independent structural confirmation of the homophonic assignments.

## Historical Context

This annual propaganda report covers the OUN underground propaganda network in the Sambir, Turka, and Stryi districts of Drohobych/Lviv oblasts from 1 July 1947 to 30 June 1948. The MGB translated the narrative into Russian but left two sensitive Ukrainian passages in cipher:

1. **Passage 1 (`ff. 23–25`, 772 tokens):** Complete personnel roster and performance evaluations of the district (ORP), nadraion (NRP), and raion (RRP) propaganda referents across Sambir, Khyriv, Dobromyl, Starosambir, Strilky, Turka, Slavsko, Borynia, Stryi, and Skole, naming their cover names (Larin, Taras, Verkhovyna, Boian, Lebid [killed Oct 1947], Ostryi, Arkadii, Trembita, Arkas, Vsevolod, Orbita, Bosyi, Modest, Cheremshyna, Orest, Stepovyi, Chernenko), education levels, and political/organizational assessments.
2. **Passage 2 (`ff. 36–37`, 630 tokens):** Detailed inventory of underground printing equipment, typewriters, cyclostyles, newsprint, carbon paper, ink, woodcut blocks, and cameras across the district, nadraion (NOP), and raion (ROP) offices, closing with the district total: **3 Gutenberg presses, 16 typewriters, 42 kg of ink, 1,004 kg of paper, and 3 cameras**.

## Transcription Doubts

- `3/1` (multiple places: p. 2 L20–21 `неп[і]дпр[и]ємчив[и]й малоакт[и]вн[и]й`, p. 14 L05 `маш[и]нкою`, p. 15 L35 `ш[і]снадцять`, p. 15 L37 `ти[с]яча`) - read: `3/1`; checked: image (3x zoomed crops), decode; clearly typed `3/1` on the MGB carbon copy, reflecting a recurring typist misread of handwritten `3/4` (`и`) and once `1/3` (`с`).
- `1/7 1/8` (p. 2 L02 `у д[ро]гобич`) - read: `1/7 1/8`; checked: image, decode; clearly typed `1/7 1/8` (`ви`), a typist slip for `2/7 2/8` (`ро`).
- `6/1 6/2 4/3 4/2 1/1 4/3 3/5` (p. 15 L31 `п'ятнадцять чертнрк`) - read: `6/1 6/2 4/3 4/2 1/1 4/3 3/5`, as typed; checked: image (3x zoomed crop), decode; all 7 signs are individually confirmed elsewhere in the text, but the intended Ukrainian printing/stationery term (`чертнрк`) is garbled in the MGB typing and left marked `[?]` in the translation.
- `9/2` (p. 1 L06 `[..]айк`) - read: `9/2`; checked: image (3x zoomed crop), decode; occurs once in a 4-letter place/raion abbreviation before `РРП Боян` and is left open (`[..]`).

## Remaining gaps

- 27 words with a wrong, missing or extra letter (`3/1` for `3/4`, `1/7 1/8` for `2/7 2/8` and others, in square brackets in `reading.md`, and `ць`, `практивний`, `середна` twice, `сере`, `боринь`, `дта`, `гутенберівка`, `чертнрк`) - blocker: workable; each correction is a guess at a typing slip until the key text is found or another copy of the report turns up
- `9/2` in `[..]айк` (once) - blocker: no-key-material; one sign, one use
- `чертнрк` (PDF p. 15) - blocker: workable; decodes, no word found

## Escalation

- [x] siblings: the two cipher passages of record 11512 were both read; the other underground entries of the catalogue have other keys
- [x] clear-pages: the Russian translation around the passages leaves them in cipher
- [x] known-keys: the key text of `halaida1945` and of `lemko_rolls_1946` gives other values for the same signs
- [x] print: one web search for the first words of the key text (line 1 `на суді вия...`, line 2 `ті в які робила...`), 28 December 2026: nothing found
- [x] key-rebuild: 95 of 96 signs valued
- [x] retry: the doubtful signs were looked at again on enlarged crops

## Verification

- `python control.py`: 5,000 random permutations of the 95-sign homophonic key over all 1,398 valued fraction tokens; true key passes with `z > 15`, `p = 0.0002` (0/5,000 nulls reach the true score).
- `python docs/_replay.py sambir_prop_1948 --check`: exits 0; all 18 typist-slip emendations are explicitly bracketed, 1 open sign (`9/2`), 0 silent, 0 dropped.

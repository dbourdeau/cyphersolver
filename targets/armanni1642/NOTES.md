# Vincenzo Armanni, Cologne, 21 September and 5 October 1642 — ASI 4th ser., XII, pp. 344-345, and XV, p. 17 (cat. 13087)

**Status:** in progress (read in part: 23 of 34 cipher words exact = 67.6%; 5 October 17 of 26, 2 with a corrected letter, 7 open codes; 21 September 6 of 8; alphabetical key recovered from ASI 4th ser. Vol. XV p. 17, 73 of 84 tokens in R01–R10 valued, word separator `28` included; the codes `27, 38, 55, 57, 63, 70, 82` remain open; the letter of 21 September 1642 in ASI 4th ser. Vol. XII, pp. 344-345, was added on 1 Jan 2027, issue #5918).

**Not a first break.** Daniel Bourdeau (23 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-23/print_runs/held.json`. The work in this folder was done without it.

## Source
- **Author & Date:** Vincenzo Armanni (secretary to papal nuncio Carlo Rossetti at Cologne), postscript to letter of 5 October 1642 to his brother.
- **Printed edition:** Giuseppe Mazzatinti (ed.), *Lettere politiche dal 1642 al 1644 di Vincenzo Armanni*, *Archivio storico italiano*, 4th series, Vol. XV (Florence, 1885), p. 17 (Internet Archive `ArchivioStoricoItaliano4s15`, leaf 30).
- **Catalogue:** Cyphersolver catalogue `#13087` (which also cites ASI 4th ser. Vol. XII: pp. 344-345, added from issue #5918).

## Cipher System
A two-row alphabetical numerical substitution with word separators `28`, `26` and `25` and nomenclator codes:
- **Row 1 (`11–21`):** `11=a`, `13=c`, `14=d`, `15=e`, `17=g`, `19=i`, `20=t`, `21=u/v`
- **Row 2 (`29–99`, tens ending in `9`):** `29=l`, `39=m`, `49=n`, `59=o`, `69=p`, `89=r`, `99=s`
- **Special signs:** `28` = word separator/null (8 occurrences between words); `X` = homophone for `a` (2 occurrences: `di [m]ano`, `mia`).
- **Single-occurrence (`probable`) letter entries:** `17=g` (in `luogo`), `69=p` (in `padr[o]ne`) — both independently fixed by the exact alphabetical progression.

## The letter of 21 September 1642 (ASI 4th ser., XII, pp. 344-345)

Contributed by Alex4DB, with Claude Opus 5.6 ([issue #5918](https://github.com/dbourdeau/cyphersolver/issues/5918), 1 January 2027). The date stands at the foot of the letter, "Colonia, 21 Settembre 1642" (p. 346). Four short passages, 34 numbers: "la Regina madre fosse **morta di vileno**", "un quadro del**la [70]**", "dicendo essere **[38]la la** loro **traditora**". Read: **6 of 8 cipher words**; the two open codes are holes.

The key of this folder gives them without any change, which is a good test of it: 28 of the 34 numbers already had a value. New: `25` and `26` stand between words, like `28`. So `57 26` on p. 17 of Vol. XV is one code word, and that page has 26 cipher words, not 28.

The contributor also proposes `70` = *Regina*, `38` = *quel*, and `27` as a further separator. `70` fits *Regina* in both volumes but rests on two places. `27` fits as a separator in "mi 27 ma", but "ne la 27 si scriveva" seems to need a word. All three stay open.

## Remaining gaps
1. **Open nomenclator codes on p. 17 (6 codes; `38` is on p. 345 of Vol. XII):**
   - `57` (2×: `una 57 26`, `te le mie 57 26`, with the separator `26`): contextually *lettera / lettere* (or *cifra / cifre*) - blocker: too-short.
   - `27` (3×: `ne la 27 si scriveva`, `82 27 63`, `mi 27 ma`): *che* would fit the first two (*nella [che] si scriveva [82] [che] [63] havrebbe lasciato*; so the draft of 23 December 2026), not the third.
   - `82 27 63` (1×: subject of `havrebbe lasciato il secretario in suo luogo`, likely a person/title such as Rossetti/Nuncio).
   - `70` (1× standalone: `in S. Martino appresso la 70`, likely *Regina*, which also fits "un quadro della 70", XII p. 345).
   - `38` (1×, XII p. 345): *quel* in *quella* (suggested).
   - `55` (1× standalone: `che trattano d'55`, likely *Inghilterra*).
2. **ASI 4th series Vol. XII:** Done 1 Jan 2027: Vol. XII has one letter with cipher (21 Sept 1642). Alex4DB searched ASI XI, XII, XV, XVIII and XIX in machine text and found no other passage. The originals are at Gubbio (Biblioteca Sperelliana, Archivio Armanni; as the contributor gives it) and were not seen.

## Escalation
- [x] siblings: done 1 Jan 2027, Vol. XII, pp. 344-345. The alphabet slots `12=b, 16=f, 18=h, 79=q` do not occur there either.
- [x] print: the five volumes of the edition were searched in machine text by the contributor; no other cipher passage.

## Verification
- **Key replay (`docs/_replay.py`):** 0.0% unmarked differences across R01–R10 and S01–S04.
- **Statistical null control (`control.py`):** 10,000 random value-permutation trials over the 16 alphabetical codes scored by Italian bigram log-likelihood pass with 0/10,000 exceedances (p < 0.0001).

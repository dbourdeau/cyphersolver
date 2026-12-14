# bourdeaux1808: Bourdeaux (St Petersburg) to The Hague, 1808 (Nationaal Archief, 2.01.08, inv. 319)

Status: **partial key rebuilt and validated on one held-out letter. This is a validated key, not a reading:** on the
held-out letter the validated (HIGH) codes decode 72 of the 282 words of the clear copy. Contributed by Brice Dudout
(L'Europe chiffrée), 7 Dec 2026.

**The transcriptions, alignments, key and measurement were made by AI agents (Claude agents, including one API
request for the key proposal) run by Brice Dudout. No person has checked them.**

## Source

Nationaal Archief, The Hague, 2.01.08 (Ministerie van Buitenlandse Zaken 1796-1810), inv. 319: letters of Bourdeaux,
the Dutch envoy then at St Petersburg, 1808. Each cipher letter used here has its clear copy, in French, bound after it,
so the plain text is known; the work is to rebuild the code and test it. **No image and no crop is in this repository**
(licence not checked on the inventory page).

Letters used:

| letter | date | cipher (scans) | clear copy | groups | role |
|---|---|---|---|---|---|
| N° 5 | 23 Feb 1808 | 0537R, 0538L, 0540R, 0541L | 0538R-0539L | 593 | training |
| N° 9 | 4 Mar 1808 | 0553R, 0554L, 0556R | 0554R-0555L | 464 | training |
| N° 10 | 11 Mar 1808 | 0557R, 0558L | 0558R-0559L | 387 | held out (L319-0557) |

N° 10 reports the taking of Helsingfors, the campaign against Sweden in Finland, dearth in Livonia, the departure of
the Mecklenburg envoy baron von Lützow for Paris and the meeting of the two Emperors (summary of the clear copy).

## The code

Same construction as the Berlin code of 1799-1800 (`targets/bourdeaux1799`), but another repertory and in French:
numbers of 1-3 digits with a superscript mark that names an alphabetical section (`~` A-D, `"` D-I, `v` I-O, no mark
O-S, `:` S-V, `+` names and titles, `=` rare), numbers growing inside a section, homophones for frequent words, many
syllables (-ment 459v, -ent 446", -tion 257:), about 1.4 groups per word. Each letter opens with 14-16 groups and ends
with 13-17 groups that have no counterpart in the clear copy (probably nulls). The section structure was found after
an alignment made without marks or numeric order, and checked against controls (`dudout/inv319-fr/TEMOINS-FR-v0.txt`):
mutual information mark x initial 1.28 bit for table v0 (HIGH+MED, 193 aligned codes) against at most 0.66 (mean 0.45) in 200 permuted tables.
Compared with the Berlin table: 47 shared codes, no shared value.

## Files

- `key.tsv`: the 170 HIGH codes validated by the held-out test (= `dudout/inv319-fr/TABLE-FR-v1-HIGH.tsv`).
- `dudout/inv319-fr/`: `TABLE-FR-v1.tsv` (HIGH+MED, 417 codes, not validated), `TABLE-FR-v0.tsv` (first table),
  `KEY-FR-v1-opus.tsv` (the API key proposal, 687 codes with classes), its notes on sections and on the preamble/tail,
  `transcriptions/` (passes A and B, arbiter, fusion), `clairs/` (clear copies, two passes), `alignements/`, `scripts/`,
  rules and freeze hashes.
- `dudout/`: pre-registration `PREREG-L319-0557.md` with `.sha256`, `.tsq`, `.tsr` (freetsa.org, 5 Dec 2026 10:05:36 GMT),
  the earlier draft for the Dutch table (never timestamped, kept), `GELS-L319-0557.sha256` (cipher frozen 00:15:22 UTC
  before the clear copy was opened; clear copy frozen 00:17:22 UTC before the run), `RESULTAT-L319-0557.md/.txt`,
  `BILAN-FRANCAIS-1808.md` (full report, French), and `L319-0557-decode-HIGH.txt` (output of the HIGH key on N° 10).
  Files are in French, as written during the work.

## Reproduce the held-out result

From `targets/bourdeaux1808/dudout`:

    /usr/bin/python3 -I inv319-fr/scripts/mesure_fr.py inv319-fr/TABLE-FR-v1-HIGH.tsv inv319-fr/transcriptions/L319-0557-chiffre.txt inv319-fr/clairs/L319-0557-clair.txt 1808 200

Output: `score=0.8889 mots_decodes=72 groupes=383 mots_clair=282 ctrl_max=0.3934 ctrl_moy=0.2717 ecart=0.4954`
(threshold: score >= 0.85, gap >= +0.30 over the best of 200 permuted keys, at least 40 decoded words).
`shasum -a 256 -c GELS-L319-0557.sha256 PREREG-L319-0557.sha256` checks the frozen files.

## Doubts to keep in mind

- One held-out letter. The margin is comfortable on the gap (+0.50) and on the word count (72), thinner on the score
  (0.889 for 0.85).
- Only HIGH codes are validated. In-sample, HIGH+MED gave 0.91 / 0.78 on the two training letters, so HIGH+MED would
  probably fail; MED and LOW values are proposals.
- Access to N° 10: the HD scans were not opened or transcribed before the key table was frozen. Low-resolution
  thumbnails covering 0557 and 0558 had been seen on 4 and 5 Dec (nothing transcribed), and the orchestrating agent saw
  the cipher halves at 900 px to place the crop bands before the cipher freeze. The clear-copy pages (0558R, 0559,
  0560) were opened only after the cipher freeze (`GELS-L319-0557.sha256`, `RESULTAT-L319-0557.md`). The freetsa
  timestamp covers the 5 Dec pre-registration only, not the freeze times.
- HIGH alone scored 0.96 and 0.91 in-sample (175 and 86 words); these scores chose the class and are not a validation.
- 72 of 282 words: the key does not read the letter; the clear copy does.
- The first two blind passes on N° 10 (5 Dec) were cut by a usage limit before any transcription was written; the
  passes were restarted from scratch on 7 Dec (stated in `RESULTAT-L319-0557.md`).
- The pre-registration was rewritten for the French table on 5 Dec before it was timestamped; the earlier draft (Dutch
  table, never timestamped) is kept.

## Transcription doubts

- 867*, 48*, 162* (N° 10, 0557R) and 454* (0558L) - read: number with a mark both passes read as `*`; checked:
  two blind passes agree, not decoded (the script skips `*`); unresolved
- 822v, 537v (N° 5 "N.° 2", N° 9 "Impériale à") - read: as transcribed; one code with two values; checked: decode only;
  unresolved
- 115/115v, 145/145v, 521"/521~, 733"/733v, 99+/99= - read: same number with two marks and the same value; checked:
  decode only; may be one mark misread; to check on the image
- Other doubts of the passes: `dudout/inv319-fr/transcriptions/A-TRANCHER-319.txt` and the arbitration files.

## Prior art and credit

Checked in the maintainer review of 8 Dec 2026 (issue #1516): inv. 319 is not in catalogue.json, research/leads.json, any other target, the local DECODE list (`research/nationaal_archief/decode_dutch.json`: the 2.01.08 records are R1943, inv. 325, and R1944-R1946, inv. 257) or Cryptoole (inv. 257 and 318 only). Brice Dudout is therefore credited `new cipher` for bringing the volume in (CONTRIBUTING "How credit is recorded", #969); not `new cipher with solution`, since no document is read.

## Remaining gaps

- MED and LOW codes not validated: blocker `no-key-material` (more pairs from inv. 319 would test them).
- A second held-out letter is untried: blocker `not-attempted`.
- Relation to R1941 (Spaen, 1808) not checked.

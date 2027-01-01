# Giuliano Caprile (Eger) to Bonaventura Pistofilo, 9 March 1519: the 1519 two-tier cipher (catalogue 157, R1128) — NOTES

Status: in progress (R1128 read in part, 3 Dec 2026, by Brice Dudout, `dudout/`, PR #1208: 51 of about 169 words sure; the write-up is HELD: docs/caprile1519.html is the old page and is not redone until the key-sheet step is done; it stays in progress because the known-keys step is open: the archivists' key sheet, ASMo Cifrario b. 8 fasc. 4, is not yet applied as a whole to R1128). 27 Oct 2026: a 19th-century reconstruction of this key is printed in Cremonini 2017 (found by Michael Brackx, issue #121); the originals are ASMo Cifrario b. 8 fasc. 4

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Split on 14 Oct 2026 under the one-key rule (George Lasry, 14 Oct 2026): one entry per key. This folder held the whole
Caprile/Cistarelli file (ASMo Ungheria b. 4, DECODE R1128–R1139) with three ciphers. It now keeps the **1519 two-tier
cipher**: R1128, the only 1519 letter with no decipherment, and its siblings R1129–R1135 (same cipher, deciphered in
1882 or interlined) as key material. The 1520–21 homophonic sign cipher (R1136, R1138, R1139, Vestigia 1920, 1921) is a
different cipher, with its own page ([`targets/caprile1520/`](../caprile1520/), docs/caprile1520.html), and so is
Alfonso Cistarelli's figure cipher (R1137, [`targets/cistarelli1520/`](../cistarelli1520/), docs/cistarelli1520.html).
Shared material stays here: `decode/` (DECODE record pages R1126–R1140), `vestigia/` (search results and record JSONs),
the generic annealers `anneal.py` and `fastanneal.py` (also imported by the other two folders), `knownkeys.py` (known-keys
test for R1128 and R1137), and the images (`img/`, git-ignored; main checkout `targets/caprile1519/img/`).

Left to do (updated 3 Dec 2026): apply the archivists' key sheet (ASMo Cifrario b. 8 fasc. 4) as a whole to R1128 (known-keys step);
a UV or raking-light photograph for the faded right half. The earlier plan (transcribe R1132 against 6b and R1131 against 5b,
refit the 1519 table; the factorised rebuild failed, `syl_fact.py`) was overtaken by Brice Dudout's K08 syllabary.

**Verdict (updated 3 Dec 2026).** R1128 (9 Mar 1519, nine lines of cipher (286 columns in the full transcription) and a clear
postscript, about Caprile's own lawsuit) is **read in part**: key from external plaintext (K08, trained on the 1882 sibling
decipherments), 51 of about 169 words sure; the faded right half is traces only. Of the other 1519 letters in the same cipher,
R1129-R1135 were read at the time or in 1882 (clear copies filed as "b"/"c", or interlinear glosses). Before 3 Dec 2026 this
entry read "seven lines, not read, attempted, open"; that is superseded by the section of 3 Dec 2026 below.

ASMo, Ambasciatori, Ungheria b. 4 (Caprile 1519–20 file = "b. 4/23"; 1520–21 file = "b. 4/28"; Cistarelli = "b. 4/26").
DECODE R1128–R1139 (R1137 is Cistarelli). Images fetched with the shared cookie into `img/` (git-ignored). Vestigia
(public) search results in `vestigia/search_*.json`; record JSONs `vestigia/v*.json`; images `img/v/`.

## Record map of the whole file

| DECODE | ASMo no. | Vestigia | date | DECODE status | clear copy / gloss | cipher system (entry) |
|---|---|---|---|---|---|---|
| R1128 | 1519–20 no. 1 | 1853 | 9 Mar 1519 | partial | none found; 7 cipher lines + clear postscript | 1519 two-tier (this entry) |
| R1129 | no. 3a | 1855 | 20 Apr 1519 | decrypted | 3b, 3c (V1856–1857) | 1519 two-tier (this entry, key material) |
| R1130 | no. 4a | 1858 | 1 May 1519 | decrypted | 4b, 4c (V1859–1860) | 1519 two-tier (key material) |
| R1131 | no. 5a | 1861 | 12 May 1519 | partial | 5b, 5c (V1862–1863) | 1519 two-tier (key material) |
| R1132 | no. 6a | 1864 | May 1519 | decrypted | 6b, 6c (V1865–1866) | 1519 two-tier (key material) |
| R1133 | no. 7a | 1867 | May 1519 | decrypted | 7b, 7c (V1868–1869) | 1519 two-tier (key material) |
| R1134 | no. 8a | 1870 | 12/15 Jun 1519 | partial | 8b, 8c (V1871–1872), covering pp. 1–3 only; pp. 4–5 are a second letter (Buda 15 Jun) in clear with cipher insertions, no decipherment | 1519 two-tier (key material) |
| R1135 | no. 10a | 1874 | 1519 | partial | 10b (V1875, 19th-c. copy, gaps); interlinear gloss on the leaf | 1519 two-tier (key material) |
| R1136 | no. 11 | 1876 | 8 Mar 1520 | partial | none found | 1520–21 sign cipher (caprile1520) |
| R1137 | Cistarelli no. 3 | 1904 | 25 Jul 1520 | partial | none found | two-digit numeric (cistarelli1520) |
| R1138 | 1520–21 no. 10 | 1919 | 16 Feb 1521 (DECODE 6 Feb) | partial | none found; slip | 1520–21 sign cipher (caprile1520) |
| R1139 | 1520–21 no. 13 | 1922 | 6 Apr 1521 | partial | none found; slip | 1520–21 sign cipher (caprile1520) |

## The 1519 cipher

Each cipher unit is a base glyph (7, m, n, L, t, 4, a …) with a small letter written above it. R1135's clear lines
between the cipher lines are an interlinear gloss ("questa cavalcata respondere che in vero è cosa che mo[lto]" = the
10b copy's text).

## Prior work

- ASMo inventory (`lit/asmo_ungheria.pdf`), Caprili 1519–20: "mancano quasi tutte le decifrature di dispacci, le qual
  sono state cavate solo nel 1882". The "b"/"c" items of nos. 3–8 and 10 are those 1882 decipherments (7b is a pencil
  copy beginning "Sire, quantunque io tenga per certo…"). No. 1 (R1128) has none.

## R1128 (9 Mar 1519), attempted 21 Sept and 2 Oct 2026 (not read then; read in part on 3 Dec 2026, see below)

Two-tier sign cipher of 1519 (9 lines, 183 columns in `t1519.txt`). Its clear part and no. 2 (V1854, "In un'altra mia ve
mandai in zifra…") show the subject is Caprile's own lawsuit at Rome ("le ragioni mie … l'adversario").

What the attempt established about the 1519 system (from R1133 = no. 7a against its 1882 decipherment 7c, `crib1519.md`;
full column transcription `t1133_full.txt`, 27 lines, 1327 columns, 16 % illegible in a faded band):
- The 1519 letters are copies of reports to the King of France ("Sire", "vostra maestà christianissima": the 1519
  imperial election, Joachim [Moltzan?] at the Polish court, Poncet, the Polish and Hungarian votes).
- A column (small sign above a base sign 7, m, n, a, t, 4) is **one plaintext letter, homophonic**: "oratore" =
  L/7 -/n u/7 x/7 c/7 m/n -/a. Seeded EM (`syl_em2.py`) holds c/7 = o (33×), L/7 = o (24), m/n = r (22), x/7 = t (19),
  -/n = r (13), u/7 = a (12), -/a = e (8), d/m = i (`fixed1519.json`).
- A **bracket-L sign with an inner sign is a nomenclator word**: the run [d][s][&] recurs exactly where 7c has "de
  vostra maesta" (lines 3 and 4). [d] = de, [s] = vostra, [&] = maesta. 245 of 1327 columns in R1133 are such codes.
- 1882 decipherment: 2,177 letters for R1133.

Why R1128 stays unread: 39 of its 183 columns are code words (the codebook is known for three), and only 9 of some 40
letter-column types have reliable values; a language-model anneal over R1133+R1134+R1128 with those fixed
(`ann1519.py`, `key1519_ann.json`) gives only scattered words. Next step: a second, careful transcription of R1133 and of
another 1882-paired letter (R1131/5b, R1132/6b) line by line against the decipherment, to fill the letter table and the
codebook, then R1128.

## The archivists' key (Cremonini 2017)

Found by Michael Brackx (issue #121, 27 Oct 2026, from his checkpoint `historical-cypher/targets/caprile1519/r1132_6b/`);
the citation and pages checked here on 27 Oct 2026.

- Patrizia Cremonini, "Note sulle testimonianze dell'Archivio di Stato di Modena …", *Rivista di Studi Ungheresi* XVI
  (2017), 105-154. PDF p. 33 (printed p. 137): "Cifrario n. 5. Cifra con Ungheria (1519) – Card. d'Este e Caprile
  Giuliano, ricostruita dagli archivisti nel secolo XIX", n. 80: ASMo, A.S.E., Cancelleria, Cifrario, b. 8, fasc. 4
  "Cifre". PDF p. 49 (printed p. 153) reproduces the key sheets as figs. 17.1-17.3: alphabet, "doppie", syllable rows, a
  repertory and the archivists' note. The note says the 1519 Caprile dispatches were copies of letters Ippolito d'Este
  sent to the French king on the imperial election, which matches what R1133 showed.
- Resolution: the embedded images are about 350 x 470 px each, too small to transcribe sign by sign. The originals at
  ASMo (b. 8 fasc. 4) are the real key. The PDF is not in git (a copy fetched for the 27 Oct review is in the session
  scratchpad only).
- Somogyi's description of the system, as reported by Brackx, **not checked here**: W. Somogyi Judit, *Kéziratos
  szöveg(re)produkció Itáliában a kora újkor kezdetén*, p. 237: 252 symbols, 144 of them syllables (14 doubled
  consonants, 85 two-letter, 45 three/four-letter syllables such as *cra*, *stro*); shelfmark given as ASMo Cifrari,
  Cifre con Ambasciatori … sec. XVI, b. 5, fasc. 1, which differs from Cremonini's (flagged by Brackx).
- A second pointer to b. 8 fasc. 4: *Segrete scritture estensi* (ASMo 2020), pp. 129-130 (Brackx's note, not checked).

## Brackx 2026 (issue #121)

Michael Brackx (https://github.com/brackxm), issue #121, 27 Oct 2026; OpenAI Codex-assisted inspection, Python/Pillow.
Contributor's provisional evidence, not a reading:

- **BO** = a tall d-like upper with a lower loop over the n base, fitted on R1134 against the 1882 copy 8c (*bon conto*);
  kept as a provisional BO at R1128 L01 position 8. Consistent with our R1130/4c finding (base n = *o*). One value on one
  faint occurrence.
- **Frozen transfer test on R1134** against 8c: 40 pairs, 37 assigned, 3 abstentions; 32 exact, 5 different
  (DE/DI, I/N twice, SI/SE, R/RE), 32/37 = 86.5%, short of his own 95% target. The plaintext was seen before the test,
  so it is not a blind test. Recounted here from his `E53_comparison.json` (40 / 32 / 5 / 3, as stated). The I/N
  look-alike is the main failure.
- **Column-shift diagnosis** for our `t1519.txt`: some small upper signs sit right of their base and were assigned to
  the next column (his example: R1128 L02 cols 11-16). Not yet checked here; it may explain why every table so far
  scores like a random key on R1128. His working table: 78 groups / 74 values (`visual_key_v21_training.json`,
  "reference-assisted, not held out").
- His R1128 fragment "uno al[?tro], per il che non mi è [?pa]rso tempo" (*tro* and *pa* supplied from context) is a
  proposal, not a reading under our bar.
- He confirms R1134 faces 4-5 are a second letter, Buda 15 June 1519 (already in the record map).

## Log

- 2026-09-21: DECODE R1126–R1140 metadata and images; Vestigia searches "Caprile" (52) and "Cistarelli" (20);
  contact sheets of every page. Literature: ASMo inventory (1882 decipherments). R1133 against 7c (`crib1519.md`,
  `t1133_full.txt`, `syl_em2.py`); R1128 anneal (`ann1519.py`) gives scattered words only.

- 2026-09-21/22 (Fantini session, `pair5/`, `pair8/`, `pairX/`): R1131/5b alignment fails (water stain; no better than shuffled). R1134 pp. 4–5 carry no interlinear gloss (corrected in the table). **R1130 against 4c shows the 1519 cipher is syllabic**: upper sign ≈ consonant, base ≈ vowel (7 none, m e, n o), bracket-L = CV syllables ([y] te, [m] re, [&] to, [s] si, [L] ra); `intertenere` = y/7 9/7 [y] c/7 [y] z/m [m]; ~20 values, held-out 16/18 vs shuffled 8.1 (`pairX/t.txt`, `plain.txt`, `key.json`). The one-letter-per-column values in `fixed1519.json` conflict with it and should be rechecked. A control-validated syllabary annealer is in `targets/jantini1517/syl_anneal.py`.

- 2026-10-02: known keys on R1128 (`knownkeys.py r1128`): the R1130/4c syllabary covers 32 % of columns and scores like a random key (LM -3.22 vs -3.24), fixed1519 covers 13 %, key1519_ann is fitted on R1128 itself (no evidence). Factorised syllabary (upper = consonant, base = vowel) trained on R1130/4c + R1133/7c (`syl_fact.py`): the base tier fits (7 none, m e, n o) but the upper tier does not, and the R1128 decode scores LM -2.92 against -2.41 for permuted tables (worse than control).

- 2026-10-14: split (one key per entry). The 1520–21 files moved to `../caprile1520/`, the R1137 files to
  `../cistarelli1520/`; `knownkeys.py` now reads `../cistarelli1520/r1137_transcription.txt`.

## 3 Dec 2026: R1128 read in part (`dudout/`, PR #1208, Brice Dudout)

Brice Dudout's folder `dudout/` (README and `R1128_reading.md` there) reads R1128 in part with his **K08 syllabary**: the
upper sign gives a vowel and an index, the base a consonant group chosen by that index, bracket-L signs code words. K08 was
trained by EM against the 1882 decipherments of R1129-R1134, seeded with `pairX/` and the `t1133_full.txt`/R1131
transcriptions here, plus one cell (9/n = fa) from the archivists' key sheet (ASMo Cifrario b. 8 fasc. 4). Check on
R1135/10b: 0.771 of characters against 0.334 for the best of 200 shuffled keys (R1135 had served before: not held out).
The faded right half was transcribed blind from new ASMo photographs (Opus passes A, B, C; an independent pass F by Fable,
Anthropic API). The decryption re-made from key and transcription with `dudout/decode_r1128.py` is identical.

- Readable left part: 75 words, **51 sure (68.0 %)**, 6 probable, 4 restored, 14 unresolved.
- Whole letter, about 169 words (estimate): 51 sure (about 30.2 %), 10 probable, 4 restored, about 104 unresolved.
- Maintainer review (3 Dec 2026): *quale* (l. 1) and *sempre* (l. 8), moved to sure by the contributor because pass B and
  Fable's pass F agree on all their columns, are counted probable: two model passes are not a blind human call (25 Nov
  rule), and a reading by Fable never moves a word to sure. {et} {contra} (l. 1) rest on Fable alone.
- Gist: "uno altro, per il che non mi è parso [tempo]" (l. 2), "io mi ho lassato transcorrere più in ..." (l. 4), "mia
  {lite}" (l. 6), the subscription "da quel vero et devotissimo suo [humil] servitore" (l. 7) and "o in altro che la si degni
  comandarmi, che ... {sempre}" (l. 8). Michael Brackx's fragment v30 (issue #121) has the same words in l. 2-3; Brice's come
  from his own key and transcription.

## Remaining gaps

- R1128, faded right half of lines 1-8 (about 104 words, estimate) - blocker: needs-physical-access; traces only on the DECODE, Vestigia and new ASMo photographs; needs a UV or raking-light photograph of the original
- R1128, two cells to look at on a better image: L02:20 and L03:13, *q* or *7* - blocker: illegible; named by Mikael Hammarlind (issue #6011, 1 January 2027)
- R1128, readable left part: 14 unresolved and 10 probable or restored words - blocker: not-attempted; syllables that make no word under K08, trained on the 1882 sibling decipherments and not held-out-tested; cells &/q, 9r/q and a/7 never or weakly seen in training. Next: apply the archivists' key sheet (Cifrario b. 8 fasc. 4, newly photographed at ASMo) as a whole; only one cell is used so far. Earlier gap (before 3 Dec 2026): R1128 unread, "left-open", key rebuildable from R1131/R1132 against 5b/6b; Brackx's column-shift diagnosis (issue #121) was taken into Brice Dudout's re-transcription C10

## Escalation

- [x] siblings: R1126-R1140 and Vestigia files opened; 1882 b/c decipherments found for R1129-R1135 (2 Oct 2026)
- [x] clear-pages: b/c items identified as 1882 decipherments; R1135 interlinear gloss; R1128 has none
- [ ] known-keys: 3 Dec 2026: one cell (9/n = fa) of the archivists' key sheet, newly photographed at ASMo, is in Brice Dudout's K08; the sheet is not yet applied as a whole. Reopened 27 Oct 2026: Cremonini 2017 prints the ASMo archivists' 19th-century key (b. 8 fasc. 4, figs. 17.1-17.3; pointer from Brackx, issue #121), not yet applied. Earlier, 2 Oct 2026 (`knownkeys.py`): the 1519 tables (pairX syllabary, fixed1519, key1519_ann) on R1128 give no signal against a random-key control; the 1520-21 key (`../caprile1520/key21.json`) is another system; Fantini's 1517-18 letters (jantini1517) are the same family but not this key
- [x] print: ASMo inventory; nothing printed for R1128 (the letter); for the key, Cremonini 2017 figs. 17.1-17.3 (low resolution) and Somogyi, Kéziratos szöveg(re)produkció p. 237 (system described; reported by Brackx, not checked)
- [x] key-rebuild: seeded EM on R1133/7c (one letter per column) and R1130/4c (syllabary); factorised syllabary rebuild (failed); 3 Dec 2026: Brice Dudout's K08 syllabary by EM on the 1882 decipherments of R1129-R1134 (works in part, `dudout/`)
- [x] retry: R1128 decoded with every 1519 table (2 Oct 2026); nothing reads. Still open as work: the key from R1131/R1132 against 5b/6b

## 1 Jan 2027: the printed key sheet against K08 (Mikael Hammarlind, issue #6011)

His comparison, not repeated here: 17 values of the sheet printed in Cremonini 2017 agree with K08 at 45 places of R1128, and
30 values from a sister letter at 115 places. K08 was in view while the values were lined up, so this is not an independent
test. The transcription and the state of the reading do not change.

## 28 Oct 2026: Brackx's gist (issue #121), taken in

Copied unchanged into `brackx/` from https://gist.github.com/brackxm/ecaed08322b06c385ed1886a3a1e3692 (revision
63c1edf1b88b, 28 Oct 2026; he allows copying under the project licence, CC BY 4.0 / MIT, with credit). His tools: OpenAI
Codex-assisted visual inspection with Python/Pillow; claims checked against the photographs (his statement).

- **Repairs.** `apply_repairs_brackx.py` (our own code) checks his 18 repairs of R1128 L01, L02, L05 and L08 against
  `t1519.txt`: all 18 `old` readings match token for token (columns counted from 1), no mismatches. The result is
  `t1519_r1128_repaired.txt` (R1128 only); `t1519.txt` itself is unchanged until the column-shift test below is run.
- **Column-shift test (his diagnosis that small upper signs were assigned to the next base): not yet run** on the
  repaired lines; do it before any new key scoring.
- **His reading** (`brackx/r1128_v30_partial.txt`, nine lines, *meserioa ... uno altro, per il che non mi e parso tempo ...
  da quel vero et devotessimo suo humil servitore*) is a fitted working hypothesis, not a reading: the values were fitted on
  the sibling letters with the target in view; the one frozen transfer test (R1134, 40 pairs) gave 32 of 37 assigned,
  86.5%, below its 95% goal. R1128 stays *not read*.

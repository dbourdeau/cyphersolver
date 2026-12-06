# Johann Joachim von Rusdorff to Axel Oxenstierna, The Hague, 1628 (Riksarkivet, DECODE R4333-R4335)

Status: read in part (6 Dec 2026): R4334 and R4335 read (London 1624, a one-letter shift; contributed, PR #1337); R4333 transcribed and attacked, not read; the key box is untried.

Split on 14 Oct 2026 from `riksarkivet1628` under the one-key rule (George Lasry, 14 Oct 2026). Catalogue item 207
bundled 14 Riksarkivet records; they are unrelated ciphers, each now with its own entry: the Bremen letters of 1631
([`targets/riksarkivet1628/`](../riksarkivet1628/NOTES.md), read), R4282 (George Lasry's
[`targets/decode4282/`](../decode4282/NOTES.md)), R4284 ([`targets/riksarkivet4284/`](../riksarkivet4284/NOTES.md)),
R4306 (George Lasry's [`targets/sweden4306/`](../sweden4306/NOTES.md)) and E 708, 1633
([`targets/oxenstierna1633/`](../oxenstierna1633/NOTES.md)). Each is a different cipher, with its own page. The five
Rusdorff letters were kept together here because they are one correspondence.

**21 Oct 2026: R4336 and R4337 moved to [`targets/rusdorff1625/`](../rusdorff1625/NOTES.md).** George Lasry recovered
their key (PR 72): three Latin letters from London, February 1625, in a homophonic table (16-87, homophones 24 apart)
with an alphabetical three-digit nomenclator (187-760). R4333 cannot be in that table: it is German and uses numbers
8-13 and 100-107. R4334 and R4335 are listed on DECODE as "Alphabet". So R4333-R4335 are a different cipher, with
their own entry here; whether they share one key among themselves is not established.

Work date: 2026-09-21 (survey). Catalogue item 207 (class A), still open for these records.

## The documents

DECODE R4333-R4335, "Riksarkivet_Rusdorff_Oxenstierna_1628-1" to "-3" (4, 3 and 3 phone photographs,
2448 x 3264, public records; not committed). The volume is Oxenstierna af Södermöre, Ser. B, E 701 (spine on R4333
image 2). DECODE: 1628, no sender, receiver or language, Non-decrypted; symbol set "Numerical" (R4333, R4336, R4337) and
"Alphabet" (R4334, R4335). R4336/R4337 turned out to be London 1625 (see rusdorff1625). Johann Joachim von Rusdorff, the Palatine diplomat, wrote from The Hague. The archive's
description says the letters are "in many cases annotated as unsolved cipher".

R4333 image 1 carries a short German sentence with a run of figures: *… 120. 65. 47. 83. 56. 103. 61. 77. …*
(two- and three-digit numbers separated by dots, among clear words).

## Work log

1. (21 Sept 2026) Records and images fetched with the catalogue-207 group; letters identified and surveyed.
2. (14 Oct 2026) Split from riksarkivet1628; R4333 images 1-2 viewed again for the snip. No transcription, no attack.
3. (21 Oct 2026) George Lasry's PR 72 merged; R4336/R4337 moved to rusdorff1625. R4333 image 3 viewed: a German
   letter with dotted numbers 8-107 between clear words, outside the rusdorff1625 table. Prior-solution search for the
   correspondence (see rusdorff1625 NOTES): Kröger 1876 (pp. 9-10) reports Rusdorf's own copybook of his Oxenstierna
   letters 1624-1628 at the Landesbibliothek Kassel (now UB Kassel, vol. 3 of his papers), unprinted in 1876: a likely
   clear-text source for these letters too. Not consulted.

## Remaining gaps
- R4333 (German slip, 171 numbers, 62 distinct) - blocker: no-key-material; the key-box records are still not tried (17 of 21 candidates need a DECODE login; a registered account gets the same placeholder). Transcribed and attacked 5-6 Dec 2026 without a reading. Already tried: every key in the repository, four open key-box records, a blind solve (a planted control shows it cannot work at this length). See [`r4333/README.md`](r4333/README.md)

Closed (taken out of the open list, 6 Dec 2026): R4334 and R4335, read in full. They are Latin letters from London, 12 March and 20 April 1624, with words in a one-letter shift (each letter stands for the next one). See [`r4334_r4335/README.md`](r4334_r4335/README.md).

## Escalation
- [x] siblings: the 14 records of catalogue 207 opened; 70 Chifferklaver key records R4259-R4329 fetched (not tried on these)
- [x] clear-pages: R4334 carries the chancery's decipherment in its margin and at its foot (used as a witness, not as the source); R4333 has none seen
- [ ] known-keys: partly (PR #1337): R4333 against rusdorff1625, pawel1624 and its family, the Camerarius block key, 758 repository key tables and key records R4324-R4326, R4328: no fit; 17 of the 21 candidate key records are closed without a DECODE login
- [ ] print: partly — Kröger 1876 read (Kassel copybook vol. 3, 1624-1628, unprinted then); Oxenstierna's printed correspondence (series II), Loen 1725 and Cuhn 1789 not searched for the 1628 letters
- [x] key-rebuild: R4334/R4335 one-letter shift recovered and applied; R4333 tried (blind homophonic solver, search of the arithmetic-rows family): no result, planted controls show 171 numbers are too few
- [ ] retry: not done

## Next

Transcribe the three letters; ask UB Kassel about Rusdorf's copybook (vol. 3); check whether the figure runs are glossed; search Oxenstierna's printed correspondence
for Rusdorff's 1628 letters; try the Chifferklaver key records.

## 6 Dec 2026: R4334 and R4335 read (London, 1624, a one-letter shift); R4333 attacked without result

Added by a contributor session (Brandon Murphy - zoomequipd, with an AI agent), PR #1337. Nothing above this heading was rewritten
except the gap list. Details, files and the step-by-step log: [`r4334_r4335/README.md`](r4334_r4335/README.md),
[`r4333/README.md`](r4333/README.md), [`WORKLOG.md`](WORKLOG.md).

**What changes in the account above**

- R4334 and R4335 are not of 1628 and not from The Hague. They are dated *Londini 12 Martii 1624* and *Londini 20°
  Aprilis 1624*. The header, the title in profile.json and the route ("The Hague") are wrong for these two. I have
  not edited profile.json.
- Their cipher is no number cipher. Names and sensitive words are written with each letter replaced by the one
  before it in the 23-letter Latin alphabet (`Qdfhr` = *Regis*). 223 cipher words, about 1,480 letters, all decode;
  12 letters are marked doubtful or supplied.
- **This was already known in the archive.** R4334 carries a decipherment of the time in its margin. Key record
  R4328 holds a later archivist's note that states the shift for Rusdorff's letters to Oxenstierna. Neither had been
  noticed in the project's survey. The new part is the full reading, the dates and the translation.
- Content: the writer and Sir James Spens have thwarted Robert Stewart's levy of 8,000 men for Poland (March); in
  cipher, the rivalry of King James and Prince Charles over war with Spain. In April, war is decreed and Carlisle
  leaves for the French match; a copy of his commission follows (Westminster, 10 April 1624; not the text in Rymer).
- The 12 March letter says the cipher "signs" are explained in Spens's own letter. A letter of Spens to Oxenstierna
  of 10 March 1624 is cited in the literature (not seen).
- R4333 is a different cipher from these two, and its date is not known. Under the one-key rule R4334/R4335
  probably want their own folder. Left to the maintainers.

**How far it is checked.** The cipher words were read on the images by me after a first reading by subagents; a
second reading by other subagents failed (they could not tell g from q), so there is no independent second reading,
and mine had the Latin in view. The margin list of R4334 is an independent witness of the time for that letter. The
clear Latin was not collated word for word. No Latinist has reviewed the translation.

**Escalation list, as it now stands** (the checklist above is left as it was; these are my additions)

- clear-pages: R4334's margin and foot are the decipherment of that letter. R4333 image 1 has clear German round one
  run of figures; no decipherment of the slip seen.
- known-keys: partly. Tried on R4333: rusdorff1625, pawel1624 and its family, the Camerarius block key, every key
  table in the repository, and key records R4324, R4325 (one alphabet), R4326, R4328. Not tried: the other key-box
  records, which need a DECODE login (17 candidates listed in `r4333/README.md`).
- print: four web searches and the OCR text of Rymer vol. 17. Cuhn 1789, Loen 1725 and the printed Oxenstierna
  correspondence still not opened.
- key-rebuild: tried for R4333 (blind solver; search of the arithmetic-rows family named in R4328). No result; the
  planted controls show both are too weak at this length.

## Transcription doubts

- R4334, R4335: 12 cipher letters, listed in `r4334_r4335/README.md`. Clear Latin words with `[?]`: *cruditati*
  (R4334 l. 6), *reuocatis* (l. 17), *nempe* (l. 34, above the line), *Rege* (R4335 1.13), *quem* (2.02), *latifundiæ* (2.23-24),
  *fide in* (2.38).
- R4333: single reading. Doubtful: line 3 `49` or 47; line 4 first number 83 or 82; `98` (lines 5, 14); `69` (lines
  5, 9, 13); line 10 `571` or "57. 1"; line 13 `703` or 103.


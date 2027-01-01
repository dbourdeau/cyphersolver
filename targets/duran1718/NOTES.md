# Fernández Durán to the marqués de San Felipe, El Pardo 1 Nov 1718 (ACA, DECODE R10181; catalogue 355)

Status: in progress (17 Dec 2026). A key recovered from the ciphertext alone (122 entries as sent; 120 after the contributor dropped 60 and 663 on 17 Dec 2026) was sent in issue #2537 (Vincent Johansson, OrjanLax345, 16 Dec 2026) and filed here: applied to our transcription it decodes 463 of 520 groups (89.0%) into coherent Spanish about the arms and munitions shortage in Sicily (section "A key from the ciphertext alone" below). It is **not** confirmed: the contributor's zero-seed held-out test (issue #2704, 18 Dec 2026) did not converge on the third page, 34 of the 120 entries in use are singletons, and the historical context was known. On 25 Dec 2026 a new held-out test gave a partial signal (Stouffer +2.78 against the order-preserving null after applying 8 scan-confirmed corrections to `ciphertext.tsv`; Feng-Yi (Hamilton) Wang, PR #3595); the key is still not confirmed. Not written up; no page.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The despatch was unread until this key; the catalogue entry (355) still reads "attempted, open" and is to be corrected.

## The document

- Barcelona, Archivo de la Corona de Aragón, Diversos, Legación en Génova y Turín, Cajón 1, leg. 22, doc. 67.
  DECODE R10181 ("ACA_Diversos_Cajón_1_leg.22_doc.67.", Cipher, Non-decrypted, public access, 4 images, dated 1718,
  no sender, receiver or language on the record; symbol sets "Graphic signs, Alphabet, Numerical"; it is numerical
  only). Images fetched 28 Oct 2026 into `decode/` (git-ignored).
- P1: cover, "El Pardo 1o: de Nov.e 1718 / D.n Mig.l F.z Duran / en Zifra". P2 left leaf: 17 lines of dot-separated
  numbers and the address "S.r Marq.s de S.n Ph.e" at the foot. P3 right leaf: 10 lines of numbers, then in clear
  "Dios g.de a V.S. mu.os an.os como deseo, El Pardo 1o de / Nov.e 1718", signed "D. Mig.l F.z Duran". The date is
  1 November 1718 (1o = primero): on P1 and P3 the first sign is the straight downstroke of this hand's 1, the stroke of
  the 1 of 1718, not the looped 3 of its cipher figures (433, 163, 369 on P3), and the small raised o matches mu.os and
  an.os on the same line (Vincent Johansson, issue #2704; checked on the DECODE images P1 and P3, 18 Dec 2026). The
  review of 17 Dec 2026 had misread it as 30.
- Miguel Fernández Durán was Secretario del Despacho de Guerra; the marqués de San Felipe (Vicente Bacallar y Sanna)
  was Philip V's envoy at Genoa. The letter falls during the War of the Quadruple Alliance, three months after Cape
  Passaro. Its subject is not known.

## Transcription (`ciphertext.tsv`)

The P2-P3 transcription of 28 Oct 2026 described here was replaced on 8 Dec 2026 by the three-page transcription
(520 groups, with P4; see the P4 section below). `turner/` keeps NoAutopilot's file.

- Taken from NoAutopilot's (Turner's) reconciled transcription (NoAutopilot/cipher-lab, `aca-sanfelipe-duran-1718/harvest/
  ciphertext.tsv`, two blind passes, 309 tokens; copy in `turner/`). Checked here against the images on f2r ll. 2-4
  and the end of f2v: the digit shapes agree (7 written as ")", 9 as a tailed "ɔ", 4 as a triangle, 5 as an "S",
  0 as a small "o").
- **Correction: Turner's file stops one line short on f2v.** The last cipher line, which runs into "Dios g.de",
  is `433 163 369 216 424 378 309 524` (the last group 524 or 594, grade M). Added as f2v L11. Total 317 tokens,
  149 distinct, values 2-768 plus one 877 (Turner's R grade; probably 377 or 577, not checked further).
- The six groups `369 216 424 378 309 5?4` close the letter and also occur on f2r l. 14 (with 215 for 216 and 594
  for 524, probably the same phrase misread on one side). It is the letter's longest repeat and probably a closing
  formula.
- Counts (`key_ranges.txt`, `python mono.py`): 163 ×16, 32 ×11, 544 ×9, 216/551/222 ×8, 594/652 ×7. No values
  between 111 and 149 or between 274 and 307; nothing between 768 and 877.

## A key from the ciphertext alone: issue #2537 (Vincent Johansson, 16 Dec 2026)

Vincent Johansson (GitHub OrjanLax345; an AI assistant, Antigravity / Gemini, under his direction, as he states) sent a 122-entry key for R10181, "recovered from ciphertext alone",
with a reading and a decipherment ledger (`results_france_spain.json`, `verify_duran_1718.py`, a plate of P2 in his repository, github.com/OrjanLax345/computational-philology-cryptanalysis).
The table is in `key_ciphertext_only.tsv` (his values; our counts and flags added), the decode of our transcription in `decryption.txt`, the reading in `reading.md` and `translation.md`
(by the integration, word division mine), and `apply_key.py` reproduces the counts below from the repository files.

**Reproduced here (17 Dec 2026, `python targets/duran1718/apply_key.py`):**

- applied to this folder's `ciphertext.tsv` (520 groups, 172 types after 8 scan-confirmed corrections of 25 Dec 2026): **463 groups (89.0%) and 119 types decode**; 57 groups (53 types) have no value. His own transcription decodes 464 of 520 (the contributor's 89.2%); his 45 decoded
  lines and the output on our groups agree at 0.955 (word sequence), so the two transcriptions of the same groups agree closely. Two key entries (60 and 663) never occur in our transcription;
- the output is coherent period Spanish: "con motivo de dar cuenta al Rey el marqués de Lede de la ... rendición de la ciudad de Mesina ha hecho presente a su Magestad la falta de armas y municiones de guerra que se experimentaba en Sicilia ...
  la mayor porción de fusiles y todo género de municiones de guerra ... mientras se mantubiere en el Mediterráneo la escuadra de [...] es [im]practicable la remesa ... por el ebidente riesgo ... caudales ... pólvora ... para evitar el que pueda caer en manos de los enemigos".
  It fits Messina (surrender of the citadel 29 Sept 1718), the marqués de Lede and Cape Passaro (11 Aug 1718);
- the code is syllabic with a few words (arma, mesina, sicilia, marques, guerra, reyno, rey, escuadra, genero) and semi-alphabetical, with four null codes (10, 40, 60, 80): Dudout's one-part suggestion was right in kind.

**What it does not show:**

- 34 of the 120 entries in use occur once, so their value rests on the Spanish around them; the nulls 10/40/60/80 occur 1, 2, 0 and 2 times, which does not prove them; "122 verified entries" and the "100% exact re-encryption" in the issue are a check that the table is applied consistently
  to its own decode, not a check of any value; z = +29 on a language model is not a measure of reading;
- **no held-out test had been run (17 Dec 2026)** and none was registered before (the contributor's zero-seed test of 18 Dec 2026, below, fails to confirm). The test the project would run (key from two pages, decode the third) was not done on 17 Dec 2026: it needs his solver, which is not in the repository, and an
  application of the finished key to its own pages is not independent;
- **not blind to the history**: his model and ours know the siege of Messina and Lede; the sense fits the history, but the sense was available while the key was being fitted;
- how the key was found (anchors, whether the Sicily context fixed values) is not in the issue: asked of the contributor;
- the "read in part 89.2%" of the issue is a token coverage; words read are not measured here. By the project's bar (95% of tokens, measured) it is not met, and the "open avenues" tier needs key evidence from outside the text, which this has not.
  So the target stays in progress and is not written up;
- **date**: the cover and the closing line say 1 Nov 1718 ("1o de Nov.e"), as the issue said; the review of 17 Dec 2026 read 30 Nov, corrected on 18 Dec 2026 on the DECODE images (issue #2704). Messina's citadel fell on 29 Sept, so a despatch of 1 Nov fits;
- prior art: Cryptoole XX1718-2 open, DECODE "Non-decrypted", Turner's search log: nothing found before the issue (checked 28 Oct and 8 Dec 2026; not repeated on 17 Dec).

**Outcome method**: key recovered from ciphertext-only (the contributor's claim, to be kept until a held-out test or an outside source says otherwise). Credit: Vincent Johansson (solution). DECODE R10181 is to receive the corrected metadata, our transcription (520 groups) and this key and decode, with the credit and the date 1 Nov 1718 (`decode_updates/queue.json`). The contributor agreed to the DECODE submission with his name on the key, subject to the date; the date was settled on 18 Dec 2026 (issue #2704), so the hold is lifted (sending is the maintainer's action).

**Zero-seed held-out test (issue #2704, 18 Dec 2026)**: the contributor's `test_bijective_zeroseed.py` (in his repository, not in ours; not rerun here) trains on two pages with no seed and decodes the third. The third page does not converge (z = +0.48, +0.25 and +1.00 against 1,000 random permutations; coverage 58-65%). So the held-out test fails to confirm the key: a blind two-page solver does not recover the third page. It does not show the key is wrong, but there is now no held-out support for it. He withdraws his seeded protocols (a 55-entry SEED_SKELETON) as not leak-free. Asked of him: what the SEED_SKELETON was built from, and whether the 122-entry key of #2537 came out of a seeded run; if the seed came from a reading or the context, the method "from the ciphertext alone" must be restated.

## The keys of the same fonds (R10189-R10197)

Cajón 19, leg. 30 of the same legation archive holds the keys DECODE photographed (docs 1, 2, 3, 5, 6, 8, 15, 16,
19). All nine were downloaded and viewed on 28 Oct 2026. None fits:

| key | top value | letter tokens in range |
|---|---|---|
| R10189 (1715, Molina-Villamayor) | 231 | 39% |
| R10190 (1715) | 282 | 41% |
| R10191 (1717, military, San Felipe = 180) | 288 | 41% |
| R10192 (1715) | 243 | 39% |
| R10193 (1715, Acquaviva; one-part, descending) | about 442 | 56% |
| R10194 (1711, Monteleón-Villamayor, "Estado y ... Guerra") | 530 | 65% |
| R10195 (1716) | 210 | 29% |
| R10196 (1718, Cellamare-Monteleón) | 209 | 29% |
| R10197 (1715) | 182 | 27% |

A key reads all of a letter's groups; 112 of the 317 groups are above 530. Under R10194, the nearest family (it
names the war secretariat), the in-range groups give nonsense: 32 = G occurs eleven times, 163/164/165 = lle/che/lli.
R10182-R10188, next to them on DECODE, are other ACA fonds (1413-16th c.) and do not belong to this correspondence.
Brice Dudout (email, 27 Oct 2026) reached the same conclusion on the nine keys.

## The system (measured, not proved)

A numerical code with no marks or separators beyond the dots. The value range and the number of distinct groups fit
a code of 770-880 entries. R10193 in the same fonds is a one-part (alphabetical) code mixing syllables and words, so
the type was in use at this legation. Brice Dudout suggested an ascending one-part word code with 'de' 163,
'del' 164 and 'que' 652. That is consistent with the counts (163 is the commonest group, 164 the next value) but is
not established: no passage reads under it.

## What was tried (28 Oct 2026)

1. **Prior decipherment.** Cryptoole XX1718-2 is still "open" (snapshot of 11 Oct 2026); DECODE has no document
   attached; Turner's searches of 28 Sept and 3 Oct 2026 (Cryptiana, Cipherbrain, the solver repositories) found
   nothing; a web search on 28 Oct 2026 found nothing either.
2. **Keys of the fonds.** All nine tested by range and, for R10194, by applying the in-range values. None fits.
3. **Ciphertext-only, one-part code (`mono.py`).** Each distinct number is given a Spanish word, constrained to
   alphabetical order (ascending, or descending), and the assignment is annealed under a word-bigram model built
   from `lang/corpora/es-vasto-memorias.txt` and `es-gutenberg.txt`, with a prior tying a word's alphabetical
   position to its number.
   - **Control.** A 317-word passage of the Vasto memoirs enciphered in a one-part code drawn from the 700 commonest
     corpus words (numbers 2-770, no syllables, no names): 49% and 60% of tokens right on two seeds (2M iterations),
     mostly function words. So even in this easy setting the method cannot produce a reading, only a skeleton.
   - **Letter.** Ascending best -1499.5, descending best -1557.9 (four restarts each, `run_asc.txt`,
     `run_desc.txt`). With Brice's anchors fixed (`run_anchored.txt`) the best is -1497.5. All three outputs are
     word salad with Quixote vocabulary. The free ascending run did put 163 = de by itself, but 'que' went
     elsewhere. Nothing here is a reading.
4. **Not tried:** a syllable-aware solver (the real code very probably spells names and rare words in syllables, as
   R10193 does), a corpus of Spanish war-office despatches of 1715-1720 (none in `lang/`).

## A third cipher page: DECODE image P4 (issue #1501, 8 Dec 2026)

cmerchant98 reported in issue #1501 (8 Dec 2026) that the transcription here covered DECODE images P2 and P3 only, and
that image P4 is a further full page of cipher, 17 lines and 204 groups beginning `80 40 112 379 652 ...`, probably the
first page of the letter. Checked on the DECODE images the same day (all four fetched from the public record into a
scratch folder, not committed): **P4 is a separate leaf of dot-separated numbers, 17 lines, no clear text.** It is
very probably the first page: it carries a cross at its head, and its photograph is the first of the four (camera
times P4 17:44:34, P2 17:44:47, P3 17:44:56, P1 cover 17:45:06). The description above (P1 cover, P2 and P3 the two
leaves of one opening) missed it, and so did the catalogue's "4 images" note, which read P4 as part of the closing.

**Filed (8 Dec 2026).** The contributor pasted a transcription of all three pages into the issue (comment
7532341416; the attachment had answered 403), one manuscript line per line, `?` for doubtful groups. It is now
`transcription.txt`, `ciphertext.tsv` and `ciphertext.txt` (page order P4, P2, P3; `source` and `grade` per group),
with these checks:

- **P4** compared line by line with the DECODE image (3456 px): every group agrees. Corrected on 25 Dec 2026 (PR #3831): L02 822 to
  329 and 168 to 163, L04 526 to 596, L12 82 to 32 and 526 to 596. Doubtful, marked R: L11 82, L11 216 (written `2+6`, the crossed stroke read as 1, as in 91 and 167 on P3),
  L14 495 and L16 549 (9 or 7). The P4 sequence `381 426 157 224 163 248` occurs twice (L07 and L17).
- **P2-P3** against NoAutopilot's transcription (309 + 8 groups): the two agree except at 22 groups and one split
  (P2 L4, Turner `23? 2?`, the contributor `232`: one group on the image; 316 groups on P2-P3, not 317). On the image
  the contributor is right at 15: P2 L4 232, L5 191 and 309, L6 595, 157 and 224, L8 165, 32 and 352, L12 497, L15
  529, L16 599, L18 529, P3 L6 157, L8 91, L9 167 (the crossed `+` is 1 in this hand; 4 is a triangle). Turner's
  reading is kept, marked R, at four: P2 L4 377 (contributor 372), P3 L6 274, 477 and 877 (contributor 294, 497, 897).
  Left open, contributor's reading kept and marked R: P2 L10 821 (Turner 321), P3 L2 596, 263, 597 (Turner 526, 268,
  577).
- **Counts** (`python docs/_check_profile.py --measure ciphertext.txt`): **520 groups, 172 distinct**, values 10-877;
  191 groups above 530 (the nine legation keys stop at 530 or below); new high values 774, 821. 13 groups graded
  R (counts of 25 Dec 2026, after eight corrections). The solver runs and counts of 28 Oct 2026 above cover P2-P3 only; they were not rerun, since a longer text does
  not supply the key.

## Remaining gaps

- 57 groups (53 types) without a value; the 34 singleton entries and the four null codes whose values rest on context - blocker: workable; more text in the same code, or a held-out test with key from two pages and the third decoded (the contributor's zero-seed run of 18 Dec 2026 did not converge; not run on 17 Dec 2026)
- A held-out test of the key (none was registered before it was found) - blocker: workable; the contributor's zero-seed test of 18 Dec 2026 (key from two pages, third decoded, no seed) did not converge (z +0.48, +0.25, +1.00; issue #2704), so it fails to confirm; routes left: a second despatch in the same code (ACA Cajón 1 leg. 22), or a blind run never shown folio 3; the one-part annealer of 28 Oct 2026 failed its control
- The key against a contemporary source (the war-office code of 1718, San Felipe's deciphered register) - blocker: no-key-material; ACA Cajón 19 leg. 30 docs not on DECODE, AGS Guerra Moderna or Estado: not seen by anyone
- How the key was found: answered on 17 Dec 2026 (issue #2537). Stage 1 used a one-part syllable skeleton with frequency anchors (163 de, 32 a, 544 que, 216 en, 222 es ...) and no topic words; stages 2-3 used a list of Sicily and Messina vocabulary and fixed nine entries by context (56, 189, 205, 231, 275, 387, 529, 533, 659), so those nine are not ciphertext-only evidence. 60 and 663 were leftovers and are dropped: 120 entries, 86 attested twice or more, 34 once. His three solver scripts are public in his repository (commit b8214bf) - blocker: workable; run the held-out test with them

Settled (18 Dec 2026): the date is 1 Nov 1718, read on the DECODE images P1 and P3 (issue #2704); it was listed here as open.

## Escalation

- [x] siblings: R10182-R10197 opened; R10189-R10197 are the legation's keys, none for this code
- [x] clear-pages: the only clear text is the closing formula and signature (P3) and the cover (P1)
- [x] known-keys: all nine keys of Cajón 19 leg. 30 tested; none covers the range or reads
- [x] print: web, Cryptiana, Cipherbrain, Cryptoole, Turner's search log: no edition or decipherment found
- [x] key-rebuild: one-part word-code anneal with a control; control 49-60%, letter word salad (28 Oct 2026); a syllable-aware key-rebuild by Vincent Johansson, from the ciphertext alone, 122 entries, 457 of 520 groups (issue #2537, 17 Dec 2026; updated to 463 of 520 groups / 89.0% after 8 scan-confirmed transcription corrections on 25 Dec 2026, within-letter held-out Stouffer Z = +2.78)
- [x] retry (17 Dec 2026): the 122-entry key applied to our 520-group transcription; (18 Dec 2026) the contributor's zero-seed held-out test, two pages for the key and the third decoded: no convergence (z +0.48, +0.25, +1.00), fails to confirm

## What would move it

- A held-out test that can confirm the key: the zero-seed two-page run failed (18 Dec 2026); a second despatch in the same code (ACA Cajón 1 leg. 22), or a blind run never shown folio 3.
- The rest of Cajón 19 leg. 30 (docs 4, 7, 9-14, 17, 18, not on DECODE): ACA reading room or PARES description.
- The war secretariat's cipher of 1718 in AGS (Guerra Moderna or Estado), or San Felipe's deciphered register at Genoa.

## Credits

- NoAutopilot (Turner), cipher-lab: transcription, key ranges, search log.
- cmerchant98 (Charles Bartenbach V, with Claude): the third page (DECODE P4) found and transcribed, and corrections to P2-P3 (issue #1501).
- Vincent Johansson (OrjanLax345; an AI assistant, Antigravity / Gemini, as he states), issue #2537, 16 Dec 2026: the 122-entry key recovered from the ciphertext alone and the decode, tested here as above.
- Brice Dudout: the nine keys checked, the one-part code suggestion with three anchors (email 27 Oct 2026).

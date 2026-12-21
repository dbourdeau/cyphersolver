# pandolfini1514: Francesco Pandolfini's letters from the French court, Dec 1514 - Mar 1515, in cipher (ASF Mediceo avanti il Principato LXXII 307, 309, 310, 311, 322, 333)

Status: **all six letters read** (21 Dec 2026, integration of PR #2947: Attila Kormos's new transcriptions, values and reading of 307, 309, 310, 311 and 322, see "Fuller reading by Attila Kormos" below; 333 as read by Brice Dudout). Sure words alone, probable words and open codes counted as holes (rule of 19 Nov 2026): 307 294/294 (100%); 309 86/89 (96.6%; code .48. open, counted as 3 words); 310 915/930 (98.4%); 311 543/549 (98.9%; code .17. open); 322 159/163 (97.5%); 333 28/29 (96.6%, short-text floor); all six 2,025/2,054 (98.6%). Key: v7 (key v6 of Brice Dudout plus Kormos's value table) declared, **not measured**; the only measured key is v3 (partial, P03bis N 0.613 under a lenient threshold). No palaeographer has checked the readings; the transcription of 310 c. 380r has no blind reading, and on 307, 309 and 310 cc. 380v-381r the blind transcriptions were the basis, so they are not an independent check. Status before 21 Dec 2026: one passage read, five letters read in part (Brice Dudout, 9 Nov 2026; 1,503/2,308 = 65.1%, see "Recount of 19 Nov 2026"). New texts (except 333): no decipherment of the time, no edition of these letters.

Contributed by Brice Dudout (L'Europe chiffrée), with Claude Opus 5.5 agents; new transcriptions, values and the fuller reading of 307, 309, 310, 311 and 322 by Attila Kormos (aiasz, HDecode, with AI models; PR #2947, 20-21 Dec 2026, folder `kormos_2026-12-20/`). Lead: catalogue **2389**, found by **Daniel
Bourdeau** (Francesco Pandolfini, Florentine orator in France, six bare cipher letters beside about fifteen cipher/decipherment
pairs of the same system in MAP LXXII). Archive: **Archivio di Stato di Firenze**, Mediceo avanti il Principato, filza LXXII.
No image or derivative is included.

## Document

MAP LXXII **322**, c. 401r (pos. 801): headed in clear "Copia di ij cap.li scripti ad Roma sotto di 20 d'octobre". Three cipher
blocks (6, 2 and 6 lines) between clear passages: the recall of Soliers; "the coming of Rocciafort is awaited by this Majesty";
Alfonso Ariosti's visit for the Duke of Ferrara "per la pace et parentado fatto" (the Anglo-French peace and Louis XII's marriage to
Mary Tudor, 9 Oct 1514), which dates the letter to 1514. Transcription: `transcription_322.txt` (hashed before decoding).

## Documents added on 9 Nov 2026 (second batch)

The counts in this table and the reservations below are those of 9-19 Nov 2026 (Brice Dudout's readings). The current counts, from Attila Kormos's reading, are in "Fuller reading by Attila Kormos" below.

| Doc | Folio | Date, addressee | Words | Sure alone (#728; with probable words) | Files |
|---|---|---|---|---|---|
| 307 | c. 369r | copy to the Otto di Pratica, 16 Feb 1515 | 291 (205 certain, 57 probable, 29 unresolved) | 70.4% (90%) | `transcription_307.txt`, `reading_307.md`, `translation_307.md` |
| 309 | c. 378r | to Lorenzo de' Medici, 26 Feb 1515 | 83 (59, 16, 8) | 71.1% (90%) | `*_309.*` |
| 310 | cc. 380r-381v | copy to the Otto, 26 Feb - 2 Mar 1515 | 895 units (703, 109, 83 unresolved groups; recounted 19 Nov 2026) | 66.3% (76.5%; 3 words per group) | `*_310.*` |
| 311 | cc. 382r-v | continuation of 310, "Tenuta adi iiij" [4 Mar 1515] | 534 units (424, 44, 1 restored, 65 groups); 664 words at 3 a group | 63.9% (70.5%) | `*_311.*` |
| 333 | c. 417r | to Lorenzo de' Medici, 27 Dec 1514 | 29 (28, 1, 0) | 96.6% (100%): read by the short-text floor | `*_333.*` |

Declared for each piece (and in `reading_<n>.md`):
- **311**: the transcription is NOT blind (doubtful shapes were settled while reading); lines B15-B16 of 382v are nearly illegible.
- **310**: three reservations: pos. 759 was transcribed by the agent that knew the key (NOT blind; pos. 760-762 by three agents that saw neither key nor reading); codes .22. (probably *lanzichenech*, from the clear 316), 20./23. and .uij. not resolved (21 Dec 2026: ".uij." is a misreading; the number in 310 D17 is `.iij^m.` = 3000, three minims between points with a raised m, checked on the ASF image of c. 381r; .22. = lanzichenech and .23. probably duca di Milano, see below); blocks C-E need re-reading on HD images. "Ghiscia" = Pierre de La Guiche, confirmed by *Letters and Papers, Henry VIII*, vol. 2 (Francis I to Henry VIII, 21 Feb [1515]) and The National Archives E 30/754 and E 30/927. 316 (c. 388r, clear) was re-read: it is the clear of 315 (14 Mar), with shared themes only, not the clear of 310.
- **333**: every word read, but the content is NOT new: 332 (c. 416), the clear copy of the letter to the Otto of the same day, gives the same news with shared words ("dalle bande di qua", "grandissima suspitione"). A new reading of the cipher, not new history.
- **309**: Louise of Savoy's offer of a marriage of Louise Borgia (daughter of the Duke of Valentinois) for Lorenzo: a Borgia match for Lorenzo is mentioned in the literature, but this offer of Feb 1515 is still to be checked in the printed sources; nothing is claimed beyond the text.

The original transcriptions (French notes, hashed before decoding) and the full French working notes are in `frozen/` (N307..N333 with their .sha256, LECTURE_307..333.md).

## The system and the key

Consonant signs carry the vowel as a superscript figure (1-5 = u, o, i, e, a); bare vowel signs, homophones, word signs (F = et,
M = non, T = senza) and a nomenclator between points (.2. papa, .4. Cristianissimo, .5. Cattolico, .6. Inghilterra, .20. Svizzeri,
.24. Milano, .26. Arciduca). `key_v3.json` was learnt from the pairs of the time 345/346 and 340/341 and frozen. `key_v4.json` adds
values derived after the last measurement (2^4 = ce, bare 2 = o, .3. = imperadore, .64. = Santità [wrong: San Severino, see the correction below]; alternatives bare 5 = h,
2^5 = ca), each with its attestations: declared, **not measured**.

### Key v6 (`key_v6.json`): declared merge, not measured

Two agents reading 307/309 and 311/333 derived two keys from v4 (`frozen/CLE_v5a.json` 16a6d2de..., `frozen/CLE_v5b.json` 9d5cf3d5...). They disagreed on two signs. `key_v6.json` (SHA256 a2f1c942..., `frozen/CLE_v6.sha256`, built by `frozen/build_cle_v6.py`, which checks the hashes of v4, v5a and v5b and admits only the two conflicts) is their union with a declared arbitration (`frozen/ARBITRAGE-v6.md`, in French):
- **α = per** (not *et*): α is the sign written "P" in the earlier transcriptions; 13 clears of the time (345/346, 340/341, 342/343) read *per*; of its 25 occurrences in the bare letters, 19 allow only *per* (three inside words: per-sonaggio twice, sa-per-e), 2 are neutral, 2 unread, and one (307 L16) would read better as *et* without requiring it, left unresolved. No homophony: *et* has its own sign (F).
- **4# = ll** (333 against the clear 332, "dalle bande di qua"; 21 occurrences, *gg* gives no word) and **G# = gg** (309 "veggia", one occurrence: probable): two distinct signs, of different shapes.
- Sign 2 = c by default, b by sense in the reading only; 0 = c (spelling "ct": tucto, mactina); the v5b rule "0 before 8 = t" was not kept (it changes spellings, not words).
v6 was frozen at 03:42 CET, before the final readings of 307/309/311/333 and before the transcription of 310. No value outside the arbitration. Declared, **not measured**: the key status stays partial.

**Correction of 21 Dec 2026: `.64.` is San Severino, not Santità.** Keys v4 and v6 (and their `_attestations` note ".64. = Santità", probable by context only) give .64. = *santita*. Gabbrielli's key no. 120 for Roberto Acciaioli's cipher of 1512-14 (`targets/acciaiuoli1513`, Andrew Aymeloglu) has 64 = S. Severino, Acciaiuoli's doc. 190 r.11 has "amico di [64]" for the clear "amico di S. Severino" (doc. 191), and the Medici's letter from Rome of 31 Oct 1514 answers 322 in clear: "come Robertet di già vi prediceva che gli interverrebbe il medesimo con San Severino che è avvenuto a Marsilia" (Desjardins-Canestrini II, pp. 667-668, read here on 21 Dec 2026 in the archive.org text of the volume, `gri_33125010469852`). 322 L4 and L6 read with San Severino (Cardinal Federico Sanseverino). `key_v6.json` and `frozen/CLE_v6.json` are left byte for byte as frozen (SHA-256 a2f1c942...); the corrected value is in `key_v7.json`. The same value is noted in `targets/pandolfini1515` (key.tsv, imported from v6; doc. 666 has no .64.) and in `targets/acciaiuoli1513` (the comparison with v6).

## Validation (`validation.txt`)

Three held-out measurements, protocols hashed first: P01 346/345 0.788 (control 0.338) and P02 340/341 0.691 (control 0.341),
both under 0.85: not validated; P03bis on 342 c. 433r (Italian n-gram criterion calibrated in advance): N = 0.613 between the
partial (0.004) and validated (0.765) thresholds: **partial**. The partial threshold is lenient and the criterion is more lenient
than character agreement (declared). The ceiling is the resolution of the images.

## Reading (`reading_322.md`, `translation_322.md`)

Block 1 about 74 words (41 certain, 27 probable, 6 unresolved, about 92%); block 2 about 24 (9, 4, 11, about 54%); block 3 about
70 (30, 18, 22, about 69%). Overall about 77% with probable words, 0 restored: read in part. Recounted 19 Nov 2026 from the marks of `reading_322.md` (the block counts above are the first, approximate count): 146 units, 84 certain, 45 probable, 17 unresolved groups; at 3 words a group 180 words, 46.7% sure alone (#728). By block: 1 = 46, 22, 5 groups (55.4%); 2 = 7, 4, 3 groups (35.0%); 3 = 31, 19, 9 groups (40.3%), as in the status line of `reading_322.md`. Content: once Rocciafort arrives the King will send an
ambassador to Rome, believed to be the bishop of "Lancres" (see not identified), empowered to negotiate everything with the Pope;
the informant (code .51.) expects the same quarrel as the Pope's with the bishop of Marseille; after Ariosti's visit the King asked
that the Venetian ambassador be approached so that Venice give back Monselice, Este and Montagnana to the Este.

## Prior work (re-checked 9 Nov 2026)

Second batch: the clear copies 284, 306, 313, 315-317, 332, 337, 344, 347, 350, 365-366, 368 and 419 were checked by date and content; none is the clear of 307, 309, 310 or 311 (365, an extract of 20 Mar "tratto di cifra", corroborates the Suffolk - Mary Tudor rumour of 311); 332 parallels 333.


No decipherment of the time (Daniel's vetting of 6 Nov 2026 of the untitled clear copies; neighbours pos. 797-804 checked: 319
cipher, 320 blank, 321 and 403 clear on other matters). Desjardins and Canestrini, *Négociations diplomatiques de la France avec
la Toscane*, vol. II (1861): gap from 16 Aug 1514 to 25 May 1515. Catalogue 2389 open; no target, PR or issue on it here.

Correction of 21 Dec 2026 (read in the archive.org text of vol. II, `gri_33125010469852`): the volume prints none of these letters, but it does print, pp. 666 ff., extracts of the letters of Cardinal Giulio and Giuliano de' Medici from Rome to the bishop of Tricarico and Pandolfini (Arch. Med., Strozziana, appendice, filza 1), 28 Oct 1514 to 3 Mar 1515. The letter of 31 Oct 1514 (pp. 667-668) answers Pandolfini's "de' xvi" and repeats 322 L1-L6 in clear: the bishop of Langres to come to Rome as orator, Robertet's forecast of the same trouble with San Severino as at Marseille, and M. de Soliers. 322 is headed "sotto di 20 d'octobre"; whether Rome answers this copy or an earlier letter of the 16th is not settled. The letter of 1-4 Jan 1515 asks the King for the archbishopric of Narbonne for Cardinal Giulio (cf. the probable {Nerbona} of 310 C7). The "gap" above holds for Pandolfini's own dispatches only.

## Fuller reading by Attila Kormos (PR #2947, integrated 21 Dec 2026)

Attila Kormos (GitHub aiasz, working as HDecode; https://aiasz.hu/history/) sent new transcriptions, a value table and a
reading of 307, 309, 310, 311 and 322 in issue #2902 (16-20 Dec 2026) and as files in PR #2947 (21 Dec 2026), folder
`kormos_2026-12-20/` (README, `transcription_<doc>.txt`, `reading_<doc>.md`, `translation_<doc>.md`, `values.tsv`,
`spell.py`, and the files `spell.py` writes: `decryption_<doc>.txt`, the unedited output of the values, and
`spelled_<doc>.txt`, each sign with the letters it gives in the reading). 333 is unchanged. The texts are CC BY 4.0,
`spell.py` MIT. Brice Dudout's key v6, transcriptions and readings are the base; the PR was integrated without waiting for
his review (Daniel Bourdeau's decision, 21 Dec 2026), and he is asked to review the integration.

Who did what (from the contributor's README): Attila Kormos directed the work and redrew disputed signs by hand (310 C6-C9
on 17 Dec, 40 places on 20 Dec 2026). OpenAI GPT-6.3 Astra made two blind transcriptions of eight pages (no key, no earlier
transcription, no reading). Claude Opus 5.5 (Claude Code) made the other transcriptions, the letter pairs, the decoding, the
image checks, the readings, the translations and `spell.py`. OpenAI Codex checked the description against the write-up and
wrote the source note on the peace of 1515; an assistant in GitHub Copilot (DeepSeek V4.1, GLM 5.3) made the first
Sanuto checks and identifications of 16-17 Dec 2026.

**Key v7** (`key_v7.json`): key v6 with `values.tsv` laid over it, 94 values, each with grade, first publisher and evidence;
declared, **not measured** (no held-out test on v7; the key state stays partial). Changed from v6: `.64.` San Severino (see
the correction under Key v6), `A` = ben (the triangle Δ = m), `P` = ogni (per is α), `Q^0` = però, bare `r` = d with `Γ` = h,
bare `t` before 7 = f, `2` = c or b, `9` = v or z, bare `T` = sempre (only in the pairs). The first source of each value
is in `values.tsv`; in short: Gabbrielli's key no. 120 (Andrew Aymeloglu's transcription, `targets/acciaiuoli1513`,
21 Nov 2026), alone or with George Lasry's key of doc. 666 (`targets/pandolfini1515`, 25 Nov 2026), for D^~ come, v tanto,
v^0 tempo, R^0 quanto, A ben, A^~ benché, M^n nondimeno, Ē fare, N maxime, F^0 effecto, dq b, 6# bb, Γ h, P ogni and Q^0
però; Lasry alone for bare T sempre and ff; WAINUT's key.tsv of 666 for Φ = x; Aymeloglu's 190/191 calibration for .51.
Rubertet, F^~ essere and T^t Sua Santità (one place each there; T^t then shown from the pairs 320/321 and 330/331 by
HDecode); Dudout's guess .22. lanzichenech, found in G120; Dudout's proposal v6b for J# = ss; new from the letter pairs
315/316, 320/321, 330/331 (HDecode): q^oo poco, B^~ altrimenti, .16. Fiorentini, .42. Trivulzio, .77. Inghilesi; by
context only, graded probable: q^e pure, E forse, T^x Sua Excellentia, T^s Sua Signoria, .23. duca di Milano; B^1 assai,
graded certain by the contributor on five places in context (no clear copy).

**Checks made here.** `spell.py`: 5,281 signs, 5,275 give the reading, 6 do not, 20 letters of the reading have no sign;
`spell.py --check` passes (round-20 review, 21 Dec 2026). The ASF MAP portal answered on 21 Dec 2026 (it refused on 20 Dec):
on c. 381r (image id 79870, 1256 x 1736 px, the server cap) 310 D17 is three minims between points with a raised m,
`.iij^m.` = 3000 (the earlier `.uij.` took two minims for u), and in 310 D9 the T with its raised mark (T^t, Sua Santità)
and D with a tilde (D^~, come) are as transcribed; the next sign (Γ or 5) cannot be told at that resolution. The other new
word signs (F^~, B^1, A, P, M^n) were not checked on the images here. Desjardins-Canestrini II pp. 667-668 read
(see Prior work): the clear answer from Rome confirms .51. = Robertet and .64. = San Severino in 322.

**Transcription independence, by page** (from the transcription headers and the round-18 review): 310 c. 380r (block A)
has no blind transcription (the frozen transcription reread on the image with the key); on 307, 309 and 310 cc. 380v-381r
(blocks B-D) the two blind transcriptions were the basis of the final one, so their agreement is not an independent check;
on 310 c. 381v (E-H), 311 and 322 the transcription was saved before the blind ones were opened, so the agreement
(94.8-98.0%, as reported in issue #2902) is an independent check of those pages.

**Counts** (cipher words only, clear passages left out; probable words `{x}`, open codes and words where the reading departs
from the decryption are holes; an open code counts as 3 words, as in the contributor's table). Word counts from the
reading files; 310 is the contributor's 930 (this session's split of elisions gives 932).

| Doc | Cipher words | Holes | Read | Share | Holes are |
|---|---|---|---|---|---|
| 307 | 294 | 0 | 294 | 100.0% | none |
| 309 | 89 | 3 | 86 | 96.6% | code .48. (A1), 3 words |
| 310 | 930 | 15 | 915 | 98.4% | 10 probable (Monstrasi, pure, forse, .23., Nerbona, Monstrò, qualche, questi, finito, qua) and 5 plain words where a letter has no sign or the sign wants another letter (ambasciadore and insieme A1, Suffort A6 and A10, beneficio C8) |
| 311 | 549 | 6 | 543 | 98.9% | 3 probable (forse, modo, tale) and code .17. (C6), 3 words |
| 322 | 163 | 4 | 159 | 97.5% | 4 probable (Sua Excellentia, Sua Signoria: T^x, T^s) |
| 333 | 29 | 1 | 28 | 96.6% | 1 probable (short-text floor; unchanged) |
| all | 2,054 | 29 | 2,025 | 98.6% | |

Every letter is at 95% or more, so each is read on the bar; the extent is complete. Before: 1,503 of 2,308 (65.1%).
"Certain" in the contributor's files means the signs are clear to him, the values are attested and the sentence is sound;
no palaeographer has checked the readings.

**People named** (the contributor's identifications, with his sources; not checked here beyond Desjardins-Canestrini):
madama di Angulem = Louise of Savoy; the daughter of duca Valentino = Louise Borgia (Sanuto XX, May 1515); the league of
310 C2 and 311 = Pope, Emperor, Spain, Milan and the Swiss (Sanuto XX, Aug 1515); the Anglo-French accord = the peace
renewed with Henry VIII, 5 Apr 1515 (Guicciardini XII.10; *Recueil général des anciennes lois françaises* XII/1, no. 24);
the bishop of Lancres = of Langres, Michel Boudet; .51. Florimond Robertet; .64. Cardinal Federico Sanseverino; Nerbona =
the archbishopric of Narbonne; Suffort = Charles Brandon, Duke of Suffolk, and the regina biancha = Mary Tudor; the Duke of
Ferrara = Alfonso I d'Este; "Mons.re della Ghiscia" not identified further by him (Brice Dudout's notes above give Pierre de
La Guiche, from *Letters and Papers, Henry VIII*, vol. 2).

## Transcription doubts

From the contributor's README (`kormos_2026-12-20/README.md`), each settled or left marked as he says; the image checks of
21 Dec 2026 above added the verdict on 310 D17 and D9.

- `y` (310 A1) - read: m in {a}mbasciadore; checked: image, decode; the sign wants n; 322 L2 also writes "anbasciadore", so it may be the writer's spelling (counted as a hole)
- `S^2` (310 C7) - read: {monstrò}; checked: image, decode, transcription; the reading wants `5^2`; S and 5 are easily confused in this hand
- `5^5` (310 C8, G2) - read: {qualche}, {qua}; checked: image, decode, transcription; the reading wants `S^5`
- `5^4` (310 D5) - read: {questi}; checked: image, decode, transcription; the reading wants `S^4`
- `5^4` (310 D10, first sign) - read: me in "mecteva"; checked: image, decode, transcription, drawing; both blind readers had `3^4`; the flag of a 5 and no upper hook of a 3
- `8^2` (310 D15) - read: {finito}; checked: image, decode; written over another sign, and the syllable ni has no sign
- `.iij^m.` (310 D17) - read: 3000; checked: image (contributor, and here on 21 Dec 2026), decode, transcription, drawing; three minims between the points and a raised m; the earlier transcription had `.uij.`
- `T^t` (310 D9) - read: Sua Santità; checked: image (here, 21 Dec 2026), decode; as transcribed
- `5^4` (311 C13) - read: {modo}; checked: image, decode, drawing; the raised 4 is blotted, modo wants `5^2`
- blot (311 C14, first sign) - read: {tale}; checked: image, decode, transcription, drawing; a clear raised 5 over a blot; one blind reader gives `8^5`
- `A` (310 E4) - read: "benficare", as written; checked: image, decode; a vowel is missing
- "sua" (322 L6) - read: "fra sua Sanseverino"; checked: image, decode; "sua" is clear on the image
- `Γ` / `r` (310 c. 380v) - read: h or d by the sense; checked: image; the two shapes are not kept apart on this page
- spelling (310 A1 insieme, A6 and A10 Suffort, C8 beneficio) - read: the full word; checked: image, decode; one letter has no sign (counted as holes)
- `N`, `q^e`, `q^oo`, `M^n`, `A^~`, `T^x`, `T^s` - read: as values.tsv; checked: decode, pairs where values.tsv cites one; one place each in these letters

## Remaining gaps

- 309: code .48. (A1, "sopra il ragionamento del .48."), counted as 3 words - blocker: open-codes; no decipherment of the time gives it, and the other letters of filza LXXII (281-350) were not searched for it
- 311: code .17. (C6, "dal papa, da .16. et .17."), counted as 3 words - blocker: open-codes; as for .48.
- 310, 311, 322: 8 probable words on word signs or a code valued by context alone, with no clear of the time (q^e pure; E forse in 310 B8 and 311 B11; .23. duca di Milano; T^x Sua Excellentia and T^s Sua Signoria in 322, 4 words) - blocker: no-key-material; no pair of the time shows these signs
- 310, 311: 9 probable words where a sign does not fit or is blotted (Monstrasi, Nerbona, Monstrò, qualche, questi, finito, qua; modo, tale) and 5 plain words where a letter has no sign (ambasciadore, insieme, Suffort twice, beneficio) - blocker: needs-physical-access; the ASF server caps images at about 1256 px, too small for the superscripts and for S against 5; the leaves or the archive's own images would settle them
- 310 c. 380r: no blind transcription - blocker: needs-physical-access; a second reading at better resolution
- The key v7 is not measured: no held-out test was run on it (P03bis on v3 is the only measurement, partial) - blocker: needs-physical-access; a further measurement needs better images (Dudout's ceiling)

## Escalation

- [x] siblings: the pairs of the time 345/346, 340/341 and 342/343 in the same filza gave the key and three held-out tests; Kormos used the pairs 315/316, 320/321, 330/331 and 338/339 for new values (21 Dec 2026)
- [x] clear-pages: neighbours of 322 (pos. 797-804) and the untitled clear copies checked; no decipherment of any of the six letters
- [x] known-keys: Gabbrielli's key no. 120 for Acciaioli (DECODE R5807, `targets/acciaiuoli1513`) and Lasry's and WAINUT's keys of doc. 666 (`targets/pandolfini1515`), the same system, supplied values of key v7 (21 Dec 2026)
- [x] print: Desjardins-Canestrini vol. II read on 21 Dec 2026: none of the six letters, but the clear answer from Rome of 31 Oct 1514 (pp. 667-668) to 322; Sanuto XX and Guicciardini XII.10 for context (the contributor)
- [x] key-rebuild: key v4, v6 (Dudout) and v7 (Kormos's values over v6); none measured
- [x] retry: every unread group of the 9 Nov readings retried with v7 (Kormos, 20 Dec 2026); open: .48., .17. and the probable words above

All six bare letters of 2389 are now read (sure words alone at 95% or more each). No ASF image or derivative is included.

## 19 Nov 2026: sign checks and corrections (sheets W, X2, x3, x4)

Level: AI decipherment, human-checked on a sample of signs. Brice Dudout chose the shape of boxed signs on blind sheets
(reference shapes cut from the same letters, no value shown, two controls per sheet). The sheets were prepared by AI agents.
Sheets, rules and answers are not in the repository, and no image or derivative is included.

- **310, transcription corrected** (sheet W, controls 2/2). The sign transcribed S is a 5 in B1 (domandono), C1 (ultimamente)
  and C3 (mandato, simil): four tokens changed in `transcription_310.txt`, and the original stays in `frozen/`.
  - Checked and kept: the S^2 of monstrono, and the t before 7^5 in "fra" (A9, C1, H1). Those gaps come from the key or the hand.
- **J# = ss, probable.** "di J# e" (310 A8, D8): the J# is a long s crossed by two bars, and # marks doubling in this cipher.
  Both groups now read {disse}. This value is by analogy and is not added to key v6. On sheet W the checker answered
  "none / other shape" for both signs (the options were r, 6 and J) and wrote "an f with two bars": the two tokens are now
  `J#` in `transcription_310.txt` (A8 J? -> J#, D8 J -> J#), recoded from that remark; the original stays in `frozen/`.
- **310 recounted** from the marks of `reading_310.md`: 895 units, 703 certain, 109 probable, 83 unresolved groups (main: 701,
  109, 85; two words became certain, two groups became probable). Counting 3 words per group, 1,061 words: 66.3% sure alone
  (the read share, README rule) and 76.5% with the probable words. Still read in part.
- **Sign 2: proposal v6b** (`KEY_V6B_PROPOSAL.md`, `key_v6b_proposal.json`, `sign2_forms.tsv`): flat 2 = b, looped ʒ = c,
  bare ʒ = o. On the three sheets that count, c-words were seen ʒ 24 times in 25 (exception: ricercare, 311 A7) and b-words flat
  4 times in 4. key_v6.json is unchanged. Neither v6 nor v6b has been measured.

### Sign-check record (held here until #789)

The sheet record was first filed as `outcome.human_check`; it is withdrawn from `profile.json` because the schema defines
`human_check` as a check without AI help, and these sheets were prepared by AI agents. It will go into `outcome.sign_check`
once #789 (which adds that field) is merged. Until then the record is kept here, and `sign_check_pending.json` holds the
entries in the #789 format; no schema field refers to that file yet.

- Checker: Brice Dudout (project). A model wrote the selection rules, cut the thumbnails, built the sheets, scored the answers
  and interpreted the free-text remarks; the choices are his alone. Answers given 18-19 Nov 2026.
- **W** (310; rule written 18 Nov 2026 before the sheet, SHA-256 3a7d52ac...): 10 signs and 2 controls (2/2). As transcribed
  4 (S^2 of monstrono; t of "fra" in A9, C1, H1); corrected 4 (S -> 5 in B1, C1, C3 x2); "none / other shape" 2 (the J of
  "di J e" in A8 and D8, remark "an f with two bars", recoded J#).
- **x3** (311, 322; rule SHA-256 d1261351...): 7 signs of 1514 and 2 signs of pandolfini1515 (9 target signs on the sheet)
  and 2 controls (2/2). All 7 are the looped ʒ expected for c.
- **x4** (307, 310, 311, 322, 333; rule SHA-256 f7888348...): 15 signs of 1514 and 1 sign of pandolfini1515 (16 target
  signs on the sheet) and 2 controls (2/2). c-words: 9 looped ʒ, 1 flat 2 (ricercare, 311 A7), 1 "none / other shape" (costì, 333 L2, remark "Z",
  read as ʒ); b-words: 4 flat 2. No token changed.
- Sheets, rules and answers are not in the repository; no image or derivative included.

## Recount of 19 Nov 2026: one basis for all six letters (#728)

`fraction_read` and its source sentence mixed two bases (310 as sure words alone, the five others with probable words). All six
are now counted on one basis, the rule of #728: sure words alone over cipher words; probable, restored, inferred and unresolved
words (and codes with no value) count as holes; 95% per document. Counts from the marks of each `reading_<n>.md`
(plain = certain, {x} probable, [x] restored, ‹…› unresolved). Where a reading counts unresolved groups (310, 311, 322), a group
counts as 3 words, as for 310.

| Doc | Cipher words | Sure | Holes | Sure alone | Class |
|---|---|---|---|---|---|
| 322 | 180 (84 + 45 probable + 17 groups x 3) | 84 | 96 | 46.7% | read in part |
| 307 | 291 (205 + 57 + 29) | 205 | 86 | 70.4% | read in part |
| 309 | 83 (59 + 16 + 8) | 59 | 24 | 71.1% | read in part |
| 310 | 1,061 (703 + 109 + 83 groups x 3) | 703 | 358 | 66.3% | read in part |
| 311 | 664 (424 + 44 + 1 restored + 65 groups x 3) | 424 | 240 | 63.9% | read in part |
| 333 | 29 (28 + 1) | 28 | 1 | 96.6% | read (short-text floor) |
| all | 2,308 | 1,503 | 805 | 65.1% | |

- **333** has fewer than 40 cipher words and 1 hole (the probable word), so it is "read" by the short-text floor (under 40 cipher
  words and at most 2 holes). The floor serves only here; it is never applied at 40 words or more. At 96.6% it would also pass 95%.
- **307 and 309** count each unresolved place as one word, as their status lines do. Counted at 3 words a place, as for 310, they
  would be 205/349 (58.7%) and 59/99 (59.6%), and the total 1,503/2,382 (63.1%). The class does not change.
- **322**: the first count (about 168 words, 80 certain, 49 probable, about 39 unresolved) was approximate; the marks of
  `reading_322.md` give 84, 45 and 17 groups. **311**: the marks give the status line (424, 44, 1, 65 groups); the restored [24]
  is written in clear inside the cipher and counts as a hole.
- `fraction_read` is now 0.651 (was 0.8). Each `read_share` is the sure-alone share; the per-document classes are unchanged.

The checker of every sheet is the author of the PR; the label claims nothing about the key.

Under the floor of #789 (at least 8 target signs per sheet; sheets are not added together). We apply the floor **per target, not
per sheet**: only the signs of this target count, not the signs of pandolfini1515 on the same sheet. W has 10 signs of 1514 and
x4 has 15 (16 on the sheet with 1 of 1515), both above it; x3 has 7 signs of 1514 (9 on the sheet with 2 of 1515), one under it,
although the sheet as a whole carries 9.

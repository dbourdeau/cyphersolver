# chateauneuf1699 — Châteauneuf to Louis XIV, Adrianople, 15 March 1699: the 38 "unglossed" groups on f. 148v (catalogue 7127)

Status: read in part, open avenues (519 of 568 cipher words, 91.4%: 1699 passage 17 of 18; 3 June 1693 279 of 318; 15 June
1693 223 of 232). Written up 22 Dec 2026.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Youngwoo Yoon (GitHub yyw0220-rgb, with OpenAI ChatGPT (GPT-6)), issue #1743, shows that the 38 groups the catalogue lists as
unglossed do carry the period decipherment: the decipherer's small hand ran ahead of the numbers and wrote the words for
cipher lines 5-7 above lines 3-4. Aligned word by word, the code values agree with the glosses elsewhere in the dispatch and
on ff. 139r-v, and 17 of 18 cipher words are read. The transcription and the place of the gloss have not been compared with
the scan here (archivesdiplomatiques.diplomatie.gouv.fr is refused by this session's network proxy, not an outside blocker).

Source: Centre des Archives diplomatiques de Nantes, Constantinople embassy, Series A, 166PO/A/6, dispatch of
Pierre-Antoine de Castagnères, marquis de Châteauneuf, to Louis XIV, Adrianople, 15 March 1699, ff. 148r-149v; the
groups on f. 148v (view 156, left side). Catalogue 7127 (vetted 8 Dec 2026, verdict open). The dispatch concerns the
dispute over the repairs to the Holy Sepulchre and the mufti's opposition.

Not the code of `chateauneuf1691` (AE/B/I/381, 1691-94): there 168 = du and 202 = nu; here 232 = du and 202 = de.
A separate folder: one key, one folder. `chateauneuf1691/NOTES.md` names CADN 166PO/A/6 as a place to look for clear
copies of the 1691-92 despatches; this volume is that series.

## The two intercepted letters of June 1693, same code (added 22 Dec 2026)

**Two readings.** Brice Dudout read these letters here first (PR #3091, this section and `na11691/`). Andrew Beling read them
separately and published later the same day (PR #3238, `beling/`): 3 June 279 of 318 cipher words (87.7%), read in part; 15 June 223 of
232 (96.1%), read. The counted texts are those of `beling/`. The transcriptions agree in 1,377 of 1,378 groups (15 June, after
185 98 207: 60 here, 6 in `beling/`; looked at again on 22 Dec 2026, a blot after the 6 leaves it open, so `beling/` now has it as a doubtful sign, not counted). Of 173 values in both keys, 167 are the same. The other six: 93 *uan* here, *esper* there
(from a letter of 1690; it gives *esperances*); 148 *tenir*, *rendre* (from the print of 1886); 253 *es*, *fu* (from a letter of 1690); 159, 193 (*et*, *est*) and 199 differ
little.

**Correction.** 405, 406 and 407 are not mute: they cancel the group before them (`beling/NOTES.md`). The period glosses of 1699 in
`na11691/glosses_166PO-A-6.md` (f. 148v) show it twice: 56 118 59 99 59? 405 is glossed *trouvé* (59 cancelled), and 18 405 108 53 stands
for *ris* (18 cancelled). So 18 = *sou*, taken from that gloss, is doubtful.

The rest of this section is the first reading, as written.

Status of the first reading: decoded, not read. **Held-out page (scan 0248), key frozen beforehand: 63 of 100 cipher words sure (63.0 %).**
Files in `na11691/`. The 1699 document above (catalogue 7127) is unchanged. They are filed here, not in a folder of their own,
because the code is the same: one key, one folder.

**Documents.** Nationaal Archief, The Hague, 1.01.02 (States General), inv. 11691, scans 0244-0249: copies of two
intercepted letters from Châteauneuf at Adrianople to Louis XIV. Letter 1, 15 June 1693 (scans 0244 to 0246, left page; date and
signature on 0246). Letter 2, 3 June 1693 (0246 to 0249; date and signature seen on 0249); its heading says it was sent by tartane
and intercepted by a Spanish governor in Sicily. French in clear with ciphered passages: 602 groups read in letter 1 (one more
illegible), 776 in letter 2. Inventory: <https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/11691>. Photographs
Nationaal Archief, CC0; none is copied here. The archive's machine-read (HTR) text is not used or quoted.

**Same code (scan 0247).** `frozen/PREREG.md`, `frozen/MESURE.txt`. Score: how well neighbouring values join as French, against
9,999 permutations of the same values. The 38 values of the 1699 key (from `alignment.tsv` and these notes; 15 of them are what
remains of a glossed word once the other groups are taken out): 97 pairs, S 0.284, best control 0.101, p 0.0001, criterion met. The
1691 key of `chateauneuf1691`: p 0.0246, criterion (0.005) not met. The author of the test had seen the image of 0247 reduced and
knew both keys before writing the protocol. One technical change after hashing, before any score: `frozen/ECART-1.md`.

**Key extended.** From period glosses in CADN 166PO/A/6 (`na11691/glosses_166PO-A-6.md`, ff. 131r-148v, one model reading) and from
context on scans 0244-0247 (`frozen/ajouts-contexte.tsv`): `frozen/cle-2.tsv`, 38 base values, 82 sure, 44 probable, 18 mute.

**Held-out measurement (scan 0248).** `frozen/PREREG-2.md`, `frozen/GEL-2.sha256`, `frozen/MESURE-2.txt`. The page was chosen on
layout; a reduced view of it had been seen for that. Key, transcriptions and script were hashed before it was opened; one run. Added
values (126): 130 pairs, S 0.132, best of 9,999 controls -0.081, p 0.0001 (criterion 0.005, met). Sure additions alone: 104 pairs,
p 0.0001. The key gives a value to 87.5 % of the 216 groups. This shows that the added values are better than chance, not that each
is right, and not that the page is read. Read with that key, the page has 63 sure words of 100, 11 probable, 26 unresolved
(`na11691/reading_0248_frozen_key.md`).

**After the measurement.** Six values were added (`na11691/key_after_measurement.tsv`) and some copying slips supposed. With them:

| | words | sure | sure + probable |
|---|---|---|---|
| scan 0248 | 100 | 63 | 89 (89 %, after the measurement: 15 of its 26 probable words depend on it) |
| both letters, passages 410...420 counted | 612 | 451 | 557 (91.0 %, after the measurement) |
| both letters, passages 410...420 left out | 603 | 450 | 557 (92.4 %, after the measurement) |

Leaving out the passages between 410 and 420 was decided after the measurement; none is on 0248. The second count of 557 has one word
more (a probable "muser") and one less (a sure word inside a left-out passage). The readings and the profile use the count with the
passages in: letter 2, 252 sure of 353; letter 1, 199 sure of 259.

**Limits.**

- The freeze is local: hashes and clock times from the author's machine, no comment in the freeze registry (#1023), so the order is
  the author's record, not proof.
- The sure/probable marks were set by one model reader (Claude Opus 5.6), after the measurement. No person has checked the
  transcriptions, the marks or the reading.
- The transcriptions are by two separate model readers per page, without key, HTR or each other's text. They agree on every group.
- The scripts keep the absolute paths of the author's machine; `mesure_v2.py` also needs a French corpus (c. 1700) that is not here.

**Passages between 410 and 420.** A memoir against Châteauneuf attributed to Beauquesne (CADN 166PO/A/6, view 66) says that what
stands between these numbers means nothing for the dispatch and that its author slipped in remarks of his own there, with the digits
reversed. This is only what the memoir describes; it has not been tested here, and no reading of these passages is given.

**Outside support.** The same CADN volume (view 96) cites a letter to the King of 15 June 1693 on the departure of "Hempskerker", the
name that letter 1 gives in cipher.

**Prior art (22 Dec 2026).** Nothing on these letters in the catalogue, leads, targets, or the project's pull requests. DECODE's public
record list: none of the 68 records found by "Constantinople" is a Châteauneuf letter or dated 1693; "Andrinople", "Adrianople" and
"Heemskerck" return nothing; "Chateauneuf" returns BL Add MS 61574 (The Hague, 1717-18). Record pages were not opened one by one. Not
seen: La Courneuve, Correspondance politique, Turquie, 133CP/24 (January 1692 to March 1694), where a deciphered original may be; the
printed Heinsius correspondence. An earlier reading cannot be excluded. Found by Andrew Beling: the code of 1690 on Cryptiana
(Tomokiyo 2015, Walker 2026), and an extract of the letter of 15 June printed by Hurmuzaki in 1886 from the decipherment of the time.

**Credits.** Youngwoo Yoon (issue #1743): the 1699 alignment, the starting key. Centre des Archives diplomatiques de Nantes,
166PO/A/6: the period glosses. Nationaal Archief: the photographs.

## The code

A numerical syllabary with word groups, read here only as far as these lines need: single letters and syllables
(2 a, 14 e, 50 r, 53 and 54 s, 59 u, 86 me, 98 re, 104 ga, 195 le, 198 se, 202 de, 232 du, 256 ne) and words (290
moufty, 347 qui, 95 instance?, 312 dessein). Values in `alignment.tsv`, each with where else it occurs.

## Files

- `transcription_f148v.txt` — cipher lines 4-7 with the word boundaries of the gloss (contributor's transcription).
- `groups_f148v.txt` — the 38 groups alone (lines 5-7), for the count.
- `alignment.tsv` — bundle, gloss word, and the occurrences elsewhere that support the values.
- `decryption_f148v.txt` — the aligned gloss words, lines 5-7.
- `reading.md` — reading in context, English translation, count.
- `na11691/` — the letters of June 1693: `frozen/` (protocols, manifests, keys, transcriptions, results, as hashed; in French),
  `decode.py` (writes `groups_*.txt` and `decryption_*.txt` with the frozen key), `reading_*.md`, `count.py` (every word count above).

## The contributor's evidence (issue #1743)

- The gloss for lines 5-7 stands above lines 3-4 of f. 148v, starting after "de", with an isolated "n" over the 38 on
  line 7. Line 4 is glossed "-le auroit du peu de succès de".
- F. 139r: "voir déposer le moufty qui nous traverse" over `169 / 202 197 198 50 / 290 / 347 / 346 / 56 88 99 51 198`;
  f. 139v: "la durée de la fortune du moufty" over `185 / 232 98 14 / 202 / 185 / 243 50 318 256 / 232 / 290`. Together
  they give 232 290 347 = du moufty qui; f. 148v also has 168 232 290 = raison du moufty. He says this cross-check was
  made after viewing the target.
- He makes no priority claim: the French is in the manuscript.

## Checks here (round-34 review, 10 Dec 2026)

- The catalogue's own reading of line 5, made independently in the 8 Dec 2026 vetting, "86 53 96 54 71 104 20 256 50
  195", agrees with the contributor's transcription in 9 of 10 groups (95 against 96, his doubt).
- The aligned values are consistent across all the glossed text he quotes: 50 = r in gagner, auroit, déposer,
  fortune, égard; 256 = ne in gagner and fortune; 53 = s in mes, temps, ses; 86 = me in mes and mettre; 98 = re in
  mettre and durée; 198 = se in ses and déposer; 202 = de on line 4 (twice), f. 139r and f. 139v; 232 = du on line 4,
  f. 139v and line 7; 2 = a in auroit and à; 14 = e in durée and exécution; 59 = u in auroit and peu.
- 54 = s in both instances (95 54) and desseins (312 54), so the final s of desseins is in the cipher; the
  contributor's "dessein[s]" needs no bracket.
- One small mismatch in his f. 139r quotation: seven words over six bundles, "le" with no group of its own (on f. 139v
  290 alone is moufty). Not material to f. 148v; to look at on the scan.
- Contamination: the reading is the period decipherment on the page; the contributor aligned it. The catalogue vetting
  found no edition of the passage.
- Not checked: the scan (host refused); the place of the misplaced gloss rests on the contributor's description.

## Count

18 cipher words in the 38 groups. 17 read; 1 hole: "de" at the end of line 5 (20[2], the second digit cut at the
binding, supplied from 202 = de). 17 of 18 = 0.944, measured; "read" under the short-text floor (fewer than 40 cipher
words, at most 2 holes) once the scan is checked.

## Transcription doubts

- third group of line 5 - read: 95 (contributor, comparing the last stroke with 195); checked: image (contributor), decode (the word is "instances" from the gloss either way), transcription (catalogue vetting reads 96); open until the scan is seen
- last group of line 5 - read: 20[2]; checked: image (contributor: only 20 visible at the binding), decode ("de", as 202 twice on line 4 and on f. 139v); counted as a hole
- the values inside the bundles of instances, desseins, exécution - read: as gloss words only; checked: image (contributor), decode; single values (229, 341, 298, 80) not fixed; 298 also stands in a run glossed "commette avec luy" on f. 139r

- 1693 letters, all groups - read: two model readers agree on 1,377 of 1,378 (15 June, after 185 98: 60 or 6, not settled); checked: image, decode, transcription; the doubtful signs, each with what settled it, are listed in beling/NOTES.md
- 1693 letters, copying slips on scan 0248 (Caimacan, discours, par twice, Reis, Cadileskier) - read: as written, counted as holes; checked: image, decode, transcription (beling/NOTES.md)

## Remaining gaps

- The transcription and the position of the gloss against the scan (f. 148v, view 156; ff. 139r-v) - blocker: workable; archivesdiplomatiques.diplomatie.gouv.fr is refused by this session's network proxy
- 20[2] at the end of line 5 - blocker: illegible; cut at the binding; counted as a hole
- The clear original in the Turquie political correspondence (Affaires étrangères, La Courneuve), which the catalogue's "verify" asks for - blocker: workable; not searched
- 1693 letters: codes without a value or a settled sense (358, 330, 244, 375, 354, 274, 328, 388, 377, 360, 351, 253, 837, 321, 153, 371, 357, 299, 260, 339, 409, 69, 300, 166 and others) - blocker: workable; more glosses in 166PO/A/6 (views 97-99 and 163-355 not examined, most others seen only reduced)
- 1693 letters: a deciphered original in 133CP/24, La Courneuve - blocker: needs-physical-access; the notice has no images
- 1693 letters: a person's check of transcription and marks - blocker: workable
- 1693 letters: the passages between 410 and 420 - blocker: workable; the memoir's account of them not tested

## Escalation

- [x] siblings: the glossed folios 139r and 139v of the same volume give du, moufty, qui, de (contributor); the rest of the volume's cipher not worked
- [x] clear-pages: 1699, the period decipherment stands on the leaf itself; 1693, the machine-read text of inv. 11691 searched, none (beling/NOTES.md); neighbouring views opened on 23 Dec 2026 (0242, 0243, 0250, 0251), none found. A postscript on 0243 right announces these copies, passed on by the English minister. The received originals (Correspondance politique, Turquie) not looked for
- [n/a] known-keys: the period decipherment is on the page; not the 1691-94 code of chateauneuf1691
- [x] print: catalogue 7127 vetting found no edition of the passage
- [n/a] key-rebuild: the reading is the period gloss, not a rebuilt key
- [ ] retry: the scan check

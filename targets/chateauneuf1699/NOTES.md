# chateauneuf1699 — Châteauneuf to Louis XIV, Adrianople, 15 March 1699: the 38 "unglossed" groups on f. 148v (catalogue 7127)

Status: in progress (round-34 review, 10 Dec 2026). Youngwoo Yoon (GitHub yyw0220-rgb, with OpenAI ChatGPT (GPT-6)),
issue #1743, shows that the 38 groups the catalogue lists as unglossed do carry the period decipherment: the
decipherer's small hand ran ahead of the numbers and wrote the words for cipher lines 5-7 above lines 3-4. Aligned
word by word, the code values agree with the glosses elsewhere in the dispatch and on ff. 139r-v, and 17 of 18 cipher
words are read. Not written up yet: the transcription and the place of the gloss have not been compared with the scan
here (archivesdiplomatiques.diplomatie.gouv.fr is refused by this session's network proxy, not an outside blocker).

Source: Centre des Archives diplomatiques de Nantes, Constantinople embassy, Series A, 166PO/A/6, dispatch of
Pierre-Antoine de Castagnères, marquis de Châteauneuf, to Louis XIV, Adrianople, 15 March 1699, ff. 148r-149v; the
groups on f. 148v (view 156, left side). Catalogue 7127 (vetted 8 Dec 2026, verdict open). The dispatch concerns the
dispute over the repairs to the Holy Sepulchre and the mufti's opposition.

Not the code of `chateauneuf1691` (AE/B/I/381, 1691-94): there 168 = du and 202 = nu; here 232 = du and 202 = de.
A separate folder: one key, one folder. `chateauneuf1691/NOTES.md` names CADN 166PO/A/6 as a place to look for clear
copies of the 1691-92 despatches; this volume is that series.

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

## Remaining gaps

- The transcription and the position of the gloss against the scan (f. 148v, view 156; ff. 139r-v) - blocker: workable; archivesdiplomatiques.diplomatie.gouv.fr is refused by this session's network proxy
- 20[2] at the end of line 5 - blocker: illegible; cut at the binding; counted as a hole
- The clear original in the Turquie political correspondence (Affaires étrangères, La Courneuve), which the catalogue's "verify" asks for - blocker: workable; not searched

## Escalation

- [x] siblings: the glossed folios 139r and 139v of the same volume give du, moufty, qui, de (contributor); the rest of the volume's cipher not worked
- [ ] clear-pages: the regular Turquie correspondence copy of the dispatch not looked for
- [n/a] known-keys: the period decipherment is on the page; not the 1691-94 code of chateauneuf1691
- [x] print: catalogue 7127 vetting found no edition of the passage
- [n/a] key-rebuild: the reading is the period gloss, not a rebuilt key
- [ ] retry: the scan check

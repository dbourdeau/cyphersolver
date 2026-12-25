# forli1492: the abbot of Forlì to Maffeo da Treviglio, Buda, spring 1492

Status: read in part, open avenues (23 Dec 2026). V2045: 219 of 225 cipher words sure (97.3 %). Of V2044, V2046 and V2091 only some lines are transcribed, against clears of the time; they are not counted. Write-up: `docs/forli1492.html`. Contributed by Brice Dudout (PR #3282).

Archivio di Stato di Milano, Sforzesco, Potenze Estere, Ungheria 645 (and 645 "Ungheria e Oriente"), seen in the
Vestigia database. Images are for non-commercial use and are not reproduced here; record numbers (V...) are Vestigia's.

## What was already there

- **The contemporary decipherments.** Milan deciphered most of this correspondence at the time. V2092 is the clear of
  V2091; V2222 has the decipherment between its lines. The key below is rebuilt from those two.
- **Two clears that Vestigia does not link to their originals**: V2093 is the clear of V2044, and V2925 the clear of
  V2046. V2044 and V2046 are therefore transcriptions of letters read in 1492, not new readings.
- **DECODE marks V2045 "Decrypted".** By shelfmark, date and page count, R1149 = V2044, R1150 = V2045, R1151 = V2046
  and R1153 = V2091. All four public record pages say "Decrypted", with "Tamás Bakócz?" as author of the first three.
  They give no key, no decrypter and no publication; the attached documents need an account and were not opened. A
  reading of V2045 may therefore exist already, and we do not present ours as the first.
- `targets/buda1489/NOTES.md` had already set the abbot's cipher (R1146/R1147) apart from Maffeo's own and pointed to
  the clear of R1147. Our test on both is below.
- Labancz's thesis (PPKE, open access) prints 1491 pieces only. We found no edition of V2044, V2045 or V2046.
  **Not consulted**: Berzeviczy 1914 and Horváth-Neumann 2012 (not found in open access; Vestigia
  cites Berzeviczy's no. CXLVI for V2019 = R1147).

## Pieces

| Vestigia | what it is | clear | here |
|---|---|---|---|
| 2091 | abbot to Maffeo | 2092 | p. 2 ll. 3-12, held-out test |
| 2044 | same cipher, 2 pp. and a short third | **2093**, 15 Apr 1492, signed "Abbas Forlivien." | p. 1 ll. 1-12 collated |
| 2046 | same cipher, 3 pp. | **2925**, "Bude die decima octava Maij" | p. 1 ll. 1-6 collated |
| 2045 | same cipher, 27 lines, a faint signature line and an address | none found | read, below |

## Key

`key.tsv`: homophonic, with separate signs for doubled letters, seven code signs for people and titles, and nulls that
often fall between phrases. Source of each value in the last column. The signs `3` (n) and `g` are hard to
tell apart; the first transcriber wrote `3` for both and the decode gives n, the blind one separated them. `C`, `B` and
`I` were added after the test: `B` and `I` from the clears, `C` from context in V2045 and then in V2044 and V2046.

## Test (protocol hashed first)

V2091 p. 2, 530 signs, against V2092: character agreement **0.9590**, best of 200 shuffled keys 0.2398 (criterion:
0.85, and 0.30 above the best control). **Passed.** Deviations, all declared: ll. 1-2 were dropped because their clear
had been seen; a first run stopped on a label error and gave no result; the transcriber knew the key and Italian.

Collation of the opening lines: V2044 against V2093 0.9604, V2046 against V2925 0.9421. These are not blind: the
opening of each clear had been seen. The clears are transcribed only in part, with gaps where a name was unclear.

## V2045

Two transcriptions, the second blind (a separate Claude Opus agent given the images and the key, not our text):
1052 of 1060 signs agree. Five of the eight differences are `3` against `g`, where the blind reading supports
*cognoscere*, *goverati*, *Gregorio*, *magnifico*.

`v2045_reading.txt`: 225 words, 6 probable and counted as holes, 219 sure (97.3%). "Sure" is our own grade; no
palaeographer has checked it. `replay.py` prints the raw decode line by line (`v2045_decryption.txt`).

Probable: *iandiu*, *vos* and *unice* (small signs added above the line), *beneficio* (the cipher has *benefio*), *lo*
after it, and the end of the signature. After "18" a faint line at the torn edge begins illegibly, then gives *abbas*
and *forl...*.

`_check_reading.py` gives V2045 a clean share of 0.545 ("marginal"): it counts the words between bars as gaps and
does not know several period and Latin forms. We leave the file as it is.

**Sender.** Vestigia gives V2044-V2046 to Tamás Bakócz. V2093 and V2925 are signed by the abbot of Forlì. V2045 names
the bishop of Győr (Bakócz) in the third person, and its writer calls himself "your abbot".

**Date.** Vestigia dates V2045 and V2046 18 March 1492. The clear of V2046 is dated 18 May. V2925 itself has no year in
its date; it answers letters "of the 2nd of April", which fits V722 (2 Apr 1492), against Vestigia's 1491 for V2925.
A later pencil note at the head of V2045 reads "1492 Marzo 18 Buda", probably the source of that date. V2045 says only "die 18": 18 May 1492 is likely, by its company with V2046, but not proved.

## The 1492 key on R1146 and R1147 (1491): failed as it stands

Rule hashed before the images were opened: this key unchanged, signs outside it counted as errors, same thresholds as
above. The DECODE images need an account, so we used Vestigia's public photographs of the same letters, V2016 (R1146)
and V2019 (R1147). Vestigia and the letter date V2016 16 September 1491; DECODE says 16 October.

| letter | lines | clear | signs | not in key | agreement | best control | result |
|---|---|---|---|---|---|---|---|
| R1146 | p. 1 ll. 1-10 | V591 | 532 | 125 | 0.7069 | 0.2807 | **failed** |
| R1147 | p. 1 ll. 1-16, cipher runs | Labancz no. 45 | 435 | 95 | 0.7557 | 0.3995 | **failed** |

R1147 has no line wholly in cipher, so its portion was changed to the cipher runs before anything was transcribed. The
control scores are higher there because short runs are matched one by one.

*Diagnostic after the failure, not a pass.* The errors come mostly from signs absent in 1492. With nine values added,
fitted on these same lines (`r1146_r1147/signs_1491.tsv`, two of them on a single case), agreement is 0.9337 and
0.9658. The 1491 letters thus look like an earlier state of the same cipher, with other signs for a, r, m, g, f, b.
This needs a fresh portion to confirm. Both letters have a clear, so neither is a new reading.

## Remaining gaps

- V2045, six probable words (*iandiu*, *vos*, *unice*, *beneficio*, *lo*, the signature) - blocker: workable. Next step: a third reading of the small signs above lines 2 and 26 on the Vestigia photograph.
- V2045, the start of the signature line - blocker: illegible; torn edge.
- V2045, the address - blocker: workable; not transcribed. Next step: transcribe it from the photograph; it may name the place where Maffeo was.
- V2044 after p. 1 l. 12, V2046 after p. 1 l. 6, V2091 outside the lines used - blocker: workable; not transcribed. The contemporary clears V2093, V2925 and V2092 exist, so this would test the key, not give a new reading.
- The nine signs of 1491 (`r1146_r1147/signs_1491.tsv`) - blocker: workable; fitted, not tested. Next step: transcribe other lines of R1146 and R1147 and test them there.
- The year and month of V2045 - blocker: too-short; the letter says only "die 18". 18 May 1492 is likely.
- The documents attached to R1149-R1151 and R1153 in DECODE - blocker: workable; an account is needed. They may hold an earlier reading of V2045.

## Transcription doubts

The blind transcriber's list (`trans/v2045_B_doubts.tsv`) and the eight signs on which the two transcriptions differ. "Image" is the Vestigia photograph as seen by the two transcribers, both AI agents; "transcription" is the other of the two. No person has checked these signs.

- 3 or g (l. 10 cognoscere, l. 18 goverati, l. 19 Gregorio twice, l. 22 magnifico) - read: g; checked: image, decode, transcription; the blind reading has g, the first transcriber wrote 3 for both signs
- s or e (l. 2, end of the insertion, cut by the edge) - read: s, |vos| probable; checked: image, decode, transcription; first transcription s, blind one e; not settled
- place of the insertion q 9 s (l. 2) - read: after the last signs, per |vos| cepta; checked: image, decode, transcription; not settled
- interlinear 4 (l. 2) - read: 4, |iandiu| probable; checked: image, decode, transcription; not settled
- trace after 9 (l. 9, page edge) - read: nothing, apresso; checked: image, decode, transcription; only the blind transcription notes it
- e at the end of "el" (l. 11) - read: el Stato; checked: image, decode, transcription; the blind transcription has one e more, not wanted by the word
- interlinear 3 (l. 26) - read: n, |unice| probable; checked: image, decode, transcription; its place between q and 4 is not settled
- f or q (l. 1), blot on 8 (l. 1), T or Q (l. 7), e or o (l. 21), blot on D (l. 24) - read: frater, havete, stata, potrete, et mori; checked: image, decode, transcription; both transcriptions agree
- interlinear 7 (l. 3), q (l. 16) and u (l. 24) - read: sempre, status, quid; checked: image, decode, transcription; both transcriptions agree
- S or W (l. 18, l. 26), D or z (l. 20) - read: essere, possa, multe; checked: image, decode, transcription; both transcriptions agree
- faded last signs (l. 15, l. 22) - read: null; checked: image, decode, transcription; both transcriptions agree

## Escalation

Filled for the write-up of 23 Dec 2026 from the sections above.

- [x] siblings: V2044, V2046 and V2091 sampled and collated; V2222 used for the key; R1146 and R1147 (1491) tested with this key, failed as it stands.
- [x] clear-pages: V2092 (clear of V2091), V2093 (of V2044), V2925 (of V2046) and the decipherment between the lines of V2222. None found for V2045.
- [x] known-keys: no key table of the abbot's cipher is known. Maffeo da Treviglio's own cipher is another system (`targets/buda1489/`). DECODE gives no key on the public pages of R1149-R1151 and R1153.
- [x] print: Labancz's thesis prints pieces of 1491 only. Berzeviczy 1914 and Horváth-Neumann 2012 were not found in open access and were not seen.
- [x] key-rebuild: key rebuilt from V2222 and V2091 p. 1; held-out test on V2091 p. 2 passed.
- [ ] retry: a third reading of the doubtful signs of V2045 has not been made.

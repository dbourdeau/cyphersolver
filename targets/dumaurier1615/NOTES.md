# dumaurier1615 — Du Maurier's cipher, The Hague, Sept-Nov 1615 (BnF Français 15956)

**Status: in progress, partial. Nothing is read as a whole.** The key of the first system (A) is partly recovered from the interlinear glosses
of the time; one pre-registered test (system B) failed; the last portion (views 430-431) was kept back and has not been used.

Credit: Brice Dudout and AI agents (Claude Opus and Sonnet; Fable for gloss reading). Found in the TAMIS visual sweep, 7 Dec 2026 (lead 7046, issue #1519).

## 1. The item
- Benjamin Aubery du Maurier (signs "Dumaurier"), French ambassador at The Hague, to Puysieulx and to the King, 23 Sept - 4 Nov 1615.
- **Shelfmark: BnF Français 15956**, not 15955 as in lead 7046: the IIIF manifest of Gallica ark:/12148/btv1b9061293m says "Français 15956 ...
  Correspondances diplomatiques originales concernant les relations entre la France et la Hollande (1605-1623). II Années 1614-1615".
  Folio = view - 5 (f. 427 = view 432). Views 409-437 and 452-456 were used.
- Two systems (`verification/avenants/AVENANT-1.md`, written before any key work):
  **A** (23 Sept - 4 Oct 1615, views 409-431): letter-like signs plus numbers; **B** (mid-Oct - Nov, views 432-454): the signs and numbers of the table we built
  from Du Maurier's dispatch of 3 April 1623 (fr. 15954), kept in a separate work (its table is filed here only as the frozen input of test B).

| Letter | Views | To, date | System | Gloss | Used |
|---|---|---|---|---|---|
| L1 | 409-410 | Puysieulx, 23 Sept | A | yes | training |
| L2 | 411-412 | Puysieulx, 23 Sept (2nd) | A | yes | training |
| L3 | 415-416 | copies of replies, 28 Sept | A | yes | training |
| L5a | 417-420 | the King, 29 Sept, duplicate | A | **no** | not transcribed yet |
| L5b | 421-423 | the King, 29 Sept, original | A | yes | training |
| L6 | 424-425 | Puysieulx, 29 Sept | A | yes | training |
| **L7** | **430-431** | **Puysieulx, 4 Oct** | A | yes | **reserved, untouched** |
| L8-L11 | 432-454 | Puysieulx / the King, Oct-Nov | B | yes | test B (436-437) |

## 2. The system (A), in short (details: `signs/ALPHABET-V5.md`)
Homophonic substitution on letter-like signs (circle with a dot = s, rho = n, sigma = o, barred 8 = u, barred b = t, long f / looped d / g = e, hooked C = i ...),
**marks above the signs that change the value** (bare a = d, a under a bar = r; a bar on a number is neutral), and a **nomenclator of numbers 1-100**
(16 la, 17 le, 44 de, 45 du, 72 par, 75 que, 79 qui, 82 re, 81 ra, 53 est, 51 tion, 26 marquis ...), numbers standing for syllables and whole words. Jargon names are written in
clear (the King of England = "sobre", the States = "satin", Holland = "pied tortu"); `cle/jargon-T*.tsv`.
New: no trace of this cipher at Daniel's repo, Tomokiyo/Cryptiana (the 1616 Du Maurier key, Clair. 369, is an all-number cipher with 0 / 63 number agreements with system B), or DECODE.

## 3. How the key was recovered: glosses of the time ("key recovered from adjacent plaintext", partial)
The decipherer of the time wrote the plaintext words above the cipher lines of L1, L2, L3, L5b, L6 (views 409-425). The key was rebuilt from those pairs:
1. Cipher transcribed **separately** from the gloss, each with x,y positions (method of PR #1441): 9 agents for the cipher (`cle/v2/chiffre/`), the gloss read by agents and then by Fable
   from generic image tiles (`cle/v4/glose/`, 1210 words; a model reading of cursive glosses, **not human-checked**: two readings agree on 37 % of words).
2. Sign shapes arbitrated by **blind human choice** (Brice Dudout) on five sheets of cropped signs (separating ℓ from hooked C, rho from p-bar, sigma from o-o, circle-dot from theta,
   a under a bar from bare a, hbar, bar on c). One control of sheet 5 (DM5-13) was a bad control (gloss underline above an `a`); the answers were kept.
3. v5 re-transcription of the marks above signs (412 tokens of a/tau/c/h/hbar, two blind passes, arbitration; `cle/v5/`).
4. Alignment cipher token <-> gloss letters word by word (EM, numbers learned as a separate dictionary, `tools/align_v4.py`) -> `key.tsv`: **60 labels, 25 sure, 35 probable**
   (rule in `tools/make_key_v5.py`: sure = >= 10 attestations and >= 0.70 share). Homophones: e = f, delta, g; s = odot, inf, ~q; n = rho, T; o = sigma, qbar; u = eightslash, pi; etc.
5. `decodings/DECODING-VS-GLOSS-v5.tsv`: every glossed row decoded token by token with the key, next to the gloss words of that row. **In-sample** (the same pages built the key):
   a consistency table to read by eye (e.g. "contraires a la trefue", "plus belles protestations du monde"), not a test. `?` = no value in the key.

## 4. Validation, and what it does not prove
- **Cross-validation (leave one letter out, key trained on the other four, 200 permuted-key witnesses)**, score = LCS(decoded, gloss) / decoded characters over the glossed tokens
  (`tools/mesure_v2.py`, `tools/mesure_v2_av1.py`). Result with the v5 transcription and the corrected rule: **pooled 0.845** (L1 0.887, L2 0.851, L3 0.814, L5 0.840, L6 0.743),
  best witness 0.55-0.62, margins +0.16 to +0.30 (`verification/cv/DIAG-CV-A-v5-av1.txt`; the line labels say "v4" because a string is hard-coded in `cv_v4.run`, the data are v5).
  History: v2 0.732, v3 0.726, v4 0.760 (old rule); v5 0.755 (old rule) / 0.845 (corrected rule).
- Limits: (i) alignment parameters were chosen by sweeping this same cross-validation, so 0.845 is optimistic; (ii) the scoring rule was amended once, for the reading order of the gloss
  (`verification/avenants/AVENANT-1-0912.md`, time-stamped RFC 3161 before the corrected scores were computed, but after the defect was diagnosed on the training pages);
  (iii) the glosses are a model's reading; (iv) the pass rule (S >= 0.85 and >= best witness + 0.30) is hard to meet because the LCS against a gloss twice as long as the decoded text gives witnesses of 0.55-0.62.
- **Condition set in advance for measuring the reserved portion: pooled corrected CV >= 0.88. Not reached -> pause.** No key is frozen, no measure was run on views 430-431.

## 5. Pre-registered test B (system B): FAIL
`verification/measure-B/PREREG-B.md` (time-stamped 09/12 10:09:42 GMT): the table B2 of 1623 (sha256 db45340e...) applied unchanged to the letter of 4 Nov 1615 (views 436-437);
cipher transcribed by a new agent without the gloss (10:35:43), gloss by another without key or cipher (10:55:10), one measurement:
**S = 0.626, best of 200 witnesses 0.514; PASS needed S >= 0.85 and S >= witness + 0.30 (0.814): FAIL** (`RESULTAT-B.md`, no second measurement). A signal above chance, no attestation of "B2 already used in 1615".

## 6. The reserved portion (views 430-431)
`verification/avenants/RESERVATION.md` (time-stamped before any key work, 09/12 06:40:53 GMT) reserves L7 (4 Oct 1615). A blind cipher-only transcription (agent without gloss, 34 rows, 607 tokens)
was made and its hash time-stamped (`verification/reserved-portion/`; the file itself is not filed). Diagnosis from it: system A. Nobody has opened the images of those views for the key,
and no gloss of them has been transcribed. Left blank for a future test (by us after a freeze, or by anyone with the Gallica views).

## 7. What blocks
1. **Nomenclator**: many numbers are whole rare words (25 hapax in `cle/v4/DICO-NOMBRES-v4.tsv`); a cross-validation cannot learn them and they stay undecoded on a fresh letter.
2. **Short letters**: L3 (113 decoded characters) and L6 (144) are noisy.
3. **Metric**: LCS over a gloss twice the length of the decoded text (numbers decode to 1-12 letters).
4. **Marks**: 52 doubtful marks remain (v5), the two-dot mark is not modelled, the gloss underline is confused with the bar.
5. **Duplicate L5a** (views 417-420, same text as L5b, other encipherment, no gloss) is not transcribed: it would give homophones and number values.
6. The gloss is read by a model; a palaeographer reading the cursive glosses would help most.

## Remaining gaps
- System A, the five glossed letters (L1, L2, L3, L5b, L6) - blocker: not-attempted; the key is partial (25 sure, 35 probable labels) and no reading file is made: the glosses of the time give the text, but they are a model's reading, not checked by a person.
- Nomenclator numbers that code whole rare words (25 hapax) - blocker: open-codes; the glosses over them value some once each.
- Views 430-431 (L7, 4 Oct 1615) - blocker: not-attempted; reserved on purpose for a held-out test once a key is frozen.
- Duplicate L5a (views 417-420, no gloss) - blocker: not-attempted; not transcribed; it would give homophones and number values.
- System B letters (views 432-454) - blocker: not-attempted; the 1623 table failed test B (0.626); their own glosses could rebuild the B key.
- 52 doubtful marks above signs and the two-dot mark - blocker: not-attempted; a person checking the marks on the Gallica views.

## Escalation
- [x] siblings: the 1616 Du Maurier key (Clair. 369, Cryptiana) is another, all-number cipher; the 1623 table (fr. 15954) tested on system B (failed).
- [x] clear-pages: the interlinear glosses of the time are the decipherment of L1-L6 and of the B letters; they are the key's training data.
- [x] known-keys: 1616 and 1623 Du Maurier keys tried (above); none fits system A.
- [ ] print: no edition of Du Maurier's 1615 Hague dispatches searched (Ouvré's and Aubery du Maurier's memoirs not checked).
- [ ] key-rebuild: L5a not used; a palaeographer's reading of the glosses would help most.
- [ ] retry: after a frozen key.

## Transcription doubts
- 52 marks above signs (bar, tau, c, h, hbar; v5 passes A and B, `cle/v5/ARBITRAGE-v5.tsv`) - read: arbitrated by majority, still doubtful; checked: transcription (two blind passes), decode; not checked on the image by a person.
- sign shapes (l against hooked C, rho against p-bar, sigma against o-o, circle-dot against theta, a under a bar against bare a, hbar, bar on c) - read: by Brice Dudout's blind choice on five sheets of cropped signs (`cle/v5/REPONSES-P5.tsv`); checked: image (a person, blind), decode; one control of sheet 5 (DM5-13) was faulty.
- the glosses (1210 words) - read: by a model (Fable) from image tiles; checked: two model readings agree on 37 % of words; not checked by a person.

## 8. Files
`key.tsv`; `signs/ALPHABET-V5.md` (+ transcribers' sign notes); `cle/v2/chiffre/` (cipher transcriptions v2: format `page, row, idx, x, y, token, conf`), `cle/v5/` (v5 marks, passes A/B, arbitration, Brice's sheet answers),
`cle/v4/glose/` (gloss words with positions), `cle/v4/DICO-NOMBRES-v4.tsv`, `cle/ALIAS-A.tsv`, `cle/KEY-A-FABLE-0912-NON-GELEE.tsv` (seed of the aligner, an earlier unfrozen key); `decodings/`; `tools/`; `verification/`.
Run (paths relative to the scripts, no network): `python3 -I tools/make_key_v5.py` (rebuilds key.tsv and the decoding table) and `python3 -I tools/cv_v5_av1.py v5` (reproduces 0.845).
No image of the BnF manuscript is shipped; the views are on Gallica under the ark above.

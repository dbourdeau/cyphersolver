# adolfjohan1657b: four partly enciphered dispatches, Marienburg, April-May 1657

**Status: already solved in the period (contemporary "Translat" decipherments in the same volume). New here: transcription, confirmation of the PR #2683 key on these letters, and an extension of that key (omega-glyph codes). Key validation: version 1 missed its preregistered bar on the 26 April letter (0.834); version 2, a single measurement on the 23 April letter against a second independent reading of the Translats, met it (0.854), on a weak reference (see "Version 2").**

## Source
Stockholm, Riksarkivet, De la Gardieska samlingen, SE/RA/720222/01/C/I/E 1329, digitized volume R7000017. Prince Adolf Johan (Count Palatine, Swedish Generalissimo in Prussia) to Count Magnus Gabriel De la Gardie at Riga:
| Dispatch | Cipher | Translat | Groups |
|---|---|---|---|
| 20/30 April 1657 | 00097-00098 | 00099-00100 | 295 |
| 23 April 1657 | 00102-00103 | 00101 | 189 |
| 26 April 1657 (O.S.) | 00107-00108 | 00105-00106 | 218 |
| 4 May 1657 | 00109-00111 (left) | 00111 (right)-00112, passages A, B, C | 890 |

German letters with enciphered passages (63 segments, 1,592 groups). Each Translat is written in German, under a Swedish heading ("Translat af Hertig Adolph Johans bref de dato Marienburg …"). It gives the whole letter in clear, including the enciphered passages.

## Relation to PR #2683
PR #2683 (Precatio, with Viktor Kvant) reads two other dispatches in the same volume (00178-00181, Nov 1657; 00293-00294, Apr 1658). It does not cover these images. Its key decodes these letters directly. Example, 20/30 April: `30.37.10.32.33.18.65.8.36…` → "trouppen ein versuch auff die littwische zu thun". The Translat has "seinen trouppen ein verzuk auff die Littawische zu thun". All key credit for the base alphabet goes to PR #2683.

**Merge order:** this folder depends on #2683 (the key it extends and tests; not merged at the time of writing), so it is merged after, or together with, #2683.

## Additions
- 30 and 60 are nulls (pairs with the 20/30 April Translat).
- The 26 April and 4 May letters use extra codes written with an omega-shaped glyph (ω). Values were inferred from the German context of the 4 May letter only: ω = e, ω2 = e, ωo = s, ω3 = l, ω4 = r, ω6 = d, 6ω = h, 7ω = f, 9ω = u, 10ω = i, and 2ω is a null. The glyph is transcribed as it appears on the page. Whether "7ω" and "70" are the same sign is the main uncertainty in the transcription.

## Protocol and measurements (hashed protocol, single measurements)
The protocol, transcription, Translat passages and PR #2683 key were frozen by SHA-256 in that order. The freeze stayed local and did not leave the machine before measurement (deviation from the #1014 convention).
- Transcription: two independent AI readers agreed on 0.982 of 1,591 groups. Disagreements were settled on enlarged crops (5 changes).
- PR #2683 key, unmodified, on the 20/30 April and 26 April passages: coverage was 0.835 of all groups and character agreement with the Translat 0.780. The best of 200 shuffled keys scored 0.228. The preregistered bar (0.85 for both) **was not met**.
- Extended key on the held-out 26 April letter: coverage 0.991, agreement 0.834. The best of 200 shuffled keys scored 0.287. The bar (0.85) **was missed by 0.016**. The gap comes mostly from our AI reading of the Translat cursive. For example, the decryption gives "besetzung hiesiger [p]lätze" where we had read "beforderung hiesiger glücklichen". These figures are not recomputed.
- Not preregistered: the 23 April Translat (image 00101) was found after decryption, and its wording agrees ("unverhoffte todt deß Kaysers", "conjunction mit den Ragotzy und Cosaquen", "der Polnische gesandter Lessinski").
- After the extension, 1,583 of 1,592 groups have a value. Nine remain without one.

## Version 2: second reading of the Translats and one measurement on the 23 April dispatch
Version 1 (above, files in `v1/`) missed its bar on the 26 April letter by 0.016, and we suspected our own reading of the Translat cursive. Version 2 tested that with fresh readers, under a protocol hashed before any reading (`v2/PROTOCOLE-V2.md`, SHA-256 619bc840...).
- **Readers.** Two sets of four fresh AI readers (R5, R6), one per dispatch, saw only anonymised line bands of the Translats (42 bands, order checked before sending; not published). They saw neither the key, nor the decipherment, nor the numbers, nor earlier readings. Raw readings: `v2/LECTEUR-R5.txt`, `v2/LECTEUR-R6.txt`.
- **Agreement R5/R6 (measured):** by character 0.885 / 0.813 / 0.945 / 0.864 for 20/30 April, 23 April, 26 April, 4 May (total 0.875); by word 0.693 / 0.561 / 0.776 / 0.638 (total 0.664). The 23 April reference is the weakest. Consensus with disagreements kept: `v2/CONSENSUS-TRANSLAT.txt`; letters where both readers agree (the reference of the measurement): `v2/CONSENSUS-SQUELETTE.txt`.
- **Freeze.** Transcription, consensus, key and omega complement were hashed (`v2/GEL-MANIFESTE.md`); the manifest was posted as a comment on PR #2683 at 22:55:44 UTC, before the measurement (#1014 convention met for this step; it was not met in version 1).
- **Measurement (once, 23 April dispatch, images 00102-00103, never used to build the key or the omega values).** Coverage 1.000 (189 of 189 groups). Character agreement of the 164 deciphered letters with the consensus skeleton (937 letters): **0.854**. Best of 200 shuffled keys (seed 1657): 0.488 (mean 0.306). Bar (coverage >= 0.85, agreement >= 0.85, best witness + 0.30): **met**, with 0.004 to spare on the 0.85. Against each reader alone: 0.878 (R5), 0.866 (R6); not used for the decision. Details: `v2/MESURE-D2.md`, `v2/MESURE-D2.out`, `v2/mesure_d2.py`.
- **Limits (analysis).** The score is a precision against a Translat much longer than the deciphered passage, so shuffled keys already reach 0.49. The Translat of 23 April (image 00101) stops in mid-sentence. The decipherment of this dispatch had been seen before version 2 (it was held out from the key, not from our eyes). The readers are models; no human has checked the Translat readings. One short dispatch (164 letters): evidence that the key fits, not a proof for the whole volume.
- **Comparison with the first-pass Translat readings (R3/R4), made after the consensus was built:** character agreement 0.84-0.91 per dispatch; no clear gain. The shortfall of version 1 is therefore not explained by reader quality alone.
- The two scripts now find their inputs relative to their own location (`pathlib`; `key.tsv` and `v1/` one level up) and open files as UTF-8. Replayed from this folder (no numpy needed), `mesure_d2.py` prints exactly `v2/MESURE-D2.out`, and `v2agree.py` regenerates `ACCORD-R5-R6.json`, `CONSENSUS-SQUELETTE.txt` and `CONSENSUS-TRANSLAT.txt` byte for byte. `mesure_d2.py` skips the omega rows of the merged `key.tsv` and reads those codes from `v1/CLE-COMPLEMENT-OMEGA.tsv`, as the measurement did (the 200 shuffled keys depend on that). Neither script is listed in the freeze manifest (`v2/GEL-MANIFESTE.md`); the figures are unchanged.

## Limits
- Transcriptions are AI-only, with no human eye-check. The Translats were read by AI only (first pass: enciphered passages of two dispatches; second pass: all four, whole pages).
- reading_review is left to the maintainer.
- Images are not included. They are available on the Riksarkivet viewer under the reference above.


## Remaining gaps
- 9 code groups without a value ({c}, ww, 1ω, 5ω, 90, 200 x2, 201, one illegible): illegible (omega/zero confusions).
- Translat readings are AI-only; the two readers agree on 0.665 of words: illegible (difficult cursive), a human reading would sharpen the figures.

## Escalation
- Key from sibling PR #2683 applied and extended: done.
- Contemporary decipherment (Translat) located for all four dispatches: done.
- Held-out measurements against 200 shuffled keys: done (26 April, 0.834 missed; 23 April, 0.854 met).
- Independent second reading of the Translats: done (two readers).
- Human eye-check of transcription and Translats: n/a for this agent; left to reviewers.
- DECODE not checked for E 1329: n/a (not queried).

Prepared with Claude agents.

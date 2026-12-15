# Manrique to Ferrante Gonzaga, Rome, 6 January 1554

**Catalogue 1563, Manrique only · decoded, not read.** The external key supports individual words.
The Spanish and English are drafts.
[Estense, Autografoteca Campori, Lettera M, Manrique, Juan, cc. 16–17](https://edl-jarvis.cultura.gov.it/meta/iiif/fd98f7be-fe33-4a4c-a087-bdb8928f6e0e/manifest).
The letter appears to propose bringing someone from Massa into royal service. The 17v summary names the
Marquis of Massa. It supports the subject but supplies neither the wording nor a value for the group
before *de Masa*. In the clear conclusion Manrique refers to Capilupo and a conversation in Morón's presence.

[Transcription](transcription/m1563_transcription.md) · [Sign index](transcription/m1563_signs.tsv) ·
[Unedited output](decryption/m1563_decode.txt) · [Draft Spanish](decryption/m1563_reading.md) ·
[Draft English](decryption/m1563_en.md) · [Key for this hand](key_m1563.tsv) · [Prior work](PRIOR_ART.md)

Brice Dudout found the cipher in the 29 October 2026 sweep ([issue 969](https://github.com/dbourdeau/cyphersolver/issues/969)).
Michael Brackx reconstructed the [Pacheco table](../siguenza1554/key_1554.md) and its Madrid extensions (855). The full identity of the two nomenclators is open. WAINUT's
[3 November test](https://github.com/dbourdeau/cyphersolver/pull/242) was negative. They had the reference
sign names but lacked the Pacheco images. Here the correspondences use the shapes on those images.
The earlier segmentation and scoring could also differ. Credit the Real Biblioteca, Patrimonio Nacional,
and H15Corpus (Lola Pons and Eva Bravo-García) for the sources of the glosses in Brackx's transcriptions.

Craig Vander Galien's contribution used Gemini for the suggested match, OpenAI Codex for transcription,
decoding and checks, and Claude Opus for internal review of signs, Spanish and controls. All these model
checks are internal.

## The system

Spanish syllabary with marked consonant bases, homophonic letters, word signs such as que and no, and a code for su Magd. The full nomenclator is unestablished. Count 52 matched signs in key_m1563.tsv. The 38 entries with more than one letter in the local column include syllables and word codes. The distinct count uses the 16r shapes before matching. No sign is used as a null. No ordered code series can be inferred from these scattered forms.

## Why the match is plausible

The 16r scan was read in four 1280 × 720 px tiles starting at x = 500 and 1780, y = 1130 and 1850.
A supplied the initial correspondences between the two hands. B was set aside for application but was visible during
transcription. There was no public freeze or blind test. References are to physical lines and cipher
ordinals, skipping points, commas, slashes and the clear address.

| Manrique on 16r | Brackx's [H44](../siguenza1554/siblings/rb2251/h44_transcription.md) and [H32](../siguenza1554/siblings/rb2251/h32_transcription.md) | What agrees |
|---|---|---|
| B1.01–03 `∃ ─a ꝸ` | H44f `∃ ─a ꝸ` | Exact sequence under *sería*. It resolves *se ri a* where the script prints *si a re/co*. |
| B1.04–05, 13–14, 22–23 `ꝸ 6` | H32f `ꝸ 6` before the ducal code | All three spell *al*. The written key already gives *a* for this loop. |
| B1.19–21 `∇ q . ιos` | H44g ends `∇ q . ιos` | The ending *o de su Mag.d* matches exactly. The preceding signs differ. |
| B3.05 `R .` | H32e `oʒ R . ∃ꝶ` and H44k `oʒ R . ꝺ̶` | Pointed *pre* in *empresa* and *siempre*. Only the pointed sign repeats. The n is on the other side in Manrique. H32c has unpointed *y*. |

The table's first values already give *traer* at B1.10–12 (`◻ r h`) and *mal prendado* at B3.03–08
(`dꝶ 6 R . oʒ ꞃꝶ ɀ` → *ma l pre n da do*). B2.07–09 `A h c .` matches H44h's *porque* with the
other form of *po* (`A̤`). The open arch in *Masa* also occurs in A4 *cosa* and A6 *escusa*.

The word labels C and M refer to Pacheco gloss evidence and probable reconstructions respectively. They do not give a review grade. Every probable word counts as a hole. *Propósito* would require *pro* and *to*, *servicio*
an unvalued *ci*, *deservidor* a doubtful *vi* and *estaría* a change from *da* to *ta*. The word starting
with the second *es* therefore remains a hole. The last two stretches after B3.08 are omitted from the
interpretation in both languages. All their signs remain in the transcription, decode and tests.

### Word count and checks

The draft has **51 of 105 cipher words** unbracketed (48.6%). This measures the decode only. A gives 33 of 60. B through the first slash gives
18 of 26. The remaining 11 and 8 words are estimates of the minimum spans in continuous writing, all
counted unread. The sign boundaries for these estimates are in `replay.py`. Each bare gap has extent
unknown and counts once. A longer lost stretch would lower the share. The two words of *su Magd.* come
from one code. Clear writing, address and docket are excluded.

* [Brackx's decoder](../siguenza1554/dec1554.py) is unchanged. The `literal` column of `key_m1563.tsv` reproduces it. The `local` column
  applies sibling evidence for this hand, with *se* selected for the H44f sequence. The key's `value`
  column lists all alternatives. The replay checks these local readings and the marked gaps. Its exact
  rate counts alignments, including a probable word when its letters happen to match. The draft count
  excludes every probable word.
* `m1563_controls.py` scores the first values on B, masking tentative signs, supplied examples and the
  service formula. It uses cross-sign letter trigrams from the [Spanish reference](../chauran1662/tests/spanish_reference_corpus.txt)
  ([sources](../chauran1662/tests/spanish_reference_sources.txt)), seed 1563. Of 9,999 type permutations
  preserving length and kind, 38 tie or beat the observed score (add-one p = 0.0039). Preserve vowel
  classes and p = 0.0565 (about 0.057), frequency bands and p = 0.1215 (about 0.12), both and p = 0.2395
  (about 0.24). Only 55 trigrams remain, with eight of fourteen pools fixed under both constraints.
* Whole-text `docs/_validate.py` on Manrique, first printed values throughout, scores 240 of 264 signs,
  leaving 24 gaps. Under es-golden-age the score is −2.262 and the best shuffled refit is −2.151.
  Repeating with the local values gives −2.218 against −2.224, but fitting on the real text reaches
  −2.141. Both results are **underdetermined**. The evidence for the match is the glossed
  sequences and the connected words they help recover.

From the repository root run `python3 targets/manrique1554/replay.py` for hashes, decoder output and
word counts, `python3 targets/manrique1554/m1563_controls.py` for the permutations,
`python3 docs/_replay.py manrique1554 --check` and `python3 docs/_validate.py manrique1554`.
To repeat the second validation, pipe `python3 targets/manrique1554/replay.py --local-pairs` into
`python3 docs/_validate.py manrique1554 --pairs /dev/stdin` on Unix.

## Transcription doubts

Manrique, checked on native 16r tiles and against the literal decode. The sign index retains the initial
shape labels and comparison notes, including tentative mappings. The second pass over B was internal.
There is no parallel Manrique transcription available for collation.

- g, -n-? and 8 (A1.03–05) - read: unresolved, checked: image, decode. The docket cannot select among conflated loop values.
- Ā (A1.08) - read: gra, checked: image, decode. The double-barred shape before n fits the table's gra.
- -c-, -8- and S (A1.10–A2.02, A3.04–08) - read: ne, unknown, d, checked: image, decode. The same stem repeats, without secure ce.
- -r- and -g (A2.10–11) - read: unresolved, checked: image, decode. Bar length does not fix di or vi.
- ◻ . (A2.20, A3.19) - read: tra, checked: image, decode, transcription. The point follows both squares. The e ending remains editorial.
- 8, z, 9 and Ʀ (A2.21–27, compare A4.13) - read: unresolved, checked: image, decode. The descending foot, number and final R allow several divisions.
- -g- and ct (A3.09, A3.12, A4.09, A5.01) - read: unresolved, checked: image, decode. No secure stem for the joined form.
- 8ſ? (A3.21) - read: ca?, checked: image, decode, transcription. The fastening slit crosses the sign.
- C? (A4.01) - read: que, checked: image, decode. The open bowl and point recur at A4.08.
- ∂ſ (A4.07, A6.13, B1.29, B3.24, B4.04) - read: sa, checked: image, decode, transcription. Open arch as in H32e, unlike closed la at A2.09 and B3.16.
- 8², lower-point arrow and short 8 (A4.15–17) - read: unresolved, checked: image, decode. Raised figure, dot and foreshortened loop remain distinct.
- 8·, -c, -n-, o, -g (A5.12–24) - read: uncertain, checked: image, decode. The dot and bars do not establish the vowels.
- tt³, β?, cſ? (A6.07–08, 24) - read: unresolved, checked: image, decode. Dark hook and pale curl have no secure match.
- x³, o, a, ƒ (A7.02–11) - read: unresolved, checked: image, decode. Possible clear ora as at H44c, boundaries uncertain.
- Ṛ, -g, -8 (B1.06, 17–18) - read: uncertain, checked: image, decode, transcription. Point below R and two different bars. The H44g formula settles only the ending.
- tu? s? qp? (B1.24–26) - read: unresolved, checked: image, decode, transcription. One tight group, three provisional units.
- Arrow, -r, 5 and g (B2.01, 04, 11, 20) - read: uncertain, checked: image, decode, transcription. No upper point on the arrow. The second pass saw an f-like form at 11.
- 8, 8?, -c, 8, gſ? (B3.10–17) - read: uncertain, checked: image, decode, transcription. Narrow upright at 11 and pale tail at 17.
- A (B3.26) - read: po, checked: image, decode, transcription. Pale lower point suggests A̤, also po.
- m, -8, p, χ?, e?, aſ? (B3.19, 21, 28–31) - read: unresolved, checked: image, decode, transcription. No match for the first three. Right edge overwritten.
- q?, -n-?, χ?, z, ʔ, -c- (B4.02, 13, 15, 18, 20–21) - read: uncertain, checked: image, decode, transcription. Faint strokes and a clear ascender at the cross.

## Remaining gaps

- Manrique A1.01–05, A2.21–27, A3.09–14 and A4.09–20 - blocker: open-codes. The docket supplies a subject only. No gloss for z 9, ct, the raised figure or the lower-point arrow. Loop forms and the value of the bar remain ambiguous.
- Manrique A1.10–A2.02, A2.10–14, A2.18–20, A3.04–08 and A3.16–19 - blocker: too-short. Crossed 8 recurs in one stem. The putative di and final vowel after the square lack separate confirmation.
- Manrique A3.21 and B3.26, B3.28–31, B4.02, B4.13–16 - blocker: illegible. The slit crosses A3.21. B3 has a pale point and overwritten right edge. Faint strokes and a clear-text ascender obscure B4.
- Manrique A5.01, A5.10–18, A5.21–A6.03, A6.07–09, A6.23–25, A7.01–07 and A7.09–13 - blocker: no-key-material. No aligned gloss for the ambiguous bars and isolated forms tt³, β, cſ, x³ and ƒ. The possible clear ora has uncertain boundaries.
- Manrique B1.06–09, B1.15–19, B2.01–06, B2.11–13, B2.17–22 and B2.24–B3.02 - blocker: too-short. The expected pro, to, vi, ci, di and ta lack secure contrasts. B2.11 could be 5 or an f-like form.
- Manrique B1.24–26 and B3.09–B4.22 - blocker: open-codes. Tight ligature tu s qp, unvalued m, -8, p and χ, and uncertain group boundaries. No key sheet or parallel text settles the continuous passage.

## Escalation

- [x] siblings: compared Manrique with Brackx's H32, H33, H36 and H44, using the Real Biblioteca images and glosses. H44f and H32f resolve sign sequences. No further glossed Manrique copy located.
- [x] clear-pages: all four Campori faces checked. The only cipher is on 16r. The docket on 17v cannot settle exact wording.
- [x] known-keys: no key sheet listed for this Campori item. Bresegno's c. 22 belongs to a different system with superscript vowels. The 855 table was run on all of 16r.
- [x] print: checked editions, catalogue searches and the summaries of Manrique's other January letters in the Calendar of State Papers, Spain XII. The 11 January letter to the Emperor has a reported decipherment. It is a different recipient and the archive images were outside this comparison. See [PRIOR_ART.md](PRIOR_ART.md).
- [x] key-rebuild: compared the hand with the published table and the glossed siblings. The local variants are recorded separately to preserve the Pacheco decoder.
- [x] retry: revisited square endings, bar lengths, the open arch and the B3 edge. Unconfirmed words and all signs after B3.08 remain outside the count of sure words.

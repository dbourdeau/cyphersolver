# Français 3516, ff. 86r–88r and 112r–116v — second reading and translations

December 2026, fauxnatty. This supplements [PR #3255](https://github.com/dbourdeau/cyphersolver/pull/3255), merged on 23 Dec 2026. Brice Dudout first transcribed ff. 87v–88r and 112v–116v (eleven pages). The additions here are English translations of both letters, with the eleven pages also cut out as one file (`translation_ff87v-88r_112v-116v.md`); the transcription of ff. 86r–87r and 112r; a comparison against the 1656 edition as well as the 1875 edition; and a second AI transcription of the eleven overlapping pages, with the list of places where it differs from `../rest/signs.txt` (`differences_from_rest.md`). The complete sign list is retained to make the French text and translations reproducible. Credit for the key and the first reading belongs to George Lasry (`../lasry/`), its previous additions to EscalatorStudios (`../key_additions.md`), and the check of rows 3 and 7 of f. 86r to Craig Vander Galien (issue #2387). Both letters use Lasry's System A.

## Status

Both letters are **read in part**. The period gloss survives between the lines throughout, and both letters appeared in print. AI was used for transcription, comparison and translation: Claude made the transcription, readings, translations and print comparison, and OpenAI Codex checked them. The glyphs and gloss were visible together during the AI image checks. On 22 Dec 2026, the contributor compared four selected glyphs with clear manuscript examples; three shapes were identified and one remained unclear. The rest of the transcription has no human sign check.

| Letter | Strict cipher-word count | Repository reading measure |
|---|---:|---:|
| Villeroy to Jeannin, 15 June 1607 | 737/780 (94.487%) | 0.949 |
| Henri IV to Jeannin, Buzanval and Russy, 8 July 1607 | 1483/1566 (94.700%) | 0.951 |

The initial strict counts were 737/780 (94.5%) and 1489/1566 (95.1%). The AI review reduced them to 736/780 and 1482/1566. The four-sign human comparison restores two words; one word remains doubtful at the gutter and one has a confirmed z where the gloss has u. The four *commun(e)* words still need the alternate value `comm` for `gComma` (primary mechanical value `comme`). A strict word must derive from clear signs with established values using the primary replay. A provisional value, uncertain sign, omitted word or clerk's slip produces a hole. `tools/count.py` uses the word divisions in `words/`, retaining elisions such as *qu'ilz*. The repository measure splits at apostrophes and can group adjacent holes, hence its different share.

On the eleven overlapping pages, `tools/compare_rest.py` finds 22 places where the two sign lists differ, out of 5,184 signs in `../rest/signs.txt` and 5,191 here: 15 places with different signs and 7 signs that only this list has. `differences_from_rest.md` goes through each on the image: six support a change in `../rest/signs.txt`, six show that `../rest/signs.txt` is right or safer, three are in doubt both ways, and the seven extra signs change no word. These are related AI readings of images with a visible gloss, so agreement may mask shared errors. The earlier strict count there was 1660/1751 (94.8%) and the revised strict count after human review 1655/1751 (94.5%). Brice reports 1793/1855 (96.7%) using different word division and permitting some sign values seen only once, whereas this count leaves such words as holes.

## Image and key checks

A further AI pass transcribed 20 randomly sampled cipher rows (419 signs) by shape before consulting the existing transcription. On comparison and AI image recheck, there were no confirmed word-changing sign errors and four unresolved word-changing signs. The contributor then compared these four marks with clear examples (see Human sign comparison below): cFlag and ro were confirmed, eq remains doubtful, and U2 was corrected to nSingle. Nine of twelve focused crop questions supported the proposed shape or segmentation and three remained indeterminate. All listed differences with #3255 were rechecked on the images. Five isolated slashes (193.08, 193.22, 196.11, 198.05, 198.24) and the consecutive cancellation marks at 200.24 are retained in the transcription. The print comparison was checked on the page images for all fourteen sense-changing entries and eight randomly sampled smaller ones, including 1875 p. 63. Nine of these rows already appear in Brice's `../rest/REST.md`.

- Dotted `11..` has four occurrences with two separate upright strokes, including 199.16.2. Three glosses support *roy d'Espagne*. Dotted `ii..` has four occurrences with joined or curved minims and glosses giving *Espagnolz*. This distinction supports the existing separate values, although the gloss at 199.16.2 reads *Espagnolz* despite the `11..` shape.
- `oDash` and `oHook` are graphical variants of y. `76..` has two supporting uses for *ainsi* and one conflict at 193.22.4 (*moiens* in the gloss, already a hole). `gComma` has supporting examples for both *comm-* and *comme*, but the strict replay excludes the four words relying on the alternate value.
- Barred `90^` on f. 116v remains provisional. The shape `yFour` in *trop* may be p or a comma-bearing r. The added values attest to the same available letters and visible gloss, with single attestations marked provisional.
- At issue #2387 row 3 (148.04 here), the cipher gives *du* and the cover name *fruict* with a slip and an uncertain initial sign. At row 7 (148.08), the repeat sign gives *ouuurtement*, retained as a hole for *ouuertement*.

## Human sign comparison (22 Dec 2026)

The contributor compared isolated but unmasked manuscript crops with examples from the same letters; the possible signs and values were labelled. Responses were B, cannot tell, B, B on the four-question sheet. The separate AI twelve-question crop exercise remains a separate record.

| Place | Human judgment | Consequence |
|---|---|---|
| 151.19.21 (f. 87v) | B: cFlag, l | *l'avoir* restored; one additional sure Villeroy word. |
| 193.18.26 (f. 112v) | Cannot tell | `eq?` retained; *desdites* remains a hole. |
| 194.10.24 (f. 113r) | B: ro, r | *restablir* restored; one additional sure Henri word. |
| 197.22.4 (f. 114v) | B: nSingle, z | Decodes *iazrai* (instead of expected *iaurai*); *j'auray* remains a marked hole. The two other nSingle occurrences support z. The new occurrence conflicts with the expected word, so it is not a third supporting value attestation. |

The comparison covers four labelled glyphs. Full human transcription and maintainer reading review remain pending.

## Remaining gaps

There are 43 unresolved cipher words in Villeroy and 83 in Henri IV. `holes.tsv` records each word, the mechanical reading and its reason. Uppercase/lowercase and spelling do not affect the count. In the transcription, `?` marks a doubtful sign and `[?]` an unreadable one. Places are `view.row.sign`, counting all row tokens.

- **Illegible or disputed signs.** Existing doubts at 148.10.4 (p or de), 149.02.27 (edge fragment), 149.17.8 (paper patch), 151.21.14 (plain c or f), 193.05.25, 193.07.24, 193.11.26 and 193.13.27 (gutter/edge), 193.19.25 (possible stray dot), and 196.22.15 (blot). Focused crop questions 7, 10 and 11 remained indeterminate. The new sample doubt at 193.18.26 remains open after human comparison. The two restored words and the corrected nSingle at 197.22.4 are documented above. Overlap disputes at 195.22.1, 197.14.22 and 199.22.18 concern words already excluded or kept as holes. The cancelled 197.08.14 is also doubtful. A clearer source image or a person's assessment is needed.
- **Open codes.** Single-attestation values and unidentified signs remain holes, including 5^, plain c, unbarred 84 and 54, 68.., and barred 90. Another letter using System A could test the provisional values and the `gComma` alternate sense without relying on the gloss of these two letters.
- **Clerk's slips or omitted words.** The signs sometimes give a different word or leave one out, such as *reuolution* for *resolution*, *agent* for *argent*, *de* for *et*, and omitted *a* at 152.04. Such holes preserve the source wording. The two printed monetary amounts and the likely omitted *quatre millions* are discussed in `print_differences.md`.

## Files and replay

- `signs.txt` is the final transcription of the 15 views (148–152 for Villeroy and 192–201 for Henri IV). `SIGN_GUIDE.md` describes the labels.
- `key_chart.tsv` and `key_added.tsv` give the key, with `attestations.tsv` listing the occurrences of the additional values, including doubtful and conflicting uses.
- `decryption.txt` contains the direct key replay. `reading_villeroy.md` and `reading_henri.md` are the French texts with holes. `translation_villeroy.md` and `translation_henri.md` preserve those gaps in English and carry the page marks of the French. `translation_ff87v-88r_112v-116v.md` is the English of the eleven pages of `../rest/` in one file, cut from those two by `tools/pages_translation.py`; it also lists the five places where the two French readings differ in sense. `differences_from_rest.md` lists the sign differences from `../rest/signs.txt`. `print_differences.md` documents variants and `cover_names.md` gives the Villeroy cover names.
- `words/` gives the word and sign correspondences (`0?` records the unresolved boundary mark at 193.19.25, with no word assigned), and `text/` preserves the source reading inputs. These files are required for the gloss-aligned reading replay.

From this directory, run `python3 tools/decode.py key_chart.tsv,key_added.tsv signs.txt` to reproduce the direct decryption, `python3 tools/count.py` to rebuild the holes and word status, `python3 tools/attest.py` to rebuild the attestations, and `python3 tools/build_reading.py villeroy` and `python3 tools/build_reading.py henri` to rebuild the marked French readings. `python3 tools/recount.py` provides a separate implementation of the strict count. `python3 tools/compare_rest.py` lists the sign differences from `../rest/signs.txt`, and `python3 tools/pages_translation.py > translation_ff87v-88r_112v-116v.md` cuts the eleven-page translation again. The original working passes and manuscript images are omitted.

## Sources and conditions

BnF, Département des manuscrits, Français 3516, ff. 86r–88r and 112r–116v, [Gallica manuscript](https://gallica.bnf.fr/ark:/12148/btv1b9059630p) (views 148–152 and 192–201). Source: gallica.bnf.fr / BnF. The images were accessed for non-profit historical research. BnF describes conditions for AI research use on its [AI services page](https://www.bnf.fr/fr/loffre-de-services-de-la-bnf-pour-les-acteurs-de-lintelligence-artificielle-ia). No scans or crops are included. Printed sources are the [1656 *Negotiations*](https://books.google.com/books?id=yahDAAAAcAAJ), pp. 71–72 and 93–96, and the [1875 edition](https://archive.org/details/negociationsdiplomatiquesetpoli), pp. 63–65 and 86–88. The 1819 edition was not separately checked here.

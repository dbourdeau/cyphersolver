# Held-out test H3, Monterrey's Brussels cipher of 1674 (targets/monterrey1674): written before key v3 is built

Written 3 Dec 2026 about 08:20 UTC by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only; nothing posted. Follows H1 and H2 (targets/monterrey1674/verification, PROTOCOL_v1/v2), which are burnt.

## What will be tested
`key_v3.tsv`, to be built after this protocol is stamped: the monterrey1674 alignment (`scripts/em_align.py` of the target, LMAX 10, seeded with `key_build/seed_v2.json`) run on every translated letter of the volume except the held-out:
- 30 Mar 1674 (both copies settled) against the Duke's decipherment; 8 Apr 1674 against its clear copy; 27 Sep 1674 (the H2 held-out, settled as frozen) against its clear (all as in the target on main);
- and the four translated letters not yet aligned: 2 Apr 1674 (the letter "He visto lo que V.E. me dice en su carta de 31", ff. 304-305, images 307 R-308 L) and the September letters on images 288-303 (two copies of a 7 Sep letter, a 1 Sep letter and a 6 Sep letter, by the Inventario and the dates seen on the pages), each against its translation in the volume. Extents and pairings are fixed by the readers from the clear words and dates before alignment; a letter whose translation cannot be found on the held images is left out of training and said so.
- Cipher of each new letter: two blind AI readers; their disputes settled **on the image by a third AI agent who has not seen any key, decode or reading**; names unified to the target's sign chart. Translations: two readers.
- Each code's value is its majority Viterbi segment. No other text is used.

## Held-out passage (fixed now)
**Monterrey to Villahermosa, Brussels, 2 April 1674, the second letter of that day** ("Poco se me ofrece que decir en respuesta de su carta ...", cipher on f. 335r-v, images 338 R and 339 L; the Inventario's no. "2 Apr, f. 333"), against its translation on f. 333 (image 336 R, possibly running to image 337). What has been seen of it: contact sheets at about 430 px per spread (images 336-340), a strip of the date and opening clear lines of image 338 R (to identify the letter), and the folio numbers. No group was transcribed; the translation was not read.

Steps after key v3 is frozen and stamped:
1. The two readers transcribe the held-out cipher, cropping only images 338 R and 339 L (and the next page if the cipher runs on) until their cipher file is locked; then the translation.
2. Disputes settled on the image by the key-blind settler; the pivot is the reading with fewer doubt marks; undecided places keep the pivot.
3. `prep_tokens.py` and `prep_reference.py` of the target (unchanged) make `holdout_v3.txt` and `reference_v3.txt`; freeze with `tools/holdout/freeze.py`; FreeTSA stamp of the manifest; one run of `tools/holdout/measure.py PROTOCOL_v3.json`.

If the translation on image 336 is not the translation of the f. 335 cipher, H3 is reported as not run; no other passage will be substituted after any held-out text has been read.

## Metric and pass rule (fixed now; as H1 and H2)
Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**; seed 16740402. The score against the README's 0.85 is reported too, with held-out groups, groups in key v3, nulls and codes not in key v3. A fail is reported first and kept; key v2 (passed H2) would then remain the tested key and the bare letters would be re-read with v3 only as an untested draft.

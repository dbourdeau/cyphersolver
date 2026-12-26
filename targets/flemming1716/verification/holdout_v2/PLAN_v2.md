# flemming1716: held-out test of key v2, plan written before any new letter is transcribed (26 Dec 2026)

Written by the keys_in_hand session (Claude Opus 5.5) on 26 Dec 2026, before any group of the passage below was
transcribed or decoded by this session, and frozen with key v2 in `PRE_MANIFEST_v2.sha256` (FreeTSA RFC 3161 stamp of
the manifest's SHA-256). Key v2 is used exactly as it stands on upstream main (commit 9928b27fd0f7,
`targets/flemming1716/key/key_v2.tsv`); it is not changed before the measurement.

## Why
Key v2 (19 Dec 2026) added x, y, z, 127-130, the null rule for 500 and above, and seven codes, from the very papers it
reads. No held-out test covers it (profile gap). This test measures it once on a letter nobody has transcribed.

## The held-out passage (chosen now, by frames only)
All cipher runs of the copy of the letter of "Monsr 170", dated 10 Sept 1716 (heading "Copie d'une lettre de Monsr 170
datée à [cipher] le 10. Sept. 1716"), HStA Dresden 10026 Geheimes Kabinett Loc. 00695/04, files 0109R, 0110L, 0110R and
0111L (pp. 84-86), including the cipher place name in the heading. It is the longest French cipher letter of
files 0103-0142 and has no decipherment beside or above the cipher (seen on the contact sheet; a few groups are
underlined in the copy, and one interlinear clear word "mesemelera" corrects the clear text). Chosen because it is
the first and longest bare letter of the September series. If the frames turn out to hold two letters, the
passage is the part under the 10 Sept heading only, and that decision is written down before decoding.

## Procedure
1. Two blind transcriptions of the passage from the frames (`sources/raw/manteuffel1716_r2/695-04/`), by two AI
   agents that see neither each other's work nor any key or decryption.
2. Every difference, and every group either marks doubtful, settled on the image by a third reader before any
   decoding; unsettled groups are written `?` (illegible) in the held-out file.
3. The settled groups, in order, with `|` at every clear passage, become `holdout_v2.txt`. A `PROTOCOL_v2.json`
   with exactly the measure below, the holdout, this key and this lexicon are frozen in `MANIFEST_v2.sha256`,
   stamped by FreeTSA, and only then measured once with `tools/holdout/measure.py`.

## Measure and pass mark (fixed now)
- Metric `lex` of `tools/holdout/measure.py`: share of decoded letters covered by lexicon words of at least 4 letters
  spanning at least 2 groups (`min_word` 4, `min_groups` 2).
- Key: `key_v2_holdout.tsv`, made from key v2 by `../mk_holdout_key.py` (letters and nulls; null range expanded;
  name codes left out, so they break a run in the real key and in the controls alike).
- Lexicon: `lexicon_fr_v2.txt`, every word of `lang/lexicons/fr.json.gz` (the repository's French lexicon,
  43,518 forms, independent of our readings).
- Controls: 200 keys with the values of the codes that occur in the passage shuffled among them, seed 1716.
- **Pass: score >= 0.65 and score >= best control + 0.30.**
- Calibration, made on training data only (the eight settled transcriptions already read with key v2,
  `../calibrate.py`): real 0.697-0.842, best of 200 controls 0.106-0.265. The threshold is set below the lowest
  training score because the passage has not been seen.
- The result is reported whatever it is. A miss is a miss; a corrected key would need a new passage.

## Counting the readings (separate from the test)
The reading of each new letter is counted strictly with `targets/flemming1716/scripts/count.py` and the repository's
measure: a word counts only if key v2 gives every letter; a supplied or corrected letter, an unvalued code or a
doubtful group is a hole. Letters with a period decipherment beside them are counted on the key alone.

# aubeterre1584 — d'Aubeterre, letter of 3 May [1584], BnF fr. 15568 ff. 68v-70r (catalogue 11373)

**Read in part (about 71% of words by sense, 64% strict). Not validated: the single held-out test did not reach its margin.**

## Credit

The key is **Satoshi Tomokiyo's reconstruction "Aubeterre's Cipher"** (Cryptiana, *French ciphers during the reigns of
Charles IX and Henry III*, https://cryptiana.web.fc2.com/code/henryiii.htm), rebuilt by him from the interlined
letter BnF fr. 15567 f. 71. Tomokiyo also identified this letter ("fr. 15568 f. 68v: uses Aubeterre's Cipher"); he
prints no reading of it. This folder applies his table, adds five values (key.tsv, source "DEV"), and reads part of the
letter. Images: Source gallica.bnf.fr / BnF.

## Document

- Letter of d'Aubeterre (signature on f. 70r, endorsement "d'Aubeterre ce 3 may"), begun on f. 68r in clear (thanks
  for a pension, a Huguenot condemned to be beheaded). Cipher: f. 68v ll. 4-18 (after "il faict son bouclier et",
  with clear words "à l'aventure", "à quoy", "m'au seroit", "auparavant") and f. 70r ll. 1-5 (after "honnorés moy tant
  monsieur :"). f. 69r is clear text in another layout.
- A period hand glossed about 20 signs in letters on f. 68v ll. 15-17. Nothing else is deciphered on the leaves.
- Prior art (21 Dec 2026): catalogue 11373 and PR #2917 (no decipherment), Tomokiyo (table, no reading), gh search
  of PRs and issues for "aubeterre", "11373", "15568" (only the Matignon and Hautefort targets, other folios); no
  DECODE record (catalogue vetting). Not read elsewhere as far as found.

## Method and test

1. PREREG (local, sha256 db999d9d..., RFC 3161 freetsa 2026-12-21 00:14:27 Z), written before any transcription:
   held-out passage = every cipher sign of f. 70r; development = f. 68v.
2. f. 68v transcribed by shape (LABELS.md) and decoded with Tomokiyo's table; five values added from it (HS = a and
   9S = f from the glosses, 7 = c from "Sainct", 9 = y from "moyen", BAR = null).
3. f. 70r transcribed by shape and frozen without decoding. key_v1, holdout_v1, lexicon_v1 and PROTOCOL_v1 frozen
   (MANIFEST_v1.sha256 7f5ba7fa..., RFC 3161 freetsa 00:24:24 Z), then measured once (verification/RESULT_v1.json):
   **lex 0.9265; 200 shuffled keys: best 0.9265, p95 0.8824, mean 0.7925; z = 2.33 -> NOT VALIDATED.**
4. Deviation and lesson: the protocol allowed two-letter words (min_word 2) in a large early-French word list; shuffled
   keys then cover 79% of the letters on average, so the margin of 0.30 was out of reach whatever the key. The run is
   reported as failed; the passage is burnt. A future test should use min_word 4 or a group/char metric against a
   plaintext (fr. 15566 f. 74, deciphered, is the natural reference).
5. After the run, f. 70r decodes to French nobody had seen before ("de me randre esclaircy de sa voulonté ... je ne
   vouldrois ... à luy desplût"), and the two values added on f. 68v only (7 = c, 9 = y) give "esclaircy" there.
   That is a sense check, not a measurement.

## Reading

See texts/reading.md (French, marks {probable}, [?] unresolved; English sense). Counts: 49 sure, 6 probable
({Prince}, {ville}, {volontiers}, {faillir}, {randre}, {voulonté}), 0 restored, about 22 unresolved, of about 77 words.

## Transcription doubts

- One pass only, no blind second transcription. Doubtful shapes, to put on a plate: 9 vs 9S vs Tomokiyo's b/g
  (f. 68v ll. 7, 8, 17; f. 70r l. 2); ∂ (DL, l) vs δ (DO, o) on f. 68v l. 13 and f. 70r ll. 2-3; X8 (f. 68v l. 11,
  f. 70r l. 4); the blot after "mon" (f. 68v l. 4); "1" glossed i in "faillir" (f. 68v l. 17); small "a" (f. 70r l. 3)
  vs OS; 4 written like A (f. 70r l. 5). Checks done: enlarged crops of each, decoded text; no independent
  transcription exists.

## Remaining gaps

- f. 68v l. 18 (about 15 signs): open-codes — no French with the key.
- Signs 7z, X8, UU, c, M, a, EQ: open-codes — one or two occurrences each.
- f. 68v ll. 15-17 around the glosses and the struck-out signs of l. 16: workable — second transcription needed.
- Sign XX (barred X): workable — sense wants l/ol.

## Escalation

- [x] Published key applied (Tomokiyo).
- [x] Period glosses used (f. 68v ll. 15-17).
- [x] One pre-registered held-out test (failed at the margin, see above).
- [ ] Sister letter fr. 15566 f. 74 (deciphered, same cipher per Tomokiyo): not yet used; it can fix 7z/X8/M and
      give a plaintext reference for a v2 test.
- [ ] Tomokiyo's source letter fr. 15567 ff. 71-72: not re-read here.
- [ ] Second blind transcription of the doubtful signs (plate listed above).

# aubeterre1584 — d'Aubeterre, letter of 5 May 1584, BnF fr. 15568 ff. 68v-70r (catalogue 11373)

**Decoded, not read. The letter was deciphered at the time: f. 69r of the same volume is the decipherment of the cipher
of f. 68v and f. 70r (found on 21 Dec 2026; the first version of this folder had taken f. 69r for clear text).
Two pre-registered held-out tests, neither validated (v2: score 0.612 against best shuffled key 0.330, z 7.96).**

Class: "not read" stays (checked 21 Dec 2026). "Already solved" was considered because of f. 69r, but the reading check
(`docs/_texts.py`) keeps a target whose every text is "decoded, not read" under "not read".

## Update of 21 Dec 2026 (second session)

1. **Decipherment of the time on f. 69r.** It runs "De Monsieur le prince de Condé, et ne part d'auprès de luy, ou je
   pourrois a l'advanture bien trouver moyen de l'attraper. Mais non pas sans me randre le plus fort dans la ville de
   St Jehan ... Mais je doubte que le Roy le trouvast bon / honnorés moy tant Monsieur de me randre esclarcy de
   sa volunté, car pour mourir je ne voudrois f[air]e chose qui luy desplust." (texts/contemporary_f69r.txt; aligned line by
   line with our decode in texts/reading.md). The earlier "not deciphered elsewhere" and "f. 69r is clear text" were
   wrong: corrected in profile.json (prior_solution: in archive).
2. **Signs settled from it** (key.tsv, source "f. 69r", added after both tests, never measured): large open 9 (G9) = b
   ("bien"), c = n, UU = pou ("pourrois"), M = le, X8 = ville, XX = l ("volontiers", "volonté"), 7z = prince
   ("prince de C[ondé]"). Still open: B8 (blot in "chose", f. 70r), 7zE and EQ (closing f. 70r, no counterpart), a and
   the sign before it ("car pour"), a 4-shape standing for "Mais" (f. 68v ll. 8 and 17), f in "bon" (l. 18). l. 18 is
   "que le Roy le trouvast bon".
3. **Held-out test v2** on the sister letter BnF fr. 15566 f. 74v (Gallica btv1b9063929g, view 86; deciphered
   interlinearly at the time, same cipher per Tomokiyo). Plan written and stamped before any of its cipher was
   transcribed (local PREREG-B, freetsa 00:43:34 Z). Shapes transcribed blind by **Claude Fable 5.2 through the API**
   (strips with the period glosses masked, LABELS.md only, no key); reference = the period glosses, read by Claude Opus
   5.5 before decoding; key_v1 unchanged. Manifest 2860ec40... stamped (freetsa 00:54:02 Z), one run:
   **char 0.612; 200 shuffled keys best 0.330, mean 0.205; z 7.96; 0/200 at or above -> NOT VALIDATED (bar 0.85).**
   The key is far from random on a letter it was not built from, but the pre-set bar was not met: one long glossed
   group could not be read in the reference, a barred x stands for "roy" (a code missing from key_v1), and about a
   third of the shapes were given at medium or low confidence. texts/f74v_sister.md shows the decode next to the glosses.
4. **Second transcription of f. 68v/70r** by Claude Fable 5.2 (same run, shapes only): it agrees with the first on
   most signs; it reads the large 9 of l. 7 apart from the small 9 (hence G9), sees on l. 18 two barred x's where the
   first read TZ (the "Roy" of f. 69r, as on f. 74v), and differs on f. 70r l. 3 (4S a / TZ a before "mourir").
   Its table (shapes only) is texts/transcription_fable.tsv.

## Corrections of 21 Dec 2026 (issues #2978 and #2979)

Two readers reported the decipherment of f. 69r on the day this folder was merged: alis-wq (#2978) and shimakaze-maker
(#2979). Neither mentions this folder. Both came after PR #2925 (opened 00:30 UTC; the issues are from 14:47 UTC). Checked on the
Gallica images (views 76-78) in the review of the issues by an AI agent, not a person:

- The letter is of **5 May**, not 3 May, and the docket on f. 70v gives the year 1584 (#2979).
- The address on f. 70v is to Monsieur de Villeroy, secretary of state (#2979).
- f. 69r is the folio of the decipherment. #2978 calls the two pages of view 76 ff. 69v and 70r; the number on the leaf is 69.
- f. 69r ll. 5-6 read "en debvoir de parvenir / et m'an serois presque asseuré de n'y faillir" (we had "sy debvois je
  parvenir / de m'au seroi(?) ... le ny faillir"). Our decode of f. 68v ll. 13-14, "ande / ueir deparuenir", fits "en de[b]voir
  de parvenir". L. 10 has "voudrois f[air]e chose"; the cipher of f. 70r l. 4 has no sign for "faire".

#2979 also lists a 74-entry key and a transcription of 292 signs, held as attachments and not compared here.

## Credit (unchanged, plus the secretary of f. 69r)


The key is **Satoshi Tomokiyo's reconstruction "Aubeterre's Cipher"** (Cryptiana, *French ciphers during the reigns of
Charles IX and Henry III*, https://cryptiana.web.fc2.com/code/henryiii.htm), rebuilt by him from the interlined
letter BnF fr. 15567 f. 71. Tomokiyo also identified this letter ("fr. 15568 f. 68v: uses Aubeterre's Cipher"); he
prints no reading of it. This folder applies his table, adds five values (key.tsv, source "DEV"), and reads part of the
letter. Images: Source gallica.bnf.fr / BnF.

## Document

- Letter of d'Aubeterre (signature on f. 70r, note at the foot of f. 70r "d'Aubeterre ce 5 may"; docket on f. 70v "Mr Daubeterre / du(?) 5e May / 1584"; address on f. 70v to Monsieur de Villeroy, secretary of state), begun on f. 68r in clear (thanks
  for a pension, a Huguenot condemned to be beheaded). Cipher: f. 68v ll. 4-18 (after "il faict son bouclier et",
  with clear words "à l'aventure", "à quoy", "m'au seroit", "auparavant") and f. 70r ll. 1-5 (after "honnorés moy tant
  monsieur :"). f. 69r is the decipherment of the time of all this cipher, in a secretary hand (see the update above).
- A period hand also glossed about 20 signs in letters on f. 68v ll. 15-17.
- Prior art (21 Dec 2026): catalogue 11373 and PR #2917 (no decipherment), Tomokiyo (table, no reading), gh search
  of PRs and issues for "aubeterre", "11373", "15568" (only the Matignon and Hautefort targets, other folios); no
  DECODE record (catalogue vetting). The only decipherment found is the one of the time on f. 69r; no modern reading of
  this letter was found (not a guarantee that none exists).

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
5. After the run, f. 70r decoded to French that we had not seen before ("de me randre esclaircy de sa voulonté ... je ne
   vouldrois ... à luy desplût"), and the two values added on f. 68v only (7 = c, 9 = y) gave "esclaircy" there. That
   was a sense check, not a measurement. The same day f. 69r showed that the passage was already known: it reads "de me
   randre esclarcy de sa volunté ... je ne voudrois f[air]e chose qui luy desplust".

## Reading

See texts/reading.md: the decode aligned line by line with the decipherment of the time (f. 69r), plus an English
sense. The counts of the first version (49 sure, 6 probable, 22 unresolved of about 77 words, "read in part") were made
by sense before f. 69r was found and are withdrawn: with the contemporary text at hand they no longer measure a
reading. The state is "decoded, not read" (profile.json); the count of signs still without a value is under Remaining
gaps.

## Transcription doubts

- Two passes: the first by Claude Opus 5.5 (texts/transcription.txt), the second independent by Claude Fable 5.2 through
  the API (texts/transcription_fable.tsv, shapes only, no key). They agree on most signs; the open points are the
  ones in the update above (large vs small 9; f. 68v l. 18; f. 70r l. 3). Other doubtful shapes: ∂ (DL, l) vs δ (DO,
  o) on f. 68v l. 13 and f. 70r ll. 2-3; X8 (f. 68v l. 11, f. 70r l. 4; Fable also reads the blot of f. 68v l. 4 as X8);
  "1" glossed i in "faillir" (f. 68v l. 17); 4 written like A (f. 70r l. 5). No third pass was made.

## Remaining gaps

- f. 68v l. 18 ("que le Roy le trouvast bon" on f. 69r): the two transcriptions differ on most of its signs (Fable sees
  barred x's where the first pass read TZ, and an f); values for it are not settled.
- Signs B8, 7zE, EQ, a (and the sign before it, "car pour"), the 4 standing for "Mais", f in "bon": one or two
  occurrences each; f. 69r gives the words, not the signs. (7z, X8, UU, c, M and XX are settled from f. 69r, never
  measured.)
- f. 68v ll. 13-16 around the glosses and the struck-out signs of l. 16: the two transcriptions differ and f. 69r is
  hard to read there.
- f. 70r l. 3 (4S a vs TZ a before "mourir"): second look at the image.

## Escalation

- [x] Published key applied (Tomokiyo).
- [x] Period glosses used (f. 68v ll. 15-17).
- [x] Pre-registered held-out tests (v1 and v2, neither validated, see above).
- [x] Sister letter fr. 15566 f. 74v used (test v2).
- [x] Second blind transcription of f. 68v / f. 70r (Fable 5.2, texts/transcription_fable.tsv).
- [x] Decipherment of the time (f. 69r) found, transcribed and aligned.
- [ ] Tomokiyo's source letter fr. 15567 ff. 71-72: not re-read here.
- [ ] A reader other than the author to read the decode against f. 69r (reading_review is left to the reviewer).

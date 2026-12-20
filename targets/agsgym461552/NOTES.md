# agsgym461552: AGS Guerra y Marina leg. 46 (PARES 4783054), Genoa and Piedmont, May 1552

Status: in progress. **Partial strict readings, below the 95% bar, with a key validated by a pre-registered, timestamped test.** Class: not read (decoded, not read) for each of the three letters; method: read after matching with key from external sources (the Imperial Cipher of 1544-1554, key K5 of `targets/figueroa1534`, applied unchanged). Sure words: 184-186 **58.5%** (317 of 542), 195-196 **69.2%** (283 of 409), 206-209 **44.4%** (252 of 568); with probable words 81%, 82%, 78%; overall sure 56.1% (852 of 1519). Two letters already have their contemporary decipherment; only 206-209 has none. No `reading_review` is recorded and none is claimed. This is below the repository's "read in part, open avenues" tier (80% strict overall, no document under 60%), so it is not claimed as read in part.

Credit: the Archivo General de Simancas (images on PARES, **not in this folder**: study only, no licence to pass on; text transcriptions with the shelfmark only); Tomokiyo and Bertomeu Masia for the published key of the Imperial Cipher; the clerks who wrote the contemporary decipherments and glosses. Transcriptions, test and readings: Brice Dudout with Claude agents.

## The bundle

AGS, Guerra y Marina leg. 46 (PARES 4783054, 393 images, catalogued 1551-1553; the enciphered letters are of **1552**). Only these pages are enciphered (all 393 images swept): images 140-141 (Figueroa, April 1552, marginal glosses of the time), 184-186 (Figueroa to Prince Philip, Genoa, 17 May 1552; decipherment of the time on images 190-193), 194-196 (Figueroa, 21 May 1552; decipherment of the time on images 200-203), 206-209 (copy in Italian of a letter of Ferrante Gonzaga, governor of Milan, to Charles V, Cervere, about 16 May 1552; no decipherment found).

## The system and the key

The Imperial Cipher of 1544-1554 in the hand of Figueroa's secretariat at Genoa: letters, syllables and code signs, with nulls. Key `K5.tsv` (SHA-256 `7c65d7011111ac0161e9847868b53a85b81fd539c2e02e9ede9c3c61453e0657`) is K4 of `targets/figueroa1534` plus 8 candidate shape labels (the file is identical to `targets/figueroa1534/validation/img04/K5.tsv`); **no value was added or changed for this bundle.** The Italian copy is by another hand with signs outside the key (for example c-diaeresis-o = di, 56 times; a ligature = che, 29 times); these are post-validation observations, not in K5.

## How it was done

1. Transcription: two independent blind passes (Claude agents) per image on crops with shape labels, then an arbitration on the image by a third agent (`transcriptions/T*_ARB.txt`, hashes in `T-ARB.sha256`). Agreement of the passes before arbitration: 184 71%, 185 75%, 186 63%, 195 84%, 196 74%, 206 59%, 207 52%, 208 43%, 209 39% (the Italian copy has the worst agreement).
2. Training before the plan: K5 on the marginal glosses of images 140 and 141 (single blind pass): 0.746 and 0.789 against best intra-class witnesses 0.493 and 0.500.
3. **Pre-registered test**: `prereg/PREREG-GYM46.md` (`06ea0e82...`), RFC 3161 token `PREREG-GYM46.md.tsr` (freetsa.org, **2026-12-03 23:03:44 GMT**, request `.tsq`), before any decoding of images 195-196. Held out: 195 and 196 (1022 tokens); reference: the contemporary decipherment of images 200-203 (`REF_200-203.txt`, `276cde90...`), transcribed by a fourth agent that opened only images 190-193 and 200-203. The orchestrator saw the two held-out images only as thumbnails.
4. One measure (4 Dec 2026, 00:03:47 CET, `prereg/MESURE-GYM46.txt`): LCS character precision **0.858**; intra-class shuffled keys (200, seed 744) median 0.514, best **0.536** (gap **+0.322**); whole-key shuffles best 0.521; 5.0% of tokens off the key. Criterion (>= 0.85, >= best + 0.30, off-key <= 20%) met. Images 195-196 are spent for this key.
5. Strict readings (`reading/FICHE-*.md`, French working files; sure / {probable} / [supplied] / unread, Daniel's rule), written from the decodes before the contemporary decipherments were opened; the collations (`COLLATION-184-186.md`, `COLLATION-195-196.md`) then compare the sure words: 295 of 317 (93.1%) and 271 of 283 (95.8%) confirmed.

## Contents (summary)

184-186: the Pope has returned the forts to the French by lifting the siege of Parma; the cardinal of Ferrara raises men; Ferrante has taken Bra and Saluzzo and Figueroa warns of the danger to Parma and Mirandola; finances (28,000 escudos at Barcelona, 50,000 by exchange, 17,000 ducats for the galleys of Juan de Mendoza). 195-196: calm in Germany and Piedmont; French galleys careening, Salah Rais at Algiers with 12 galleys (a junction of about 60 sail possible); honouring of bills of exchange; rigging money for 8 galleys. 206-209: the French at Carmagnola, Gonzaga at Cervere then Fossano; no money, the garrison soldiers unpaid for five months, refusing service; he asks for a decision and remedies at once.

## Reservations

- Models only: transcribers, decoders and readers are Claude agents; no human second reader. The sure-word counts depend on a strict rule and on shape confusions of the hand at about 1100 px (dots 1/2, 7/y, 8/u-with-dot, numbers in Arabic figures: for example "290/60/26/14" of images 185-186 are 28/50/28/17).
- The reference is an excerpt of a contemporary decipherment that may summarise or rephrase; the LCS metric is sensitive to this.
- Post-validation observations (6-o = al, h series, c-diaeresis-o = di, ...) were **not** integrated in K5.
- The readings of 184-186 and 195-196 are "existing": the contemporary text is the reference; ours confirms it at 93-96% of sure words. Only 206-209 is new text, at 44.4% sure.
- The clear line of image 184 L22 should read "la Mirandula", not "el almirante della" (frozen transcription not modified).
- The RFC 3161 token was not verified here (needs the freetsa CA certificate, not included). Not searched site by site: Cryptiana, Lasry/Biermann, Schmeh blog, Tomokiyo's page for these images.

## Replay

`python3 -I replay_gym46.py` (standard library) checks the five frozen hashes of `prereg/PREREG-GYM46.sha256`, then runs the frozen `prereg/score_atlas.py` (200 intra-class and whole-key witnesses, pure Python, about 2.5 minutes) and prints score 0.858 and best witnesses 0.536 / 0.521. `--hashes-only` skips the run. It replays the measure of 4 Dec 2026; it is not a new one. On Windows run it with `python -I -X utf8` (the wrapper fails after the hashes on subprocess decoding otherwise).

## Files

`K5.tsv`; `transcriptions/` (9 arbitrated files and their hashes); `decodes/` (K5 decodes); `ref/` (the contemporary decipherments of images 190-193 and 200-203, transcribed); `reading/` (3 fiches with hashes, 2 collations, `count_fiche.py`; French); `prereg/` (plan, token, request, hashes, held-out transcription, reference, scoring script, measure, K5 copy); `replay_gym46.py`; `profile.json`; `SHA256SUMS`. Text only; no image and nothing derived from an image.

## Remaining gaps

- images 206-209 (Gonzaga's Italian copy), 44% of words sure - blocker: workable; the key is not yet extended to the signs peculiar to this hand (c-diaeresis-o = di, the che ligature), with a new held-out part; the print search for Gonzaga's letter of May 1552 is not done.
- images 206-209, signs whose dots and bars cannot be separated at PARES resolution - blocker: illegible; high-resolution AGS images would help most.
- images 184-186 and 195-196, 58.5% and 69.2% sure - blocker: illegible; same limit; their text is given by the contemporary decipherments.
- images 140-141 only used for training; no other enciphered page in the bundle - blocker: not-attempted.

## Escalation

- [x] siblings - the whole bundle (393 images) swept: no other enciphered page.
- [x] clear-pages - the contemporary decipherments on images 190-193 and 200-203 found and used as references.
- [x] known-keys - K5 (Imperial Cipher) tested; no other key of this series applies.
- [ ] print - no printed edition searched; Cryptiana, Lasry/Biermann and the Schmeh blog not searched site by site.
- [ ] key-rebuild - K5 not extended; post-validation observations noted only.
- [n/a] retry - the key was not re-fitted after the single measure, by protocol.

## Next

Obtain high-resolution AGS images of 206-209; extend the key from the observed signs of the Italian copy with a new held-out part; a second reader for the points listed at the end of each fiche; check printed editions of Gonzaga's letter of May 1552.

Prepared with Claude agents.

# Nils Lillieroot (The Hague) to Charles XI, December 1694: a bilingual syllabary-and-nomenclator on Queen Christina's pawned jewels (Riksarkivet K 99, A0073503)

Status: in progress

Stockholm, Riksarkivet, Svenska drottningars arkivaliesamlingar, SE/RA/710003/02/004/g/K 99 (image series A0073503; manifest
`https://lbiiif.riksarkivet.se/arkis!A0073503/manifest`, which answers without a login), images 00322L, 00322R, 00323L, 00323R
and 00324 (context: a clear receipt of 10/20 Sept 1695 at image 00347, signed Ridderhielm, Fleming and Horn). Envoy Nils Lillieroot
at The Hague to Charles XI: an inventory of 21 jewels (Dutch, items 1-21) on 322-324 and a Swedish dispatch on 323R about the
redemption of the jewels pawned in 1676 and the sealing of the packages. Not in the repository's catalogue, leads, targets or
sweep notes (grep for A0073503 and the shelfmark, 7 Dec 2026): a new find; a lead or catalogue entry is owed (see below). No
images are published here; link the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1376, 6 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24899813, CC BY 4.0) holding his key table, adjudicated transcription, decode of 323R, locked plan, figures and
solver. Files as downloaded on 7 Dec 2026 are in `contributor_kvant/` (the SHA-256 list is the one that came with the deposit and
also names the PDF report and the solver script, neither kept here; the solver was not run).

## What the contributor reports (his figures, not re-run)

Two readers, five pages, 1,252 tokens (A-B 0.9954, 7 adjudicated differences). Table of 208 rows (10 nulls 1-9, 15, 25; 38 letters, 122 syllables or short words, 38 Swedish word codes): 160 active
letter, syllable and short word values below 560 built from the Dutch items alone, nearly alphabetical (95.7% monotone under
400, 20 homophone groups); 38 Swedish word codes 596-2016 on 323R, alphabetical (98.2%). Held-out leaf 324: ratio 0.9463 against a
null maximum 0.3752; 183 of 196 groups seen in training, 178 exact. Dutch-to-Swedish transfer on 323R: 138 of 187 small groups
covered, ratio 0.5432 against a null maximum 0.2276.

## Checked here (own code, `replay/replay_heldout.py`, output `replay/replay_heldout.out`)

- Counts: 1,252 tokens over 27, 26, 22, 23 and 19 lines; 242 distinct groups in the transcription.
- The `tolkning` column of his transcription gives one unit (letter, syllable or short word) per cipher group on every Dutch line.
  These are written on the page by the writer himself over the groups (image 00322, line 1: `111 262 335 76 221 66 213 1 76 82
  293 64 234 28` over `Ee r st e li c k - E en Ro bij n Ba`; compared with the image here, it agrees). So the Dutch plaintext is
  on the page, interlinear, and the held-out test is a test of the table against the writer's own reading.
- Held-out test rebuilt from his transcription alone: a table of 161 groups taken from 322L, 322R and 323L gives 183 of 196 groups
  of leaf 324 a value (93.4%) and 178 of those the unit the writer wrote (97.3%). These are exactly his figures; the five
  misses are 342 (u / v, three times), 82 (en / n) and 322 (v / u), spelling alternatives, not wrong letters.
- The Swedish page 323R has a word-level gloss over part of its groups (`GLOS` lines in `contributor_kvant/avkodning_323R.txt`);
  his decode of it combines table and gloss. No word has been counted as sure, probable or hole, so the Swedish page is not
  claimed as read.
- Not checked: his sv-model and null figures, the alphabetical-monotonicity percentages, the 38 Swedish word codes, his
  transcription beyond the first line of 322L, and the bridge he draws to the 1676 cipher in `bonde1676` (Lillieroot co-signed)
  and to the 1712 field-chancery nomenclator. Not searched: DECODE, Tomokiyo, Lasry; the jewel affair in print (the redemption of
  1694, Texeira, Henriques) was not looked up for a printed copy of the inventory.

## What stays open

See Remaining gaps. A first reading of 323R as Swedish by the repository's count needs a word division of the combined decode.

## Remaining gaps

- The Swedish dispatch 323R: decoded by table plus gloss, not cut into words, not counted by the 19 Nov rule - blocker: no-key-material (needs a reader's word division and a count; 54 word codes above 559 are known by context only)
- The other pages of K 99 and of the collection that may use the same table - blocker: not-attempted
- Transcription compared with the image on one line only - blocker: needs-physical-access
- Prior art (DECODE, Tomokiyo, Lasry, printed inventories of the jewel redemption) - blocker: not-attempted
- Catalogue or lead entry for the shelfmark (vetting route only, never by hand in `catalogue.json`) - blocker: not-attempted

## Escalation

- [x] siblings: `bonde1676` (Lillieroot co-signed the 1676 Paris despatches) is a different table; no comparison attempted here.
- [x] clear pages: the writer's syllable-by-syllable reading of the Dutch items is the plaintext used; the receipt at 00347 is clear text, not read for the key.
- [ ] known keys: none found in the repository.
- [ ] print: not searched.
- [ ] retry: word division of 323R and a held-out test on a later K 99 leaf.

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of five images, the table, the held-out test and the Dutch-to-Swedish
transfer. The writer's own interlinear syllables and gloss on the pages are the plaintext used.

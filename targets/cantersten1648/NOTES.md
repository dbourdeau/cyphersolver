# Lars Cantersten (Warsaw) to Queen Christina, 1648: a periodic-row number cipher with interlinear plaintext (Riksarkivet R0003211, I/5/17)

Status: in progress

Stockholm, Riksarkivet, Diplomatica Polonica, SE/RA/2115/I/5/17 (Sekreteraren L. Cantersten, Brev till Kungl. Maj:t, 1648;
image series R0003211, 72 images; manifest `https://lbiiif.riksarkivet.se/arkis!R0003211/manifest`, which answers without a
login). Lars Cantersten, Swedish secretary in Poland. Leads record: `research/leads.json` id 2259 (vetting of 5 Nov 2026: "partly
read", the only cipher of the volume is one letter of about three pages, images 9-11, nearly every row carrying its Swedish
decipherment; a few rows without could be filled from a key rebuilt from the glossed rows). No images are published here; link
the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1375, 6 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24899808, CC BY 4.0) holding his letter table, adjudicated transcription, decode of the bare lines, locked plan,
figures and solver. Files as downloaded on 7 Dec 2026 are in `contributor_kvant/` (SHA-256 list as it came with the deposit,
which also lists the PDF report and the solver script; neither is kept here and the solver was not run).

## What the contributor reports (his figures, not re-run)

Seven images, two readers (A-B ratio 0.9623), 2,188 tokens: the letter of 13 Oct 1648 (images 9L, 9R, 10L, 10R, 11L, 12L) and
a second letter of 4 Nov 1648 (image 32R, held out). A table of 90 small groups (1-115) read as letters, built into three
periodic rows over one 25-letter order, plus about 62 groups above 115 for words (1298 Swerige, 1732 pretension, 1718 Prinz
Casimir, 1791 Polen, 3840 Cosacken, 1006 tractat). Held-out letter: ratio 0.7040 against a null maximum of 0.1883; blind run with
no gloss on all 2,126 small groups: 3.75 bits per character against 6.50 for nulls, 65 of 70 frequent symbols agreeing with his
alignment table. Decode of the 88 bare lines (787 small groups) in `contributor_kvant/avkodning_otolkade.txt`.

## Checked here (own code, `replay/replay_key.py`, output `replay/replay_key.out`)

- Counts from his files agree with the issue: 2,188 tokens, 2,126 below 116 and 62 above, 90 distinct small groups.
- Line types: 1,377 tokens lie under the volume's own gloss (CT) and 811 are bare (C); of the bare ones 787 are small groups and
  all 787 have a letter in his table, 24 are nomenclator groups. The gloss is contemporary plaintext of the same passages and
  the plaintext his table is built on; what his table adds beyond it is the reading of the bare lines.
- Row strides: +37 holds for 8 of 9 (4-13), 9 of 10 (31-40) and 8 of 9 (41-50) groups, +28 for 15 of 15 (63-77 to 91-105), so
  the periodic structure is in his table as described.
- One line compared with the image (a fresh download of image 10, `lbiiif.riksarkivet.se`): line L01b of 010_R, groups
  `66 17 12 86 45 80 6 107 67 107 80 94 104` with the gloss "med desse beswärlige tijder, ey", agrees with the page. Nothing
  else was compared with the images.
- His table against the gloss on the CT lines gives letter ratios of 0.48 to 0.60 per page with the nomenclator groups left out
  of both sides in our crude comparison; that is lower than his 0.70-0.74 because ours does not align by block. Not a refutation,
  and not a confirmation of his figures.
- Not checked: his sv17 figures and null runs, his page-level alignment, his transcription beyond the one line, his claims that
  the decode fills worn passages of the gloss (010_R, 012_L) and that the +37 stride "predates and explains" the stride of
  Lilliecrona's 1657 cipher (a candidate deposit in `research/kvant_zenodo_2026-12-05/lilliecrona1657/`, not compared).
- Not searched here: DECODE, Tomokiyo, Lasry and the Swedish editions. The leads record suggests DECODE R4160 / R4172 (Chifferklaver,
  1648) as a possible key source, untested.

## What stays open

See Remaining gaps. The bare lines decode as Swedish letter strings (`dlyftighetförprinscasimirs`, `hollalöntalt`), but they
are not cut into words and nothing is counted. No word is claimed as sure, so the target stays decoded, not read.

## Remaining gaps

- The 787 bare small groups: decoded as letter strings, not cut into words - blocker: no-key-material (needs a reader's word division and a count by the 19 Nov rule; the table itself is partial)
- The nomenclator groups above 115 (62 in the transcription): values by context only for many - blocker: open-codes
- The rest of volume I/5/17 (72 images; images 36 and 39 look like the same kind of page) - blocker: not-attempted
- Whether the sibling drafts in I/5/18 (27 images) hold the clear text - blocker: not-attempted
- Transcription not compared with the images by a person beyond one line - blocker: needs-physical-access

## Escalation

- [x] siblings: no other Cantersten cipher in the repository; the row structure is tested on his own table (strides above).
- [x] clear pages: the interlinear gloss is the plaintext used (1,377 of 2,188 tokens).
- [ ] known keys: DECODE R4160 / R4172 (Chifferklaver, 1648) from the leads record, not opened; no Riksarkivet key volume checked.
- [ ] print: no edition of these letters searched beyond the repository.
- [ ] retry: word division and count of the bare lines by a reader, then a fresh held-out decode of a later page of the volume.

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of seven images, the letter table, the held-out test and the decode of the
bare lines. The contemporary interlinear gloss in the volume is the plaintext used.

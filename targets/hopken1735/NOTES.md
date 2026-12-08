# Höpken and Carlson (Constantinople) to the King, 1735-1737: a four-digit code with interlinear plaintext (Riksarkivet R0003581, volume I/9/20)

Status: in progress

Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/20 (Brev till Kungl. Maj:t, 1734-1738; image series
R0003581, 398 images; manifest `https://lbiiif.riksarkivet.se/arkis!R0003581/manifest`). Carl Fredrik von Höpken and Edvard
Carlson, chargés d'affaires of Sweden at the Porte. Same envoy pair and the same kind of four-digit code as
`hopken1739` (R0003582, volume 9/21, 1739-41) and `hopken1740`. Leads record: `research/leads.json` id 1770 (this volume).
No images are published here; link the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1312, 5 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24869542, CC BY 4.0) holding his key, transcriptions, decode, pre-registered plan, figures and solver. Files
as downloaded on 5 Dec 2026 are in `contributor_kvant/` (SHA-256 list included); the solver script was not run.

## Corrections to the issue

- The issue calls this "catalogue 2245" and gives the shelfmark `I/8`. Catalogue 2245 is the neighbouring volume I/9/24
  (R0003590, 1735-39). The volume worked is **I/9/20 (R0003581), leads id 1770**; the Zenodo title and the manifest agree.
  The catalogue text is the owner's to change (not changed here).
  The contributor confirmed on 7 Dec 2026 (issue #1312) that the catalogue number was a slip and that his notes and
  deposit give I/9/20 (R0003581).
- "Bare unglossed pages 00110-00112L (665 tokens)": in his own transcription the three images carry 602 cipher tokens, of which
  **471 sit under the volume's own interlinear gloss (CT lines)** and **131 are bare** (C lines: 64 + 64 + 3). The gloss is
  contemporary plaintext of the same passage and part of what his key is trained on. What his key gives beyond the gloss is
  the reading of the 131 bare tokens (replay below), not of 665.

## What the contributor reports (his figures, not re-run)

A table of 234 codes (training key 191), four-digit groups 1000-2999 standing for a letter, a syllable or a word
(1111 och, 2739 för, 1721 till, 1831 porten, 2280 turkarne, 2819 ryssland, 1091 kejsaren), shuffled, not alphabetical.
Trained on 00028, 00029, 00046, 00047, 00060; held out 00073 (349 tokens): SM 0.7506 (nulls at most 0.214), sv17 3.92
bits per character, z +5.6; the 471 gloss-carrying tokens of 00110-00112L: SM 0.6846 (z +16.4), sv17 3.99 (z +5.7); a blind
run without glosses reaches only z +5.06 (weak). Two readers on 9 images, 2,193 tokens, 98.99% raw agreement.

## Checked here (own code, `replay/replay_bare.py`, output `replay_bare.out`)

- The bare C-line tokens of 00110-00112L: 131; the training key gives a value to 120 of them (91.6%), the full key to 130.
- His decode of the bare spans reads as Swedish where short (`hö[1021]` -> `honom`, `deklagogiömål` -> `de klagomål`,
  `hansimamkonuning` -> `hans konung`, `raporteroch`, `habilminister`, `honomharifrånswenhan`): sense from the gloss around it,
  so a reading of the passage as a whole, not a blind reading of the bare codes.
- Against `hopken1739/key.tsv` (R0003582, French-based, 184 values): 122 groups have a value in both, **58 the same**. The two
  tables are not the same key state; the code is the same family, the values are partly different (his 1000 = k, ours c; 1021 =
  f, ours fensive). Applying one key to the other volume is not attempted.
- Not checked: his transcription against the images (none opened here), his sv17 figures, his segmentation. No word has been
  counted as sure, probable or hole, so nothing is claimed as read.

## What stays open

See Remaining gaps. A fair test is the next bare passage of the volume (leads id 1770 lists cipher lines at about images 43,
152, 165, 193, 234, 302, 315, 370, 383), decoded once with the full key before it is read.

## Remaining gaps

- The 131 bare tokens of 00110-00112L and the bare spans of the other six images: decoded, not cut into words - blocker: no-key-material (needs a reader's word division and a count by the 19 Nov rule; the key itself is partial)
- Code values he marks by context only (rare codes shown in brackets in `avkodning_1735_nov17.txt`) - blocker: open-codes
- The rest of volume I/9/20 (about 390 images, cipher at images 43, 152, 165, 193 and others) - blocker: not-attempted
- Whether the key of this volume continues into R0003582 (58 of 122 shared groups agree) - blocker: no-key-material
- Transcription not compared with the images by a person - blocker: needs-physical-access

## Escalation

- [x] siblings: `hopken1739` (R0003582) and `hopken1740` read here; key tables compared (58 of 122 shared groups the same).
- [x] clear pages: the interlinear gloss of 00110-00111 is already used by the contributor's key (471 tokens).
- [ ] known keys: none found beyond the sibling volumes; no Riksarkivet key volume checked.
- [ ] retry: a fresh held-out decode of the bare passages at images 152-193 once the contributor or a reader transcribes them.

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of nine images, the key table, the held-out tests and the decode of
00110-00112L. The contemporary interlinear gloss in the volume is the plaintext used.

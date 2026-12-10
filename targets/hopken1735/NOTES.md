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

## Round 28 (9 Dec 2026): his comments of 9 Dec on issue #1312 (Zenodo v2)

He sent a held-out test on a new bare passage, a word division of the 131 bare tokens of 00110-00112L, and an updated
deposit, **Zenodo v2, 10.5281/zenodo.25002877** (9 Dec 2026, concept record 24869541). The new files, checked against the
deposit's SHA-256 list, are in `contributor_kvant/v2_2026-12-09/` (the PDF report, the solver and the zip of transcriptions
not kept here).

- **Held-out test, image 00170 (Constantinople, 3 March 1736, duplicate dispatch opening on 00169R).** Both pages carry no
  interlinear gloss. Two blind readers (`A_00170.tsv`, `B_00170.tsv`), 258 groups each, 252 the same at the same position.
- **The key was fixed before the passage was chosen, and this is shown from outside his record:** `nyckel_full.tsv` in v2 is
  byte for byte the file filed here on 5 Dec 2026 (commit 3b364f57a5e, in main's history) and published in Zenodo v1 the same
  day. 00170 is not among the nine images of v1. The test was not run through `tools/holdout/` (no protocol or manifest was
  frozen for it, and the measurement is his), so `tools/holdout/check.py` has nothing to check; the order rests on the
  commit date of the key and the date of the passage's first appearance (his issue comment of 9 Dec 2026, 06:29 UTC).
- **Replayed here** (`replay/replay_00170.py`, output `replay/replay_00170.out`, own code): the 5 Dec key values 248 of 258
  groups (96.1%, his figure). Scored with the repository's `sv-modern` letters model, the real key beats all 1,000
  shuffles of its values (z = +4.75; his own 1600s model gives +10.75, not re-run). The decode reads as Swedish with no
  refitting: "han Bonneval för den wör[1001]d han [1708]ser för ... samt wänskap för oss sade sig ei", "Ryssland och det
  ottomanske riket ... perpetuelle [1684]n förnyad". This is the first held-out test of this key on a bare page.
- **His count of 00170:** 101 cipher words, 93 sure, 6 probable (each with one code not in the key: 1001, 1708, 1684, 1188,
  1014, 1099/1669), 2 holes. Under the read bar probables are holes: 93 of 101 = 92.1%. The values he now gives those codes
  (1001 na, 1708 hy, 1684 fred, 1188 hwar, 1014 tt) come from this passage and are not covered by the test.
- **The 131 bare tokens of 00110-00112L** (`hopken_1735_00110_00112L_bare131.tsv`): 48 words, 47 sure, 1 probable (1093).
  Not recounted here; the file gives each span with its groups.
- Not done: his transcription of 00170 against the image; the rest of the volume.

The target stays in progress: the key is partial (codes still met for the first time in each new passage), and the volume
has further cipher passages (images 43, 152, 165, 193, 234, 302 and others).

## Round 31 (9 Dec 2026): the 131 bare tokens recounted against the frozen key

His file `hopken_1735_00110_00112L_bare131.tsv` gives, for 22 spans, the groups, the output of the frozen 5 Dec key
(`frozen_raw_decode`) and his word division. Compared here span by span:

- 57 words by whitespace, 8 of them the ends of words begun in clear (`-llerad`, `-lige`, `-te`, `-nera`, `-ter`,
  `-körde` ...); his "48 words" is counted another way, not reproduced here.
- In 9 of the 22 spans the reading drops or changes letters that the frozen key gives, with no mark: *kiörde* left out
  three times where 1616 (*rtkiörde*) stands for *rt* (*stort*, *wårt* twice); 1249 *klago* and 1512 *giö* read as *kla* and
  *go* in *klagomål*; *swen* dropped in "honom härifrån. Han"; *sadeurs* dropped in "wid des hof så at"; *ändska* and
  *sadeuh* dropped in "engelske ambassadeur"; 1093 *nsimam* read as a probable word in "hans [?1093] konung"; 1732, which is
  not in the key, read *ry* in *ryske*.
- So the 5 Dec key's long values (1616 *rtkiörde*, 1249 *klago*, 1015 *ftor* and others) were fitted to the glossed lines of
  00110-00111 and need splitting before the bare spans can be counted as the key's output. His count of 47 of 48 sure is
  not adopted; under the read bar each of these words is a hole until the key is revised and replayed.
- Not done: a revised key file with the split values (his to send, or to be rebuilt here from the gloss), and the image
  comparison.

## What stays open

See Remaining gaps. A fair test is the next bare passage of the volume (leads id 1770 lists cipher lines at about images 43,
152, 165, 193, 234, 302, 315, 370, 383), decoded once with the full key before it is read.


## Merge with hopken1739 considered (10 Dec 2026)

The maintainer asked whether `hopken1735` (R0003581) and `hopken1739` (R0003582) should be one target, on the rule
one key, one folder: merge only if they share a key. They do not, on present evidence: of the 122 groups valued in
both key tables, 58 agree (his 1000 = k, ours c; 1021 = f, ours fensive). Same code family, different key state, so the
two folders stay separate. Revisit if a revised key shows the disagreements are fitting errors.

## Remaining gaps

- The bare spans of the other six images: decoded, not cut into words (00110-00112L divided by the contributor; recounted round 31: in 9 of 22 spans the reading departs from the frozen key with no mark) - blocker: open-codes
- The 5 Dec key's long fitted values (1616 rtkiörde, 1249 klago, 1015 ftor ...) need splitting and the bare spans replaying - blocker: not-attempted
- Image 00170 (3 March 1736): 93 of 101 cipher words read with the frozen key, 6 words each with one code first met there, 2 holes - blocker: open-codes
- Code values he marks by context only (rare codes shown in brackets in `avkodning_1735_nov17.txt`) - blocker: open-codes
- The rest of volume I/9/20 (about 390 images, cipher at images 43, 152, 165, 193 and others) - blocker: not-attempted
- Whether the key of this volume continues into R0003582 (58 of 122 shared groups agree) - blocker: no-key-material
- Transcription not compared with the images by a person - blocker: needs-physical-access

## Escalation

- [x] siblings: `hopken1739` (R0003582) and `hopken1740` read here; key tables compared (58 of 122 shared groups the same).
- [x] clear pages: the interlinear gloss of 00110-00111 is already used by the contributor's key (471 tokens).
- [ ] known keys: none found beyond the sibling volumes; no Riksarkivet key volume checked.
- [x] retry (round 31): the 131 bare tokens of 00110-00112L recounted against the frozen key; departures listed, count not adopted.
- [x] retry: fresh held-out decode of image 00170 (3 March 1736) with the 5 Dec key unchanged, 248 of 258 groups valued, beats 1,000 shuffles (round 28).

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of nine images, the key table, the held-out tests and the decode of
00110-00112L. The contemporary interlinear gloss in the volume is the plaintext used.

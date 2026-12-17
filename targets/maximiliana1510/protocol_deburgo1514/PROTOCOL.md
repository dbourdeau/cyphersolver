# Protocol freeze: a blind run of `key_deburgo.md` on the de Burgo 1514 reading pack (draft for the registry)

Status: **draft freeze, not posted, not run** (written 10 Dec 2026, round 37). Nothing in it has been applied to the
pack: no transcription, mapping, decode or score of C01-C15 exists. The freeze becomes binding only when the
maintainer posts this file's hash, and the hash of `FREEZE.sha256`, on a new registry issue (#1023, the earlier
registry, is closed). Posting is the maintainer's decision; until then anything here may be changed, and after it
nothing may. The run starts only after the post is public.

## What is tested

Whether `key_deburgo.md`, the sign table of Andrea de Burgo's cipher built from three glossed letters of 1510-1511,
reads an unglossed de Burgo report three years later: HHStA RK Maximiliana 32-1-4 (AIS 4608638), Milan, 2-5 July
1514, fol. 9-24, as offered by Malcolm McBratney (issue #1319) in the pack `../deburgo1514_blindpack_v1/` (15 crops
with clear text and interlinear notes masked, a README describing the signs by shape only). The shelfmark, date,
folio range and the masking are the contributor's statements; the project has seen one crop (C09).

## Pinned inputs (sha256)

| file | sha256 |
|---|---|
| `../key_deburgo.md` (the key as it stands; commits touching it 6b6f4ab0f4c, 27 Oct 2026, and c7b23965118, 2 Dec 2026; not corrected before the run, its four internal inconsistencies included, `../sign_locations.md`) | `0506485baa08e25fdf0f44b380b8e73c823f0c0aef67c174afc512dec2c34741` |
| `../deburgo1514_blindpack_v1/IMAGES.sha256` (the 15 crops, `sha256sum -c` passes) | `f74adb1b3b945a90ee66e5b565dda7efc585fd164f8cc4662d929b7f6499bd66` |
| `../deburgo1514_blindpack_v1/stamps/MANIFEST.sha256` (the contributor's stamped manifest, RFC 3161 Sectigo and FreeTSA, 5 Dec 2026 15:50:56 GMT) | `485562cc890ea3e986d0f1df5846a18294dedcab18188e4b249362a6be534d48` |
| this folder, every file | `FREEZE.sha256` (one line per file; the post quotes the hash of `FREEZE.sha256` itself) |

Files of this folder: `build_freeze.py` (builds the three tables below from the key and the corpus and writes
`FREEZE.sha256`), `key_signs_shapes.tsv` (the key's 45 signs with their shape descriptions, **no values**: the
mapper's sheet), `key_values.tsv` (the key's values, extracted as they stand: read only by `score.py`),
`lexicon_la_skeleton.tsv` (9,451 consonant skeletons of the 16,361 Latin word forms seen at least twice in the `lang`
corpus `la-latlib-letters`; skeleton = first letter + the consonants, after `lang.lm.norm(..., 'latin')`),
`crosswalk_TEMPLATE.tsv`, `agree.py`, `score.py`, `control_synthetic.txt`.

## Roles

- **Readers**: at least three, each blind to the key, to `key_signs_shapes.tsv`, to `key_values.tsv`, to every de
  Burgo or de Laude file of this repository and to each other's output; each gets only the pack (images, README,
  TEMPLATE) and returns a transcription in their own labels with a legend, as the pack's README asks. Model readers
  run with web search and browsing off, in a fresh context, and are named with their model and date. A reader who
  says they recognise the text is excluded.
- **Mapper**: one, not a reader. Works from the readers' legends, the images and `key_signs_shapes.tsv` only (no
  values, no decode, no Latin) and fills one `crosswalk_TEMPLATE.tsv` per reader: each reader label to one key sign,
  or `?` (no match; the label stays unknown), `CLEAR`, `PUNCT`, with a confidence. Low-confidence rows count as `?`.
  The crosswalks are hashed and posted under the registry issue **before** `key_values.tsv` is opened for the run.
  This is the step where Andrew Beling's extensions of the key failed (#1202): the key describes its signs in words,
  so the crosswalk is frozen before any value can steer it.
- **Runner**: applies `agree.py` and `score.py` once, unchanged, and posts their output.
- **Judge**: one, after the score: reads the decode for Latin sense and marks each passage that builds sentences.
  The judge may not change a sign, a mapping or a value.

## Steps

1. Post this file and `FREEZE.sha256` on a new registry issue (maintainer). Check `sha256sum -c FREEZE.sha256`,
   `IMAGES.sha256` and `stamps/MANIFEST.sha256` before the run.
2. Readers transcribe C01-C15 blind (at least three).
3. The mapper fills the crosswalks; they are hashed and posted.
4. `python agree.py mapped.txt r1.txt:cw1.tsv r2.txt:cw2.tsv r3.txt:cw3.tsv ...`: each reader mapped through their
   crosswalk; per line a group is kept when at least two readers give the same mapped group, else it becomes `?`
   signs. The first reader listed is the alignment pivot; the order of readers is fixed by the time their files were
   posted.
5. `python score.py mapped.txt`: the one decode (each sign gives every value the key lists for it; groups with more
   than 256 combinations count as misses) and the one measure **M** = share of groups of two or more signs (unknown
   signs included, as misses) for which some decode's consonant skeleton is in `lexicon_la_skeleton.tsv`. Controls:
   the value sets of the letter signs shuffled among the letter signs, 200 times, seed 1514.
6. **Bar**: M at least the best of the 200 controls plus 0.15, and z at least 4 against them. Met = the key reads the
   1514 report as far as the agreed transcription goes; not met = it does not, on this pack and this mapping.
7. The judge reads the decode; the readings are written up in this target's NOTES with every word graded M (probable)
   or lower. Nothing from this run counts as a sure word, as there is no gloss of the time to score against.

## Matched control (built before the freeze, from no pack material)

`score.py --control` enciphers la-letters words 20001-21500 with `key_values.tsv` (one key sign per letter, chosen at
random among the signs for it; vowels after the first letter dropped with probability 0.5, as de Burgo drops them;
`et` as its word sign; letters the key has no sign for, and 10% of all signs, replaced by `?`; 5% replaced by a wrong
sign) and scores it with the same measure and bar: **1,451 groups, M = 0.473, best control 0.276, mean 0.189, sd
0.024, z = 11.7: bar met.** So a right key on a transcription about this noisy passes; a negative result on the pack is
reported beside this control. `score.py --control-score` re-scores the frozen `control_synthetic.txt`.

## Cautions, stated before the run

- `key_deburgo.md` is in progress: 43 letter-sign rows from three glossed letters, several signs with two or three
  values (`4` u/v/i, `đ` t/d/c, `Φ` b/s, `ſ` s/l, `ttt` n/con), four conflicts with the de Laude key. A failure may be
  the key's, not the pack's or the readers'.
- The lexicon is humanist and classical letter Latin, not chancery Latin of 1514; names and Italian words will miss.
- M counts groups, not words: de Burgo's groups are words, but the colon-dots and joined signs may split or merge some.
- The skeleton match is loose by design (vowels dropped); the permutation controls carry the same looseness, which is
  why the bar is a margin over them and not an absolute figure.
- The images are the contributor's crops; whether they come from 32-1-4 and whether the masks remove every gloss
  was not checked here (one crop seen).

## Credits

The pack, its masking and its stamps: Malcolm McBratney (issue #1319, PR #1329, with AI tools). The key: this
project (`key_deburgo.md`, 27 Oct 2026). The crosswalk requirement and the skeleton measure follow Andrew Beling's
failed extension tests (#1202) and the round-26 notes in `../NOTES.md`.

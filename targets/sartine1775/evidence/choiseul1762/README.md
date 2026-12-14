# Choiseul's 1762 cipher and its period decipherment (22PO/A/5)

Evidence for issue #1877 (387 = *im*). Archives diplomatiques, Nantes, Consulat de France à Alger, 22PO/A/5:
Choiseul's cipher on ff. 139r-140v (672 groups, ending with the first group of the last line of f. 140v, before the
signature) and the decipherment written on the facing ff. 141r-141v, which ends with *entre vous et moy*. Pascal
Even's inventory lists the pair; this target's NOTES list it as not opened. Images: [volume](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/fh3s6mdp5kb7), links per page in `images.tsv`.

## Files

| File | What it holds |
|---|---|
| `cipher_1762.tsv` | the cipher, by folio and line (`139r.01` ... `140v.13`). `?` marks a digit not read for certain (139r.02 group 1, 139r.05 group 6, 139r.14 group 11). The small figures and strokes under some groups are not transcribed. |
| `decipherment_1762.tsv` | the period decipherment, by folio and line (`141r.01`-`141r.29`, `141v.01`-`141v.08`), in the spelling of the page. Words in brackets are doubtful (`[qu'ils?]`, 141r.18) or illegible (`[illisible]`, 141r.20). |
| `values.tsv` | the groups whose value the pair gives or tests, with the decision and a note for each |
| `new_values.tsv` | point 2 of the issue: every 1762 occurrence of those groups, with its cipher context (three groups each side, with their `key_v2.tsv` values), the period text between the nearest matched letters on each side (the anchors), and the value |
| `heldout_key_v2.tsv`, `heldout_summary.tsv` | point 3: every 1762 group that already has a value in `key_v2.tsv`, tested against the period decipherment |
| `edits.tsv`, `counts.tsv` | the changes proposed to `reading_fr_v2.md`, and the count before and after with the target's own `scripts/count_words.py`: 1,683 of 1,858 sure words (175 holes) before, 1,706 of 1,856 (150 holes) after |
| `group387.tsv`, `group387.jpg` | the six 387 groups (1758, 1762 twice, 1775 three times) and the two matching places in the period decipherment |
| `officier.jpg` | 482 551 264 122 in 1762 (139r.08-09) and 1775 (f. 140r.3), and *officier* in the period decipherment (141r.05) |
| `images.tsv` | the image files used, with their links and SHA-256 |
| `check_1762.py` | writes `new_values.tsv`, `heldout_key_v2.tsv`, `heldout_summary.tsv` and `counts.tsv`; `--check` recomputes them and compares |

Run `python targets/sartine1775/evidence/choiseul1762/check_1762.py --check` (about 15 seconds). The files were made
with `key/key_v2.tsv` at SHA-256 `5c7aced0...40327e` (the full hash is in `heldout_summary.tsv`); after a change to the
key the script says so and compares nothing.

## Point 3: how many 1762 groups the key already had, and how many agree

**625 of the 672 groups (193 distinct) already have a value in `key_v2.tsv`.** 44 have none, and 3 have an uncertain
digit and are not tested. Of the 625, **503 can be checked against the period text, and 476 of them agree (382 letter
for letter); 27 differ.** The other 122 sit next to a group without a value or with a letter that does not match, so
the period text at that place cannot be given to the group alone. By distinct groups: 156 agree at every place that
can be checked, 22 differ at least once, 15 cannot be checked.

Method (`check_1762.py`): the 1762 groups are decoded with `key_v2.tsv`. For one group at a time, every occurrence is
masked, the rest is aligned letter by letter with the period decipherment (accents removed, bracketed words never
matched), and the period text between the nearest matched letters on each side is read off. A place can be checked
when no unmatched letter stands between those anchors and the masked group. The 94 agreements that are not letter for
letter are of three kinds: the value begins or ends the gap and the other letters belong to no group (60; for example
*ils* where 578 = *il* and the cipher writes no *s*); the gap is the beginning of the value (28; a small figure under
a group shortens it, and the transcription leaves those marks out); or a spelling difference (6; *i/j/y*, *u/v*,
doubled letters). No value in `key_v2.tsv` came from this pair, so the test is held out from the key. It was run after
the pair had been read, so it is not preregistered.

By the source recorded in `key_v2.tsv` (agree / differ / cannot be checked): values from the 1774-75 decipherment
pairs 439 / 19 / 112; checker corrections 18 / 2 / 5; values inferred from context, sure, 13 / 4 / 3; values added
after the 1758 test 6 / 2 / 1; values inferred from context, probable, 0 / 0 / 1.

The 27 differences, all listed in `heldout_key_v2.tsv`:
- 5 are the conflicts in `values.tsv`: 387 = *peu* where the period text has *im* (139v.12, 140r.06); 264 = *fro* in
  *officier* (139r.09); 530 = *ai* in *j'étois* (139r.01); 385 = *très* beside the doubtful word before *montrer* (139v.15).
- 3 are 125 = *veng*, where the period text has *vent* in *invention* (139r.11) and *doivent* (140v.01), and nothing
  left over in *peuvent* (140v.07). In the June letter, *doivent* (twice), *parvenus* and *venoit* also read with
  *ven(t)*. Not applied here.
- 2 are 567 = *su*, where the period text has *u* in *avanture* (139r.02) and *éprouvé* (139v.11). The three June
  places (*soupçonner*, *n'aurions*, *plausible*) also read with *u*. Not applied here.
- 17 are single places: most at a join where a neighbouring group's value already holds the letters (143 after
  656 *avis* in *aviés*, 649 after 240 *négociation* in *négocians*, 637 after 387 *peu* in *impunément*), and a few
  where the cipher and the period text differ (139r.13, *de ce le* against *d'elle*) or a digit may be misread (509
  = *born* in *contenoit*, 139v.02). They need a look at the image before any change to the key.

## Decisions in values.tsv

*apply*: the value fills a hole in the June reading (in `edits.tsv`). *marked*: it fits, but the June word stays
marked. *revise*: it replaces the key value (387). *phrase only*: it holds only in the four-group *officier*
(264 = *ci* there; *fro* elsewhere). *test*: an existing key value that the pair confirms. *test conflict*: an
existing value that the pair does not confirm (385, 530). *donor*: the group does not occur in the June letter.
*donor only*: the 1762 value does not fit its June place (305, 572).

## Limits

The cipher and the decipherment were each transcribed once, by one AI reader, from the online images; there is no
second transcription. A second AI reader compared 139r.08-09, 139v.12 and 140r.06 and the period lines 141r.16 and
141r.21 with the images and agreed. Each value in `new_values.tsv` carries its context and anchors so that it can be
checked on the image.

## Credits

Andrew Beling (ajbeling) and his collaborators made this target: the 1758 and 1774-75 transcriptions, the key, the
reading and the word counter; they found the 1762 pair in Even's inventory and recorded it as a possible held-out
test (PRs #1614 and #1684). Daniel Bourdeau integrated and reviewed their work. Pascal Even, *Inventaire analytique
des archives du consulat de France à Alger* (1988), lists the pair.

AI disclosure: the transcriptions, the comparison and the scripts in this folder were made with AI tools (Codex,
Claude) under Craig Vander Galien's direction; responsibility rests with him.

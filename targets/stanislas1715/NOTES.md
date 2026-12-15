# Stanislaus Leszczyński (Zweibrücken) to Charles XII, 24 May 1715: a French syllabary of 1-599 with a clear copy of the memorial (Riksarkivet 40008936)

Status: in progress (key recovered from adjacent plaintext by the contributor and replayed here; the separate personal
letter decrypted and counted: 222 of 239 cipher words read, 92.9% after the round of 14 Dec 2026 (87.9% before); prior art and print not searched)

Stockholm, Riksarkivet, *Diplomatica Polonica, Brev från polska kungar och kungliga personer*, SE/RA/2115/III/8/326
(image series 40008936; manifest `https://lbiiif.riksarkivet.se/arkis!40008936/manifest`). King Stanislaus Leszczyński,
then at Zweibrücken (Deux-Ponts), to Charles XII. No images are published here; link the Riksarkivet viewer.

| part | images | cipher groups (measured) | clear copy |
|---|---|---|---|
| memorial in nine numbered points | 638 right - 643 left (bound out of order, see below) | 2,041 | the clear memorial on 645-649 ("à Deux Ponts") |
| separate personal letter | 643 right, 644 left, 644 right; closes "de Votre Majesté / Le tres bon Frere Amy / Voisin et Allié / à Deuxponts le 24 de Mai 1715 / Stanislas Rey" in clear | 576 | none |

Measured with `docs/_check_profile.py --measure --digits` on `transcription_memorial_letter.txt` and
`transcription_personal_letter.txt` (two groups written `??` are not counted there).

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026**, with the Zenodo deposit
10.5281/zenodo.24869555 (CC BY 4.0). The data files are in `research/kvant_zenodo_2026-12-05/stanislas1715/` (his
transcription corpus D, key `nyckel.tsv`, the agreed memorial `memorial_enigt.tsv`, the locked plan, results JSON and his
decode of the personal letter; SHA-256 list there). His PDF report and solver were not kept or run. The target folder
was made on 10 Dec 2026 (maintainer close-out of issue #1314, item N40) from an own replay of his files.

## What the contributor reports (his figures)

- A blind letter-homophone solve failed (plan v1). The numbers (2,617 tokens, 198 distinct in 1-599, the 500-series about
  40% of tokens) point to a French syllable and word nomenclator.
- The clear memorial on 645-649 is the plain text of the cipher's nine numbered points. Two readers transcribed it
  (over 99.5% agreement). A key trained on points 1-7 (1,395 tokens; IBM Model 1 and monotone Viterbi EM) decodes the
  held-out points 8 and 9 (661 tokens) at character similarity 0.8819 against 20 frequency-matched null keys (max 0.2818,
  z = +16.11): a pass of the gate he locked on 4 Dec 2026. The full key (points 1-9) has 193 values: a +10 French
  syllable table (la le li lo lu, ra re ri ro ru ...), an alphabet in 504-592, words, and eight cover names written in
  clear (Alcibiades = les Moscovites, Belgiques = les Danois, Cochante = la France, Julien = le roi Auguste, Mauger = roi
  de Prusse, Portube = la Baltique, Tibère = peut-être l'Empereur, Vocheron = contre la Suède).
- The physical order: the inner gathering is bound wrongly; 640 right is the middle of point 8; the first half of point 5
  is on a page not filmed (seen as show-through on 642 left); 643 right - 644 is a separate letter on other paper, with no
  counterpart in the memorial. He decodes it at 97.4% key coverage.

Not checked here: his transcription of the memorial (645-649 not opened), the held-out figures (his training script was
not run; the order "frozen, then measured" rests on his plan's date, not on the repository), the binding order and the
paper of 643-644.

## Own replay (10 Dec 2026, `replay/replay_stanislas.py`, output `replay/replay.out`)

- **His decode reproduced.** His key applied to his transcription gives his decode of the personal letter letter for
  letter, except at five groups cut by the binding (`34?`, `5?`, `1?`, `22?`, `4?` at row ends of 644 left), which he
  decodes as the visible digits (34 vostremajeste, 5 r, 1 rre, 22 me, 4 sou); here they stay unread.
- **The key against the clear memorial.** Each cipher row of 638-643 left, decoded with the key, placed at its best spot
  in the agreed memorial: 3,421 of 3,681 decoded letters match (0.929). Word by word, of the 853 memorial words the rows
  reach, 608 have every letter matched and 724 all but one letter or three quarters (0.849); the misses are mostly the
  cover names (written in clear in the cipher, spelt out in the memorial), the abbreviation V. M.ᵉ for "Vostre Majesté",
  spelling differences of the clear copy (forcces, impossiblle) and row ends. This is a fit on the text the key was
  trained on, not a held-out score; it shows that the cipher is the memorial enciphered and that the key gives it.
- **Five values corrected from the memorial** (`key_replay.tsv`, one line each with the evidence): 344 = *vostre*, not
  *vostremajest* (in all its places it is followed by ma-je-s-te or by 227, the abbreviation "V. M.ᵉ"); 158 = *faire*,
  not *fairel* (memorial "se pouuoir faire jour"); 168 = *fe*, not *fec* (e-f-168-t = *effect*); 378 = *ho*, not *eschos*
  (c-378-se-s = *choses*; ho-r-mi-s = *hormis* in the personal letter; h-series 348 ha, 358 he, 368 hi); 58 = *elle*, not
  *t* (c-ru-58 = *cruelle*, memorial point 1; his two other places for 58 are cut groups, most likely 582 t). These are
  EM artefacts that absorbed a neighbouring letter; the corrections rest on the clear copy, so the key stays "recovered
  from adjacent plaintext".
- **The personal letter cut into words and counted** (`reading_personal_letter.txt`, `replay/count_reading.py`): **239
  cipher words, 29 holes, 210 read (87.9%)**. The holes: 16 words on groups cut by the binding at the gutter of 644 left or
  marked unsure (`??`, `2?`, `34?`, `56?`, `5?`, `1?`, `505?`, `22?`, `4?`, `40?`, `13?`, `24?`, `227ᵉ?`); 8 words on
  groups with no key value (89, 106, 122, 198, 242, 258, 355 twice, 369; 355 also sits in the cut stretch); 3 words where
  527, *s* in the key, has to be read *l* (*malheur*, *malheurs*, *laquelle*; the same happens once in the memorial,
  "quelle s'injustice" for "l'injustice"); 2 words where the key value does not fit (214 *tout* in "[214]r", 346 *peut*
  in "sou-346-ite" = *souhaite*); 1 supplied letter (*nou[s] accablent*). Under the 95% bar: **read in part**. The
  structure of the table suggests values for some open groups (258 *gi* in *imagination*, between 248 ge and 268; 242 a
  second *mo* in *mon*), but values taken from a slot are holes by the read bar.
- **The letter in English** (from the reading, holes in brackets): "Sir my brother, it is certain that only the
  confidence and zeal for the interests of Your Majesty give me [the] liberty to speak to him with an open heart, [so]
  that I put before him the reasons that make me take pen in hand. Meanwhile I beg her to consider [the motives] that
  oblige me to this explanation, which I have set myself to give him, which are [...] of Your Majesty in a situation such
  as it finds itself; and while all his [honest] thoughts leave me still [one] word to tell my feelings, if I wished [...]
  the world [...] in the misfortune that I have of not being able to speak to him, to describe all that I think, [Your
  Majesty], that not knowing in this distance the designs of Your Majesty, my ignorance shows me the [...] which is only
  too evident; while the resources are entirely unknown [to me] through this same ignorance, I believe that my small
  counsels are not sufficient for the misfortunes that overwhelm us. In this case Your Majesty will consider that it is a
  blind man who judges colours by imagination alone, and will do all that seems good to him. I shall await with
  impatience the answer of Your Majesty, to which I shall keep with a resignation that I wish I had the like of towards
  God for the salvation of my soul, save which nothing is so dear to me as to live and die [Your Majesty's very good
  brother, friend, neighbour and ally, at Deux-Ponts, 24 May 1715, Stanislas, King]." (The letter moves between "Your
  Majesty" and "him/her" as in the French; translation ours.)
- The memorial letter is not counted word by word here: its text is the clear memorial in the same volume, and the
  strict count against a clear copy with its own spelling needs a reader, not the matcher above.

## Prior art

Not searched here. His plan (4 Dec 2026) reports no DECODE or repository record of the volume as a cipher target and
cites Dallé and Zimmermann (2022) as concerning a later letter of 1724. The repository has two Leszczyński leads (a
cipher sought by Flemming, a Saxon arrest file with "Zettel mit Chiffren"; `research/leads.json`), neither this volume.
Printed editions of Stanislaus's letters to Charles XII were not searched.

## Remaining gaps

- the personal letter: 9 words on groups cut by the binding at the gutter of 644 left or unsure (16 before the 14 Dec 2026 round; row ends; the image
  shows only the first digit or nothing) - blocker: illegible; needs the volume (unbinding or a gutter photograph)
- the personal letter: 2 words on misfit values (214 *tout*; 346 read *peut* where *souhaite* needs *ha*, 348 unconfirmed on the image),
  5 with 527 read l (three words and a two-word gap); the nine values added on 14 Dec 2026 from the clear copy of the same
  letter are adjacent plaintext, not ciphertext-only - blocker: workable; the other Leszczyński cipher letters of 1714-1716 in Diplomatica Polonica (not
  paged), or a slot-by-slot rebuild of the table tested on a passage it was not built from
- the memorial letter (638-643 left): not counted word by word against its clear copy; the clear memorial 645-649 not
  opened here - blocker: workable
- the held-out score of his key (0.8819 on points 8-9) rests on his plan's date; not frozen in the repository - blocker:
  workable; the next held-out test needs a fresh passage frozen with `tools/holdout/`
- prior art and print (DECODE, Tomokiyo, Lasry, editions of Stanislaus's correspondence with Charles XII) - blocker:
  not-attempted

## Escalation

- [ ] siblings: the rest of SE/RA/2115/III/8/326 (the 1712 Stralsund letter on 270-277 carries a gloss over a different
  number code, per his class list) and other Diplomatica Polonica volumes not paged for further letters in this table.
- [x] clear-pages: the clear memorial 645-649 is the plain text of the cipher memorial (his alignment; replayed here,
  0.929 of decoded letters match).
- [ ] known-keys: not compared with other Leszczyński keys (none in the repository).
- [ ] print: not searched.
- [x] key-rebuild: five EM values corrected from the clear copy (`key_replay.tsv`); the +10 slot structure noted, not
  used to fill values.
- [ ] retry: after a sibling letter or a rebuilt table.

## Transcription doubts

- `297? 242? 522?` (643 right, row 1) - read: 297 242 522; checked: image (opened here, 10 Dec 2026), decode; all three
  legible ("Mr [242]n frere"); 242 has no key value
- row-end groups of 644 left rows 1, 2, 5, 7-9, 11-14 (`??`, `2?`, `34?`, `56?`, `5?`, `1?`, `22?`, `4?`, `40?`, `13?`) -
  read: unread; checked: image (gutter of 644 opened here), decode; the binding hides all but the first digit or the
  whole group; they stay holes
- `505?` (644 left, row 10) - read: unread; checked: decode only (eviden-t); stays a hole
- `227ᵉ?` (644 right, row 3) - read: unread; checked: decode ("Vostre [M.ᵉ] fera"); not checked on the image; stays a hole
- the other unsure groups of the memorial letter (marked `?` in his corpus) - none checked here; the memorial letter is
  not counted

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two readers and adjudication), the alignment with the clear
memorial, the key, the held-out test, the decode of both letters. The replay, the five corrections, the word division and
count of the personal letter and the English translation were made here (Claude, AI agent, for the maintainer, 10 Dec
2026).

## 14 Dec 2026: nine key values from the clear copy, six groups checked on the image

William L. L. Williams V (with Google Gemini and Claude). The chancery's clear copy of the personal letter (Riksarkivet 40008936_00636-00637, dated 24 May 1715) gives the plain words at the places where the personal letter has unvalued groups. Nine values added to `key_replay.tsv`, each with its place in the copy: 24 scavoir, 89 assez, 106 ou, 122 la, 198 fu, 242 mo, 258 gi, 355 sans (three places), 369 ce. 198, 242 and 258 also fit the +10 syllable series of the key (fe 168, fi 178, fo 188; ma 212, mi 232; ga 238, ge 248).

Six groups of Kvant's transcription were checked on the images and are replaced by `replay/replay_stanislas.py` from `transcription_fixes_image_only.tsv` (his deposit under research/ is untouched): 643 H1 297? 242? 522? -> 297 242 522; 643 H12 24? -> 24; 644 V10 505? -> 505; 644 H3 227ᵉ? -> 227ᵉ. A seventh change, 644 H11 346 -> 348 (making *souhaite*), was taken out of this branch by the PR review (15 Dec 2026): the reviewer could not confirm 8 over 6 on the image (a closed lower bowl with a stroke rising open to the upper right reads at least as well as 6), the lay reader copied 348 blind but the change is the one whose motive is the expected word, and the old transcription said 346. The word stays a marked hole, `sou[346=ha]ite`, and the row is not in `transcription_fixes_image_only.tsv`. The three groups of 643 H1 carry a stroke through them on the image; they are kept as the opening Mr mon (the clear copy begins "Monsieur mon Frere").

Human check (`williams_blindcheck_20261214/`): one reader, without seeing the proposals, copied the eight numbers (one control) and nine words of the clear copy that carry the new key values. All agreed; for 644 H3 the reader saw 227 with a raised mark but not clearly an e.

Count (`replay/count_reading.py`): 210 -> 222 of 239 cipher words (87.9% -> 92.9%; 17 holes; the contributor's 223, 93.3%, counted *souhaite* as read); the memorial letter is unchanged. Still holes, on purpose: the ten groups cut by the binding (no other scan of 00644 in the volume), the scribe's omission in nou[s], and the four places where the writer used 527 (s in the key) for l (malheur, malheurs, laquelle, and in the two-word gap of 644 V9). The clear copy shows l there and the image shows 527 plainly, so these are the writer's slips, not transcription errors; they stay marked. The same goes for 214 (tout) in [214=tout]r = detour. `profile.json` is left to the reviewer.

Maintainer note on PR #2336 (15 Dec 2026): the 644 H11 346 -> 348 change is taken out (see the 14 Dec section), so the personal letter stands at 222 of 239 = 92.9%, read in part. The record of 527 as *s* or *l* (four attestations where the clear copy has *l*) is not counted as read: it is a key claim to decide with the clear copy as evidence, and counting it would give 95.4% while the binding-cut groups remain open. `profile.json` updated: method_basis (the personal letter does have a clear copy, 00636-00637), key_evidence, fraction_read 0.929, a step and the williamsv credit.

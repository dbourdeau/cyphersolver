# Five more papers of August 1716 read with key v1 unchanged (batch 3)

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 00695/03 (digital copy
`https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/NNNN.jpg`; L and R are the
left and right pages of a file). These are the untried items the round-31 review of PR #1617 listed: the rest of the
20 Aug Duplicat (with its first copy as a check) and the papers of 29 Aug, and a copy of Loss's letter of 18 Aug. Same
key, scripts, pass mark and procedure as `../manteuffel-aug1716/`.

| Doc | Paper | Files | Groups | Readers agreed | Strict cover | 1,000 shuffled keys, max | Cipher words read (strict) |
|---|---|---|---|---|---|---|---|
| 03-0321 | Manteuffel to Flemming, Berlin, 20 Aug 1716, "Duplicat", the rest after `03-0318` (with its P.S.) | 0321R (last run) to 0324L | 725 | 715 | **0.923** (574/622) | 0.660 | 127 of 157 (0.809) |
| 03-0356 | Manteuffel to Flemming, "à Berlin le 29. d'Août 1716" (p. 282, no. 37), with the P.S. | 0356R to 0360L | 664 | 631 | **0.958** (522/545) | 0.655 | 96 of 131 (0.733) |
| 03-0363 | "Copie de la lettre à S.E. Mr. le C. de Wertern [?] datée à Berlin le 29. d'Août 1716" (p. 286) | 0363R | 234 | 230 | **0.967** (207/214) | 0.736 | 37 of 48 (0.771) |
| 03-0368 | "Copie d'un billet à Mr. le C. de [name not read] le 29 d'août 1716" (p. 289) | 0368R | 155 | 151 | **0.898** (132/147) | 0.693 | 28 of 39 (0.718) |
| 03-0377 | "Copie de la lettre de Mr. le B. de Loss à S.E. Mr. le B. de Manteuffel datée à Coppenhague le 18 d'août [1716]" (p. 297) | 0377R to 0378L | 257 | 247 | **0.924** (207/224) | 0.671 | 38 of 61 (0.623) |

All five clear the pass mark written before any of them was transcribed (strict cover of at least 0.85 and above every
one of 1,000 shuffled keys). The closest to the mark is the billet, 03-0368 (0.898). Strictly counted (cipher words
only; every supplied letter, unvalued code, doubtful group and guessed word a hole) the five give **326 of 436 cipher
words (0.748)**; most holes are name codes key v1 does not value (196, 279, 215, 131 and others).

**How it was done.** The protocol (`freeze/PROTOCOL_b3.md`; key v1 unchanged, the frozen round-1 scripts, the pass mark,
the papers and frames) was written first, its manifest hashed and the hash alone time-stamped by DigiCert's RFC 3161
service, **11 Dec 2026 18:49:00 GMT** (`freeze/manifest.digicert.tsr`; `freeze/TIMESTAMP.txt`). The manifest names the
frozen scripts by their local paths; their hashes are those of `../verification/r1_2026-12-05/scripts/` and of the
pinned lexicon (sha256 75e81515...). Then one reader (an AI agent of ours, Claude Opus 5.5) transcribed each paper from
enlarged crops (`transcription/raw/*_A.tsv`), and a second AI reader of ours (Claude Opus 5.5), which never saw the key,
any decode, any earlier transcription or the first reader's, transcribed them again from the same images
(`*_B.tsv`; it also transcribed the first copy of the 20 Aug letter, `03-0300_B_firstcopy.tsv`). Every disagreement was
looked at on an enlarged crop of that group, without decoding, and settled only where the image decided it; otherwise
the group stays `{a|b}` and is unread (`transcription/settlement/decisions.tsv`, 61 lines: 21 to the second reader, 13
kept as the first reader had them (one is an inked blot only the first reader listed), 27 left open or illegible; units V1-V5 there are 03-0321, 03-0356, 03-0363, 03-0368, 03-0377). Three more groups
that both readers marked doubtful in the same way also stay open, so the settled files hold 30 open groups (28 `{a|b}`,
2 `?`).
The hashes of both raw transcriptions, the settled files and the decisions were time-stamped again before any decoding,
**11 Dec 2026 19:16:15 GMT** (`freeze/PRE_DECODE.sha256`, `freeze/pre_decode.digicert.tsr`; there the files carry their
working names `A_V1.tsv`, `B_V1.tsv`, `V1_settled.tsv` and so on, with the same contents). Each paper was then decoded
once and scored once. The first reader knows key v1 (it is published here); it had read none of these papers' decodes.
These are applications of a known key, not held-out tests of a break. The two stamps fix only that the protocol, and
later the transcriptions, existed by those times; that transcription began after the first stamp and decoding after
the second rests on local file times.

**Check without the settlements.** The second reader's transcription alone, made without the key, also passes:
0.919, 0.948, 0.967, 0.905 and 0.906 (shuffled maxima 0.659 to 0.736; `collate.py`).

`python3 -I verify.py [path/to/fr_words.json]` (from this folder) checks the settled files' hashes, rebuilds every
decryption with the frozen round-1 scripts and reruns the five scores: all as recorded (11 Dec 2026, twice).
`python3 -I count_strict.py` checks each reading against its unedited decryption (unmarked letters must equal the
decryption; anything in square brackets is a marked departure) and counts cipher words and holes as `../scripts/count.py`
does. `python3 -I collate.py [path/to/fr_words.json]` rebuilds the three collations, counts the first copy's body
agreement and scores the key-blind transcription alone.

No image, crop or derivative is included. Credit: Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden.

## Two copies as a check
- **The 20 Aug letter exists twice in the volume.** The first copy (files 0295-0302) and the Duplicat (0318-0325)
  carry the same cipher groups in the body of the letter. The second reader's blind transcription of the first copy
  agrees with the settled Duplicat on **493 of 499 groups** of the body runs (485 where neither reading is doubtful;
Duplicat runs 2-8 against first-copy runs 1-7, `collate.py`) (`collation/03-0321_vs_firstcopy_0300.txt`;
  the P.S. was written out differently in the two copies). At two groups the Duplicat stays open and the first copy has
  a clear reading: 107 (run 4, Duplicat {107|102}) and 87 (run 8, Duplicat {87|82}). They are listed here, not used: the
  settled file was frozen before this collation.
- **1 Jan 2027: 03-0377 re-made with key v3 and counted**: 57 of 72 cipher words (0.792), `reading/03-0377.md`; the figures in the table above are
  those of key v1.
- **03-0377 is a second copy of the Loss letter read in `../loss-aug1716/` as 03-0399** (file 0399, the chancery copy
  of PR #1585), enciphered afresh: only 24 of about 250 groups line up (`collation/03-0377_vs_03-0399_groups.txt`), yet
  the two decodes give the same French where both have cipher ("peu de fond à faire sur l'amitié de [196]",
  "mécontentement [279]", "la conduite ... [196] ... à l'égard", "desabuser", "conçu ... cet égard"). Two independent
  encipherments decoding to the same text is a check on the key and on both transcriptions.
- **The P.S. of 03-0356 (runs 16-32) is the passage of the training letter 03-0390** (the 29 Aug Duplicat, files
  0390-0391), enciphered afresh (57 groups line up, `collation/03-0356_vs_03-0390_groups.txt`). The decodes agree in
  wording ("brouille les cartes", "de la part des confédérés", "[131] à celle de la république", "les esprits des
  polonois", "eclater par quelque sotise envers ce fbrunau", "grand sangfroid", "ce maudit entretien ... tellement
  altéré", "froid comme de la glace et tremblant des pieds"). Where 03-0356 has inked blots (runs 19-22) the Duplicat
  has the cipher, already read there (Ilgen, les confédérés, le Roi de Prusse, [195]). So that text is not new: this is
  a second encipherment of it. The body of 03-0356 (runs 1-15) corresponds to Duplicat files 0387-0389, not read before.

## The papers in brief (cipher passages; names as the decoding gives them)
Readings with every departure marked: `reading/<doc>.md`. Bracketed numbers are codes key v1 does not value.
- **03-0321, 20 Aug, the rest.** The report that Renne (General Rönne) would join to bring the Confederates to reason
  was put about only to draw [196] into the war; Renne, instead of acting against the Confederates, will pass straight
  through Poland to Mecklenburg, [279] being resolved to have a larger corps there and glad to bring it through Poland on
  the pretext of the troubles there. In Loss's packet Manteuffel found few signs of the peace said to be made, so he
  goes his own way; he used it to bring Count Golovkin ("golloukin") round. [Virmond] is of Ilgen's opinion that [177]
  will not want [196] in Silesia and would rather send some Hungarian regiments than give good words to a prince who
  acts like [196]. P.S.: [279] is in great distrust; "une corde qui nous manquera". The last cipher run comments on the
  clear sentence before it (asking Flemming to guard the Prussian extract, given in confidence): "ie ne dis ceci que pour
  donner le change à ceux qui pourroient intercepter cette lettre", the clear sentence was a decoy for interceptors.
- **03-0356, 29 Aug** (its P.S. was already read as 03-0390; see above). If [196] meddles openly against the Confederates the project fails; [195] is suspected of a
  secret negotiation, with "le tapissier" or with Châteauneuf; Ilgen shows a sudden aversion to Polish affairs and "ce
  b... là" thinks of coming to terms with [215], "sinon à nos dépens, au moins à notre exclusion". P.S. (sent because the
  post left before the letter was all in cipher): since [131] is on the throne the Prussian side had taken the
  republic's part against the kings of Poland and preferred [131]'s friendship to the republic's; this alienated the
  Poles from [196], and the King of Prussia would do ill to embitter them further "dans un tems où ils étoient tous sous
  les armes"; Manteuffel kept "un grand sangfroid", but the "maudit entretien" left him for over an hour "froid comme de
  la glace et tremblant des pieds et des mains".
- **03-0363, copy to Count Werthern [?], 29 Aug.** He has orders to try to obtain cavalry regiments from [196] and doubts
  he will succeed: [196], thinking us in need, may ask hard conditions; the plan to ask the court of Hanover to send
  [480] or [481] cavalry regiments in case of need, and to have them kept ready.
- **03-0368, billet of 29 Aug.** Points to press on the court of Hanover: write repeatedly to [196] and [279]; prepare to
  send [480] or [481] cavalry regiments if needed in Saxony, and order them at once to be ready to march, so that the
  news gets about.
- **03-0377, Loss, Copenhagen, 18 Aug (copy).** Hope of an accommodation at Lublin, above all if [177] made war on [128]
  [167], leaving the Confederates without support; great discontent among the ministers [288] against [196]; [284] said
  in confidence that the conduct [196] held showed how little to build on [196]'s friendship; without it [279] might have
  been easier to persuade to the proposal [449] made.

## Checked on the image and inferred
Checked on the image: every cipher group (two readings; disagreements on crops), the headings, the inked blots (six in
03-0356, runs 14, 19-22 and 32, left out as struck; the second reader did not list the blot of run 14), the clear words
written over two of them ("des Confederez", "le R. de Prusse"), and the later heavy pen strokes, numbered markers and
bars, which run through clear words as well as figures and are not read as cancellations (as in `../manteuffel-aug1716/`).
Run 23 of 03-0356 was transcribed as one run although the clear words "que cy devant elle avoit toujours tenu ce"
(under a later bar) stand between its second line and the top of file 0359R; the groups are as read, only the run division
is wrong, and the decode's letters are unaffected. "fbrunau" stands in both encipherments of the 29 Aug passage and is
not understood here (a hole). Inferred: Renne, Golovkin, Châteauneuf and "le tapissier" are read from the decryption; [Virmond] is from the clear text
before run 6; the identities of the name codes are not given; the clear French was read once, by the first reader, and is
summarised. Run 23 of 03-0356 lies under a later bar: its doubtful groups are holes.

## Who read them before us
No decipherment of the figures is written on these pages and no earlier reading was found (the target's prior-art
searches). The sheet of trial decipherments at files 0361-0362 works on German passages and touches none of these runs.
Dr. Feldman (Kraków, 1925) recovered the main alphabet; the second alphabet was completed in this target.

## Files
- `freeze/`: protocol, manifest, both RFC 3161 queries and replies.
- `transcription/raw/`: the two readings of each paper, and the second reader's first copy of the 20 Aug letter.
- `transcription/settlement/decisions.tsv`; `transcription/<doc>_settled.tsv` (hashes in `SETTLED.sha256`).
- `decryption/<doc>.txt`: the frozen decode, unedited. `SCORES.tsv`: the five scores.
- `reading/<doc>.md`: the cipher passages as French, every departure in square brackets; `count_strict.py`.
- `collation/`: the three comparisons above (`collate.py`). `verify.py`.

OPEN: the two groups the first copy decides (107, 87) are not in the settled file; the name codes 128, 131, 167, 177,
195, 196, 214, 215, 279, 284, 288, 445, 449, 480, 481 stay without values under key v1 here.

**Key v3 (26 Dec 2026).** The readings were re-made with key v3 (`decryption_v3/`, made by `../scripts/decode.py`; the
frozen key v1 output stays in `decryption/`), removing only brackets that key v3 explains (`unbracket_v3.py`).
`python3 count_strict.py` now checks against `decryption_v3/` (its word figures are whitespace tokens). By the
repository's measure (`../scripts/totals.py`): 03-0321 165 of 181, 03-0356 123 of 151, 03-0363 51 of 56, 03-0368 35 of 43
read from the image alone; 12 more words have a doubtful sign of which one shape makes sense and are given as a second
figure (`../context_words.tsv`; `../NOTES.md`, Doubtful signs and Transcription doubts).

# Biglia 1565: a transcription checked on the images, and a reading

Status: read in part, open avenues

Contribution to catalogue 1338 (claim: issue #2538), as asked there: a transcription sent "as a pull request (a
folder under targets/biglia1565/ for your files)". This folder does not change Brice Dudout's files in
`targets/biglia1565/`; the maintainers decide what, if anything, is carried over.

| Document | Cipher words | Exact key outputs that make sense | With the sure word codes | Holes | State |
| --- | ---: | ---: | ---: | ---: | --- |
| Letter 2 | 402 | 293 (72.9%) | 384 (95.5%) | 18 | read |

The read share (the "with the sure word codes" column, measured by `replay.py`) counts a word as read when it is an
exact output of `key.tsv` that makes sense in its sentence, or a word code whose value is sure (several contexts and
the clerk's dot). Everything else is a hole: probable words `{x}`, exact key outputs that make no sense here `[?x]`,
unidentified dotted codes `[99]`, unread words `[...]`. The first figure leaves out the word codes, whose values were
found from the sense (as the owner counted letter 2 on #2538: "280 of 381 sure, or 316 if all nomenclator values
count").

## Files

| File | What it is |
| --- | --- |
| `transcription_letter2.txt` | The digits as written, line by line, checked on the images. `'` after a digit: a dot above it. `~…~` struck by the clerk. `?` a digit not made out. `=` at the end of a line: its last word runs on (15 lines). |
| `key.tsv` | K5d (Brice Dudout's key; letter and syllable values unchanged) plus what this reading adds: the bare consonants 6 and 8 and c/p for 1, the word codes the reading uses, with counts, and three prefix codes. |
| `readings_letter2.tsv` | One row per cipher word: line, digits, dot, the key's output, the reading, its category, where the reading comes from. |
| `decryption_letter2.txt` | The key applied to the transcription, word by word, nothing edited (written by `replay.py --write`). |
| `reading_letter2.md` | The reading, one line per manuscript line, holes marked. |
| `translation_letter2.md` | English translation of the readings, holes kept. |
| `replay.py` | Python 3.9+, standard library only: re-cuts the transcriptions into cipher words and checks every reading against `key.tsv`. |
| `profile_texts.json` | Not a profile: the documents as `outcome.texts` entries (`read_share`, `cipher_words`, `holes`), to copy into the target's `profile.json` if wanted. |

## Replay

```sh
cd targets/biglia1565/gschaer
python replay.py           # checks each letter present, prints the counts
python replay.py --write   # also rewrites the decryption files
```

It prints:

```
letter 2: 402 cipher words, 384 read from the key or a sure word code = 95.5%; 18 holes; 0 errors
```

For every cipher word `replay.py` checks that (1) the transcription, cut by the rules below, gives exactly the
digits, the line and the dot of the readings table; (2) the key output given is one `key.tsv` can make from those
digits; (3) a word marked `certain` is an exact key output (or a dotted prefix code followed by key values); (4) a
word marked `code` is a word code of `key.tsv` with the status `sure` and that value, carries its dot (except 9 = e and
the written 30/40), and has `#value` as its key output.

### Measured, and read by eye

- **Measured** (`replay.py`): the cut into words, that every certain word is an exact output of `key.tsv`, that every
  code counted as read is a sure code of `key.tsv` with its dot, the counts above.
- **Read by eye**: the digits (by a person on the images, below); whether a key output makes sense where it stands, and
  which of the key's outputs is the word (the key often gives several); the values of the word codes, found from the
  sense across both letters (counts and dots in `key.tsv`); the translation. No held-out test is claimed.
- `python docs/_check_reading.py --file` gives a clean share of 0.47 for `reading_letter2.md`, 0.45 for upstream's letter 2 `reading.md`. The readings are line by line, without
  punctuation, in the cipher's spelling (u for v, single consonants), which the period word list partly counts as
  holes; the translations give the sentences.

## The system

- K5d as published: one digit is a vowel (or a bare consonant), two digits a consonant row and a vowel column; `00`
  ends a word and zeros beyond `00` belong to the next word.
- **Bare consonants 1 = c/p, 6 = d/f, 8 = c/b.** Brice Dudout's reading of letter 2 already uses them, as `!c`
  emendations; here they are key values (1 = c/p is added to K5d's 1 = e; 6 and 8 have no single-digit value in K5d).- **Word codes are dotted.** The codes counted as read carry the clerk's dot every time they are read as codes (counts
  in `key.tsv`), except 9 = *e*, never dotted, and 30/40, recognised by their written form (40 is undotted once, 7r35).
 The clerk also dots the special codes 59 *qua*, 69 *que*,
  79 *qui* inside words (*quanto*, *queli*, *Quinto*, *cinque*). A dotted pair with no known value is left as an
  unidentified code (`[99]` at 7v01).
- **Values that differ from K5d's nomenclator notes**: 11 is S.S. (the Pope), not S.M.: all 25 uses read as the Pope
  ("in comissione da S.S.", "autorita di S.S.", "ringratio di novo l'Imperatore S.S."), and 21 is the Emperor
  (*Imperatore*); 3/4 are written 30/40; 79 is *qui*, not *mi*; 1122 (N.S.) is read as 11 + 22; 87 *connubio* is
  counted as sure (3 uses, all dotted; it is the subject of both letters); 45 is *V.S. Ill.ma* and only probable;
  89 is *havere* ("per non havere chi li dia il batesimo"). PR #2540 (agp1p7, Feng-Yi (Hamilton) Wang) found 11/21 and
  the dots on its own.
- **30 questo, 40 quel**: a 3 or 4 followed by three or more zeros keeps one (dotted `30`, `40`, then `00`); so does any
  dotted one-digit word (`90`). A dotted code after `000` keeps the extra zero as written (7v05 `097`).
- **Line ends** are word breaks, except where the last word runs on (`=`); a line ending in 0 followed by a line
  starting with 0 splits the separator over the line end.
- **Struck digits** are dropped; a struck word between two separators leaves one separator (7v18).
- **Slips around l.** Several words read only if the clerk wrote 6 or 5 where the key has 3 (*l*), or 5 for 3 and 3 for 5 (*male* 7r37). They are counted as probable, not read: either the clerk slipped
  or a 3 was misread. The three model transcriptions and the image check agree on the digit each time.
- PR #2540 cites Meister 1906, p. 252, Key 26 of 1565, as a sibling key of the same family; the owner checked it
  there. It was not seen for this folder.

## The documents

Milan, Veneranda Biblioteca Ambrosiana, Trotti 22, fols 6v–7v.

- **Letter 2** (7r33 – 7v23), Vienna, December 1565. The date line reads {cinque} (`14569`, the prefix code 69;
  probable) twice: "a li cinque di decembre del sesanta cinque"; Brice Dudout reads [5] December too. Letter 2 answers
  Rome's cipher reproof of 17 Nov 1565 (Dengel II/5 pp. 17–18) and echoes its words: "mal principio al negociare",
  "restato ofeso", "le due cose … sono ripreso".

## How the transcription was made

1. The lines were cut from the IIIF images (1440×2000) into 216 straightened half-line crops.
2. Three AI models transcribed every crop with no key and no other transcription (Claude Opus 5.5, Claude Sonnet 5.5,
   Claude Fable 5.2). Against Brice Dudout's letter 2 transcription their digit edit rates were 1.95%, 1.56%, 1.43%.
3. A digit-by-digit vote; the 186 places where they disagreed were put to a person on the image (Guillaume Schaer).
4. Every one of the 108 lines was then checked by the same person against the image, on a page that places each digit
   under its ink, with dots, strikes and doubtful signs marked. The decode (K5d) was visible during this check.
5. Signs still in doubt went to a second page with the enlarged image, the decoded context and, from 17 Dec, the
   transcription of PR #2540 where it differs. All are listed below.

### What is not independent

- The key is K5d, Brice Dudout's, published with letter 2; this reading adds values to it but did not rebuild it.
- Letter 2's transcription was compared with his during the vote (step 3) and the line check: for letter 2 this folder
  is a check of the published transcription, not an independent one.
- Where the key gives several outputs, words of his letter 2 reading were preferred (`upstream reading` in the source
  column: 247 words of letter 2).- After 17 Dec PR #2540's transcription was consulted where it differs; at 7r41 its digit was taken after a look at the
  image.

## Comparison with the transcription of PR #2540

PR #2540's transcription was consulted at the places where it differs from this one and each was decided
on the image (see the doubts below, "the two transcriptions differ"). Word counts differ (letter 2: 402 here, 381
upstream, 413 in PR #2540) because of the cut: the 30/40 rule, line ends and run-ons, struck words, codes as words.

The letter 2 reading in https://github.com/prabal-rje/branicki-1757 (`biglia-1565`) works from Brice Dudout's digits
with one letter per digit and no syllables; it was not used.

## Passages that read poorly

These sentences do not build cleanly even where most words are read:
letter 2 7r36 *di dil tosto*, 7r39, 7v01, 7v22–23 (*ccci*, *ccio*).
## Transcription doubts

Each line: the sign, where, what was read, and what settled it. Line-check marks show the sign in its context (`[x]`).

- `4` (dotted) (7r33, `9700[4]5000`) - read: `4`; checked: image, decode; user, reviewers' card
- `5` (7r40, `640[5]5450`) - read: `5`; checked: image, decode; badly written; blotted digit, read 5 (user, 17 Dec): dignata
- `5` (7r40, `7300[5]5170`) - read: `5`; checked: image, decode; badly written; most likely 5 or struck 5 with a better 5 as next char
- `3` (7r41, `2006[3]`) - read: `3`; checked: image, decode; might be a 3
- `7` (7r43, `2654[7]0064`) - read: `7`; checked: image, decode; stain, not a dot (user, 17 Dec); was marked as a faint dot
- `0` (7r45, `7700[0]4345`) - read: `0`; checked: image, decode; badly written
- `7` (7v05, `5544[7]5400`) - read: `7`; checked: image, decode; badly written; might be a 2
- `9` (dotted) (7v05, `5400[9]7003`) - read: `9`; checked: image, decode; user, doubts page: dot present
- `0` (7v07, `0640[0]`) - read: `0`; checked: image, decode; badly written; Might be a 8
- `2` (7v09, `4900[2]4005`) - read: `2`; checked: image, decode; badly written
- `5` (7v19, `72[5]7340`) - read: `5`; checked: image, decode; or 3
- `4` (7v21, `[4]5006`) - read: `4`; checked: image, decode; looks like a 4 sideways (like our x of letter 1)
- `2` (7v23, `0022[2]5545`) - read: `2`; checked: image, decode; badly written
- `3134[9]7004` (7r39) - read: the dot is over this digit; checked: image, decode; which digit carries the dot?
- `2654[7]0064` (7r43) - read: a stain, not a dot; checked: image, decode; which digit carries the dot?
- `45` (7r33) - read: a dot; checked: image, decode; a reading proposed by the reviewers
- `6400[8]9006` (7r33) - read: `89`; checked: image, decode; a reading proposed by the reviewers
- `5` (7r40) - read: `6405545004` (Ours: 640<mark>5</mark>545004); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `2006[3]` (7r41) - read: `0320063`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: theirs fits better (high)
- `2` (7r43) - read: `0047002700127` (Ours: 004700<mark>2</mark>700127); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `500~[7]2567` (7v02) - read: `2725670` (Ours: 2<mark class="gap">‸</mark>725670); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `0` (7v03) - read: `0127700350034` (Ours: 012770<mark>0</mark>350034); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `3400[9]` (7v04) - read: `534009` (Ours: 534009<mark class="gap">‸</mark>); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: both fits better (low)
- `7` (7v05) - read: `0055447540097` (Ours: 005544<mark>7</mark>540097); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `2` (7v06) - read: `0053002100970` (Ours: 005300<mark>2</mark>100970); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); the image has 21 (the Emperor) where upstream and PR #2540 read 11; the sense needs 21; key check: ours fits better (medium)
- `2` (7v09) - read: not settled, kept as transcribed; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540)
- `5` (7v09) - read: `0024005006356` (Ours: 002400<mark>5</mark>006356); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540)
- `3347[0]0240` (7v11) - read: `373347002400` (Ours: 373347<mark class="gap">‸</mark>002400); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `~19~[0]0200` (7v18) - read: `9700002001` (Ours: 9700<mark class="gap">‸</mark>002001); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (medium)
- `2` (7v23) - read: `2300222554500` (Ours: 230022<mark>2</mark>554500); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); the same sign as the 2 at 7v09; key check: ours fits better (high)
- `5400[9]7003` (7v05) - read: a dot; checked: image, decode; a code without its dot?
- `74172524754` (7r33) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `174514147` (7r33) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `2313497` (7r39) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `1726275` (7v06) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `62120872` (7v23) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?

## Remaining gaps

Every hole of the reading, with its digits, its blocker and why it is not read:

- letter 2, 7r33 `45`' {V.S. Ill.ma} (code?) - blocker: open-codes; a code whose value is only probable (few contexts)
- letter 2, 7r36 `20`' {e} (code?) - blocker: open-codes; a code whose value is only probable (few contexts)
- letter 2, 7r36 `643` [?dil] (doubtful) - blocker: workable; exact key output that does not make sense here; piu tosto expected (143)
- letter 2, 7r37 `0552` {male} (probable) - blocker: workable; a slip of the clerk? (3rd digit 5→3); the key needs 0532: "di quanto male potevami avenire" — a 3/5 slip
- letter 2, 7r39 `45`' {V.S. Ill.ma} (code?) - blocker: open-codes; a code whose value is only probable (few contexts)
- letter 2, 7r40 `37345` {uolia} (probable) - blocker: workable; key output, voglia, over uolta: 'tanto per me voglia fare anco questo'
- letter 2, 7r40 `6573` {fare} (probable) - blocker: workable; clerk's slip 3 for 2 or a stray 3
- letter 2, 7v01 `99`' [99] (unread) - blocker: open-codes; dotted pair with no known code value (also 6v19, 6v40)
- letter 2, 7v06 `1726275` {credeua} (probable) - blocker: workable; a slip of the clerk? (6th digit 7→3); the key needs 1726235: "crederia" (17262745) is the alternative
- letter 2, 7v08 `17747` {porta} (probable) - blocker: workable; a slip of the clerk? (7→5); the key needs 17745: "la molta afetione che [S.S.] le porta"; "porto" (I bear) is possible
- letter 2, 7v09 `45`' {V.S. Ill.ma} (code?) - blocker: open-codes; a code whose value is only probable (few contexts)
- letter 2, 7v18 `507725734` {amoreuoli} (probable) - blocker: workable; run over the line end: 507|725734; amoreuoli needs 507723734, the 3 overwritten as 5 at 7v19
- letter 2, 7v20 `92`' {mi} (code?) - blocker: open-codes; a code whose value is only probable (few contexts)
- letter 2, 7v22 `1886` [?ccci] (doubtful) - blocker: workable; exact key output that does not make sense here; a year or a number?
- letter 2, 7v23 `554` [?ani] (doubtful) - blocker: workable; exact key output that does not make sense here; a di expected
- letter 2, 7v23 `14569`' {cinque} (probable) - blocker: workable; 1 c + 4 i + 5 n + 69 que (the special code que-, as 6934 queli in letter 1): the date, 'a li cinque di decembre del sesanta cinque'
- letter 2, 7v23 `14569`' {cinque} (probable) - blocker: workable; 1 c + 4 i + 5 n + 69 que (the special code que-, as 6934 queli in letter 1): the date, 'a li cinque di decembre del sesanta cinque'
- letter 2, 7v23 `10869` [?ccio] (doubtful) - blocker: workable; exact key output that does not make sense here

## Escalation

- [x] siblings: the leaves around the cipher (cc. 6r and 7v) were opened; they hold clear letters of 15 Nov 1565 and
  16 Jan 1566, not a decipherment.
- [x] clear-pages: no interlinear or marginal decipherment on 6v–7v; the clear letters around them were read.
- [x] known-keys: K5d (Brice Dudout); Meister 1906 Key 26 (a sibling key with different pairs, via PR #2540).
- [x] print: Dengel, Nuntiaturberichte II/5, searched: the clear letter of 25 Oct 1565 and Rome's cipher of 17 Nov
  1565; it prints neither cipher letter.
- [x] key-rebuild: K5d extended from what reads (three bare consonants, the word codes from the sense); further key
  changes were tested and none was supported by the text.
- [x] retry: every unread or doubtful word retried with the extended key, its one-digit variants and against the image
  (17 Dec 2026), then regraded.

## Tools

The image crops, the transcription passes, the comparison, the key checks, the translation and the drafting of these
files were done with Claude models (Claude Opus 5.5, Claude Sonnet 5.5, Claude Fable 5.2) in Claude Code. Every digit
was checked on the image by Guillaume Schaer, who also settled every doubt listed above.

## Images

Università Cattolica digital library, IIIF manifest of Trotti 22 ("No Downloadable", no licence; not copied here).
The pages were viewed through its IIIF image service and read with the AI models above.

## Credit

Guillaume Schaer (GitHub: gschaer)

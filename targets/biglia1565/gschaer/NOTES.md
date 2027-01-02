# Biglia 1565: a transcription checked on the images (letter 1 made independently of Brice Dudout's), and a reading

Status: read in part, open avenues

Contribution to catalogue 1338 (claim: issue #2538), as asked there: a transcription sent "as a pull request (a
folder under targets/biglia1565/ for your files)". This folder does not change Brice Dudout's files in
`targets/biglia1565/`; the maintainers decide what, if anything, is carried over.

**Letter 1 is in a separate commit.** Brice Dudout's reading of letter 1 is not published, and the owner said on
#2540 that letter 1 stays out of the repository until he agrees. The second commit of this pull request adds
everything about letter 1 (its five files, its rows below, its doubts and gaps, its counts in `key.tsv`); the first
commit is letter 2 alone and is complete without it (`replay.py` checks the letters whose files are present).

| Document | Cipher words | Exact key outputs that make sense | With the sure word codes | Holes | State |
| --- | ---: | ---: | ---: | ---: | --- |
| Letter 1 | 787 | 568 (72.2%) | 726 (92.2%) | 61 | read in part |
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
| `transcription_letter2.txt`, `transcription_letter1.txt` | The digits as written, line by line, checked on the images. `'` after a digit: a dot above it. `~…~` struck by the clerk. `?` a digit not made out. `x` a sign like a 4 turned 45° (7r01, 7r19). `=` at the end of a line: its last word runs on (30 lines). |
| `key.tsv` | K5d (Brice Dudout's key; letter and syllable values unchanged) plus what this reading adds: the bare consonants 6 and 8 and c/p for 1, the word codes the reading uses, with counts, and three prefix codes. |
| `readings_letter2.tsv`, `readings_letter1.tsv` | One row per cipher word: line, digits, dot, the key's output, the reading, its category, where the reading comes from. |
| `decryption_letter2.txt`, `decryption_letter1.txt` | The key applied to the transcription, word by word, nothing edited (written by `replay.py --write`). |
| `reading_letter2.md`, `reading_letter1.md` | The reading, one line per manuscript line, holes marked. |
| `translation_letter2.md`, `translation_letter1.md` | English translation of the readings, holes kept. |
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
letter 1: 787 cipher words, 726 read from the key or a sure word code = 92.2%; 61 holes; 0 errors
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
- `python docs/_check_reading.py --file` gives a clean share of 0.47 for `reading_letter1.md`, 0.47 for `reading_letter2.md`, 0.45 for upstream's letter 2 `reading.md`. The readings are line by line, without
  punctuation, in the cipher's spelling (u for v, single consonants), which the period word list partly counts as
  holes; the translations give the sentences.

## The system

- K5d as published: one digit is a vowel (or a bare consonant), two digits a consonant row and a vowel column; `00`
  ends a word and zeros beyond `00` belong to the next word.
- **Bare consonants 1 = c/p, 6 = d/f, 8 = c/b.** Brice Dudout's reading of letter 2 already uses them, as `!c`
  emendations; here they are key values (1 = c/p is added to K5d's 1 = e; 6 and 8 have no single-digit value in K5d).
  Example: 7r05 `15672` *padre*, with 1 = p.
- **Word codes are dotted.** The codes counted as read carry the clerk's dot every time they are read as codes (counts
  in `key.tsv`), except 9 = *e*, never dotted, and 30/40, recognised by their written form (40 is undotted once, 7r35).
  An undotted 97 at 7r26 reads *che* by K5d's own value. The clerk also dots the special codes 59 *qua*, 69 *que*,
  79 *qui* inside words (*quanto*, *queli*, *Quinto*, *cinque*). A dotted pair with no known value is left as an
  unidentified code (`[99]` at 7v01, 6v19, 6v40; `[37]`, `[56]`).
- **Values that differ from K5d's nomenclator notes**: 11 is S.S. (the Pope), not S.M.: all 25 uses read as the Pope
  ("in comissione da S.S.", "autorita di S.S.", "ringratio di novo l'Imperatore S.S."), and 21 is the Emperor
  (*Imperatore*); 3/4 are written 30/40; 79 is *qui*, not *mi*; 1122 (N.S.) is read as 11 + 22; 87 *connubio* is
  counted as sure (3 uses, all dotted; it is the subject of both letters); 45 is *V.S. Ill.ma* and only probable;
  89 is *havere* ("per non havere chi li dia il batesimo"). PR #2540 (agp1p7, Feng-Yi (Hamilton) Wang) found 11/21 and
  the dots on its own.
- **30 questo, 40 quel**: a 3 or 4 followed by three or more zeros keeps one (dotted `30`, `40`, then `00`); so does any
  dotted one-digit word (`90`). A dotted code after `000` keeps the extra zero as written (7v05 `097`).
- **Line ends** are word breaks, except where the last word runs on (`=`); a line ending in 0 followed by a line
  starting with 0 splits the separator over the line end (7r07/7r08).
- **Struck digits** are dropped; a struck word between two separators leaves one separator (7v18, 6v41).
- **Slips around l.** Several words read only if the clerk wrote 6 or 5 where the key has 3 (*l*): 6v13–6v28
  "da/de/di" for "la/le/li", *nela* 6v44 and others, or 5 for 3 and 3 for 5 (*male* 7r37). They are counted as probable, not read: either the clerk slipped
  or a 3 was misread. The three model transcriptions and the image check agree on the digit each time.
- PR #2540 cites Meister 1906, p. 252, Key 26 of 1565, as a sibling key of the same family; the owner checked it
  there. It was not seen for this folder.

## The documents

Milan, Veneranda Biblioteca Ambrosiana, Trotti 22, fols 6v–7v.

- **Letter 1** (6v01 – 7r27) is the report on Biglia's audience with the Emperor about the *connubio* (the marriage
  of priests). Dengel, *Nuntiaturberichte aus Deutschland* II/5, p. 19, prints Biglia's clear letter to Borromeo of
  25 Oct 1565 (Ambrosiana F. 106 inf., fol. 216) on the same audience, which says the full account goes "all'Ill.mo
  cardinale d'Alta Emps". Letter 1 is very probably that report, of about 25 Oct 1565, though the register copies it
  after a clear letter of 15 Nov. Of 15 phrases of the clear letter, 11 agree with the reading, 2 agree in sense, 1 is
  compatible, 1 has no parallel, none contradicts. The agreement is partly circular: the clear letter was read before
  some choices among key outputs, and it helped choose *soministri*, *dia*, *man*, *li* (6v18), *iscusando*,
  *caluina*, *cresce* and *dauila*.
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
  column: 247 words of letter 2, 212 of letter 1). Brice Dudout's letter 1 was never seen.
- Dengel's clear letter helped choose some words of letter 1 (above).
- After 17 Dec PR #2540's transcription was consulted where it differs; at 8 of 42 places its digit was taken after a
  look at the image (6v07, 6v10, 6v21, 7r06, 7r13, 7r22, 7r24, 7r41).
## Comparison with the transcription of PR #2540

The two transcriptions agree on 6,926 digits and differ at 42 places (about 67 digits); dots: 219 marked by both, 24
only here, 12 only there. Each place was decoded both ways and looked at again on the image: 26 kept as here, 8 taken
from PR #2540, 2 read otherwise (7r17 `?` = 5; 6v20 an overwritten sign, probably 11), 6 not settled. Their recurrent
differences: struck digits kept (5 places, none reads), the second `0` of a separator read as 6 (6 places, none
reads), the `x` sign read as 8 (7r01, 7r19, where the key wants a 4). Word counts differ (letter 2: 402 here, 381
upstream, 413 in PR #2540) because of the cut: the 30/40 rule, line ends and run-ons, struck words, codes as words.

The letter 2 reading in https://github.com/prabal-rje/branicki-1757 (`biglia-1565`) works from Brice Dudout's digits
with one letter per digit and no syllables; it was not used.

## Passages that read poorly

These sentences do not build cleanly even where most words are read:
letter 1 6v02–03 *conti la* (the sense wants *contenta*), 6v08 *satto*, 6v12 *sa arischio*, 6v18 *era da man*, 6v19,
6v22, 6v31–33 (the worst, around the unread 6v32), 6v40, 6v45 (a *non* missing), 7r06–08, 7r12, 7r14;
letter 2 7r36 *di dil tosto*, 7r39, 7v01, 7v22–23 (*ccci*, *ccio*). Letter 1 has *quatro mila fanti …
tre mila cavali* (7r16) where letter 2 and Rome's reply have 2,000 horse.

## Transcription doubts

Each line: the sign, where, what was read, and what settled it. Line-check marks show the sign in its context (`[x]`).

- `7` (6v04, `5001[7]2477`) - read: `7`; checked: image, decode; struck
- `1` (6v04, `5001[1]0019`) - read: `1`; checked: image, decode; badly written
- `7` (6v05, `2[7]2400`) - read: `7`; checked: image, decode; could be a 2
- `3` (6v05, `6400[3]0007`) - read: `3`; checked: image, decode; dot above struck
- `5` (6v07, `4004[5]0070`) - read: `5`; checked: image, decode; badly written
- `5` (6v09, `3500[5]0065`) - read: `5`; checked: image, decode; badly written
- `5` (dotted) (6v10, `3700[5]9547`) - read: `5`; checked: image, decode; dot over the digit before (user, doubts page)
- `7` (6v10, `0534[7]7445`) - read: `7`; checked: image, decode; badly written
- `0` (6v11, `0767[0]0234`) - read: `0`; checked: image, decode; badly written
- `0` (6v11, `7670[0]2346`) - read: `0`; checked: image, decode; maybe struck?
- `0` (6v17, `0500[0]5`) - read: `0`; checked: image, decode; badly written
- `0` (6v18, `0049[0]0890`) - read: `0`; checked: image, decode; could be a 6
- `5` (6v19, `2704[5]4247`) - read: `5`; checked: image, decode; badly written
- `0` (dotted) (6v19, `9003[0]`) - read: `0`; checked: image, decode; might be a stain not a dot above
- `4` (dotted) (6v20, `2400[4]0037`) - read: `4`; checked: image, decode; written over; badly written; Either this is a 4 overwritten or it's a blackened 2 followed by a 4
- `7` (6v21, `7400[7]2026`) - read: `7`; checked: image, decode; badly written; Probably a 7
- `5` (6v21, `3733[5]4427`) - read: `5`; checked: image, decode; added above. clerk might have forgotten it and got back to it
- `4` (6v24, `1724[4]3400`) - read: `4`; checked: image, decode; written over
- `1` (6v27, `1752[1]2545`) - read: `1`; checked: image, decode; there's a 2 above that 1
- `2` (6v27, `7521[2]5450`) - read: `2`; checked: image, decode; there's a 5 above that 4
- `0` (6v29, `3470[0]2004`) - read: `0`; checked: image, decode; looks more like a 0 than a 6
- `7` (6v30, `4554[7]`) - read: `7`; checked: image, decode; badly written; probably a 7. unsure
- `3` (6v32, `1100[3]4003`) - read: `3`; checked: image, decode; written over; was probably a 6 replaced by a 3
- `3` (6v32, `8900[3]4001`) - read: `3`; checked: image, decode; dot above is faint. smaller than usual dots. maybe a stain (user, doubts page)
- `7` (6v33, `5556[7]0053`) - read: `7`; checked: image, decode; could be a 2 (not likely)
- `7` (6v33, `3003[7]0005`) - read: `7`; checked: image, decode; written over; could be a struck 2
- `0` (6v34, `0623[0]0127`) - read: `0`; checked: image, decode; there's a mark above. smaller than the usual dots. probably a stain
- `7` (6v36, `6322[7]7005`) - read: `7`; checked: image, decode; very faint
- `9` (dotted) (6v38, `7700[9]7003`) - read: `9`; checked: image, decode; dotted 9 of 97 (che); was read 3 (user, doubts page 17 Dec: 3521577 00 9•7)
- `0` (6v42, `0053[0]0645`) - read: `0`; checked: image, decode; could be a 6 (unlikely)
- `1` (dotted) (6v43, `9700[1]1`) - read: `1`; checked: image, decode; dot above might be a bad stain. it's less round than the other dots. it could also be on the next 1
- `x` (7r01, `2725[x]2404`) - read: `x`; checked: image, decode; probably a struck 2
- `3` (7r02, `9700[3]2`) - read: `3`; checked: image, decode; unsure about dot above stain (user, doubts page)
- `2` (7r03, `4674[2]0050`) - read: `2`; checked: image, decode; badly written; maybe struck
- `0` (7r03, `3500[0]4735`) - read: `0`; checked: image, decode; badly written; more likely a 6 than a 8
- `6` (7r05, `4200[6]5340`) - read: `6`; checked: image, decode; badly written
- `6` (7r05, `0015[6]7200`) - read: `6`; checked: image, decode; badly written
- `3` (7r06, `9400[3]4007`) - read: `3`; checked: image, decode; badly written
- `9` (dotted) (7r10, `0500[9]7002`) - read: `9`; checked: image, decode; badly written
- `0` (7r10, `0097[0]0220`) - read: `0`; checked: image, decode; more likely 0 than 6
- `2` (dotted) (7r14, `7200[2]1009`) - read: `2`; checked: image, decode; user, doubts page: dot present
- `7` (dotted) (7r14, `0900[7]9006`) - read: `7`; checked: image, decode; user, reviewers' card
- `0` (7r15, `7700[0]4350`) - read: `0`; checked: image, decode; badly written; unsure
- `5` (7r17, `2447[5]2006`) - read: `5`; checked: image, decode; probably struck
- `3` (7r18, `4700[3]5001`) - read: `3`; checked: image, decode; badly written
- `6` (7r18, `6500[6]5720`) - read: `6`; checked: image, decode; written over; a 5 overwritten as 6 (user, 17 Dec): fare
- `x` (7r19, `7425[x]2005`) - read: `x`; checked: image, decode; badly written; probably struck 2
- `9` (dotted) (7r21, `900[9]7006`) - read: `9`; checked: image, decode; or a 7 turned into a 9
- `7` (7r22, `5934[7]0017`) - read: `7`; checked: image, decode; badly written
- `0` (7r26, `[0]1574`) - read: `0`; checked: image, decode; badly written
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
- `9004[0]0065` (6v04) - read: not settled, kept as transcribed; checked: image, decode; which digit carries the dot?
- `4003[0]0075` (6v05) - read: not settled, kept as transcribed; checked: image, decode; which digit carries the dot?; there's a struck dot over the 3 and a dot over the first 0
- `7005[9]5470` (6v10) - read: the dot is over the digit before; checked: image, decode; which digit carries the dot?; digit before could be argued
- `0640[0]11` (6v10) - read: the dot is over the digit after; checked: image, decode; which digit carries the dot?; dot is over the 1
- `5742[9]7700` (6v13) - read: the dot is over this digit; checked: image, decode; which digit carries the dot?
- `9003[0]002` (6v14) - read: not settled, kept as transcribed; checked: image, decode; which digit carries the dot?; first 0
- `54450511` (6v32) - read: the dot is over this digit; checked: image, decode; which digit carries the dot?
- `7700[9]7003` (6v38) - read: not settled, kept as transcribed; checked: image, decode; which digit carries the dot?; over the 3, but i'm not sure it's a 3
- `0055[9]7750` (6v45) - read: not settled, kept as transcribed; checked: image, decode; which digit carries the dot?
- `3134[9]7004` (7r39) - read: the dot is over this digit; checked: image, decode; which digit carries the dot?
- `2654[7]0064` (7r43) - read: a stain, not a dot; checked: image, decode; which digit carries the dot?
- `62` (6v16) - read: `62` (62 (de, as read now)); checked: image, decode; a reading proposed by the reviewers
- `22134154` (6v41) - read: `22134154` (2 (esplicai, as read now)); checked: image, decode; a reading proposed by the reviewers
- `89` (6v45) - read: `89` (89 havere (as read now)); checked: image, decode; a reading proposed by the reviewers
- `842` (7r07) - read: `0` (0 (as transcribed)); checked: image, decode; a reading proposed by the reviewers
- `79` (7r14) - read: a dot; checked: image, decode; a reading proposed by the reviewers
- `45` (7r33) - read: a dot; checked: image, decode; a reading proposed by the reviewers
- `6400[8]9006` (7r33) - read: `89`; checked: image, decode; a reading proposed by the reviewers
- `7500[6]5` (6v11) - read: a dot; checked: image, decode; dot or stain on a usually undotted word?
- `2400[4]0037` (6v20) - read: a dot; checked: image, decode; dot or stain on a usually undotted word?; could it be 14 with the 1 dotted? or 24?
- `56` (6v22) - read: a dot; checked: image, decode; dot or stain on a usually undotted word?
- `8900[3]4001` (6v32) - read: a stain, not a dot; checked: image, decode; dot or stain on a usually undotted word?; might be a stain
- `37` (6v33) - read: not settled, kept as transcribed; checked: image, decode; dot or stain on a usually undotted word?; it's not 37... looks like a 7 that was turned into a 3 followed by a large digit. maybe struck
- `9700[3]2` (7r02) - read: a stain, not a dot; checked: image, decode; dot or stain on a usually undotted word?
- `3500[9]` (7r12) - read: a dot; checked: image, decode; dot or stain on a usually undotted word?; Similar to 30/40. this is 90 with dotted 9
- `6400[4]` (7r23) - read: a dot; checked: image, decode; dot or stain on a usually undotted word?
- `1` (6v02) - read: `00490017544` (Ours: 004900<mark>1</mark>7544); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: neither fits better (low)
- `2` (6v04) - read: not settled, kept as transcribed; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); both readings could be possible
- `1` (6v04) - read: `0050011001900` (Ours: 005001<mark>1</mark>001900); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540)
- `2` (6v05) - read: not settled, kept as transcribed; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); both are possible
- `4?~4[0]2` (6v05) - read: not settled, kept as transcribed; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540)
- `4004[5]0070` (6v07) - read: `7340045007054`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: theirs fits better (high)
- `0534[7]7445` (6v10) - read: `3005347744500`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: theirs fits better (high)
- `0` (6v14) - read: `1200640005542` (Ours: 120064<mark>0</mark>005542); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `4` (6v20) - read: `yes it could be 11`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (low)
- `7400[7]2026` (6v21) - read: `3474007202644`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: theirs fits better (high)
- `25` (6v27) - read: `01752125450017` (Ours: 017521<mark>25</mark>450017); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (medium)
- `0` (6v29) - read: `0434700200450` (Ours: 043470<mark>0</mark>200450); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `7` (6v36) - read: `0063227700523` (Ours: 006322<mark>7</mark>700523); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); yes the 7 is very faint; key check: ours fits better (low)
- `0` (6v38) - read: `2157700970034` (Ours: 215770<mark>0</mark>970034); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `0` (6v39) - read: `5570090003414` (Ours: 557009<mark>0</mark>003414); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `407~[0]0500` (6v41) - read: not settled, kept as transcribed; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); tricky. but I still prefer ours here; key check: ours fits better (high)
- `0` (7r01) - read: `0623500255450` (Ours: 062350<mark>0</mark>255450); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); the 00 that look like a 06 are actually quite different than the big 6
- `x` (7r01) - read: `022725x240400` (Ours: 022725<mark>x</mark>240400); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); basically that would be a 4 rotated by 45°
- `0` (7r03) - read: `4235000473572` (Ours: 423500<mark>0</mark>473572); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `4500[5]3500` (7r06) - read: `0245005350094`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540)
- `3` (7r06) - read: `0094003400700` (Ours: 009400<mark>3</mark>400700); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540)
- `0` (7r08) - read: `2434700523004` (Ours: 243470<mark>0</mark>523004); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `0064[7]` (7r13) - read: `7700647`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: theirs fits better (high)
- `5` (7r17) - read: `23244752`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: neither fits better (medium)
- `6` (7r18) - read: `0065006572005` (Ours: 006500<mark>6</mark>572005); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: ours fits better (high)
- `x` (7r19) - read: not settled, kept as transcribed; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: neither fits better (high)
- `[5]0017` (7r22) - read: `4040035001770`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540); key check: theirs fits better (high)
- `0` (7r24) - read: `1754200554853` (Ours: 175420<mark>0</mark>554853); checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540)
- `5077[2]0090` (7r24) - read: `005077200900`; checked: image, decode, transcription (PR #2540); the two transcriptions differ (PR #2540)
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
- `7200[2]1009` (7r14) - read: a dot; checked: image, decode; a code without its dot?
- `97` (7r26) - read: no dot; checked: image, decode; a code without its dot?
- `5400[9]7003` (7v05) - read: a dot; checked: image, decode; a code without its dot?
- `8400[5]3642` (6v01) - read: `53642585`; checked: image, decode; a word that does not read
- `2100[2]2172` (6v01) - read: not settled, kept as transcribed; checked: image, decode; a word that does not read; image shows 22172434 but maybe the clerk did a mistake
- `8700[4]2132` (6v02) - read: not settled, kept as transcribed; checked: image, decode; a word that does not read
- `7700[6]5343` (6v04) - read: `653435`; checked: image, decode; a word that does not read
- `1900[7]1752` (6v04) - read: `71752724`; checked: image, decode; a word that does not read
- `122053552` (6v05) - read: `122053552` (As transcribed: 122053552); checked: image, decode; a word that does not read
- `3000[7]522~` (6v05) - read: not settled, kept as transcribed; checked: image, decode; a word that does not read; with the struck part could it be 07522402?
- `3200[2]2484` (6v08) - read: not settled, kept as transcribed; checked: image, decode; a word that does not read; maybe an extra four was added?
- `5400[6]5423` (6v08) - read: not settled, kept as transcribed; checked: image, decode; a word that does not read; maybe 854232?
- `3700[2]7045` (6v11) - read: `2704512`; checked: image, decode; a word that does not read
- `[5]7429` (6v13) - read: `5742977`; checked: image, decode; a word that does not read
- `2300[1]5055` (6v13) - read: `150552207`; checked: image, decode; a word that does not read
- `[3]5705` (6v14) - read: `357050545`; checked: image, decode; a word that does not read
- `6200[2]7177` (6v16) - read: `271772`; checked: image, decode; a word that does not read
- `1900[0]4457` (6v16) - read: not settled, kept as transcribed; checked: image, decode; a word that does not read; three zeros before the word; the previous word is probably 190, not 19
- `0400[3]7045` (6v20) - read: `37045`; checked: image, decode; a word that does not read
- `3400[3]5` (6v38) - read: `3521577009*7`; checked: image, decode; a word that does not read
- `5700[7]4674` (7r03) - read: `246742`; checked: image, decode; a word that does not read
- `3500[0]4735` (7r03) - read: `0473572`; checked: image, decode; a word that does not read
- `1773262` (6v12) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `2517502544` (6v19) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `177326272` (6v23) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `1773424752` (6v30) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?; prouisione or provisione?
- `27175` (6v31) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `1773262567` (6v35) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `177172447` (6v42) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `1776447` (6v45) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `15672` (7r05) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `17362542` (7r07) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `17362542` (7r09) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `17451414` (7r11) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `174244554` (7r11) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `1726272` (7r21) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `177172447` (7r23) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `74172524754` (7r33) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `174514147` (7r33) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `2313497` (7r39) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `1726275` (7v06) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?
- `62120872` (7v23) - read: no 0 after the 1; checked: image, decode; is there a 0 after this 1?

## Remaining gaps

Every hole of the reading, with its digits, its blocker and why it is not read:

- letter 1, 6v01 `284` {ebi} (probable) - blocker: workable; "ieri ebi audiencia", over sei
- letter 1, 6v02 `17544` [?conti] (doubtful) - blocker: workable; exact key output that does not make sense here; the sense wants consentiua/contenta
- letter 1, 6v04 `625` {don} (probable) - blocker: workable; a slip of the clerk? (2→7); the key needs 675: "don Pietro d'Avila"
- letter 1, 6v04 `172477` {pietro} (probable) - blocker: workable; a slip of the clerk? (2nd digit 7→4); the key needs 142477: a 4/7 exchange
- letter 1, 6v05 `122053552` [...] (unread) - blocker: workable; no key output reads
- letter 1, 6v08 `654232` {fatele} (probable) - blocker: workable; chosen by the sense over the key output datele
- letter 1, 6v08 `25447` [?satto] (doubtful) - blocker: workable; exact key output that does not make sense here; a verb is missing (entrò?)
- letter 1, 6v09 `8237` {celo} (probable) - blocker: workable; zelo, over belo
- letter 1, 6v09 `073235` {moueua} (probable) - blocker: workable; chosen by the sense over the key output voleva
- letter 1, 6v11 `65`' {Germania} (code?) - blocker: open-codes; a code whose value is only probable (few contexts)
- letter 1, 6v12 `25` [?sa] (doubtful) - blocker: workable; exact key output that does not make sense here; sta expected
- letter 1, 6v13 `6572` {dare} (probable) - blocker: workable; chosen by the sense over the key output fare (only at 6v13)
- letter 1, 6v13 `65` {la} (probable) - blocker: workable; a slip of the clerk? (6→3); the key needs 35: "che la calvina"
- letter 1, 6v14 `357050545` {largata} (probable) - blocker: workable; clerk's repetition of 05 (larga-ga-ta); 3570545 = largata, with the 'a' ending 6v13: a|largata = allargata, 'la calvina e ogni tanto allargata e cresce di maniera che tutte l'altre supera'
- letter 1, 6v15 `7705` {roma} (probable) - blocker: workable; chosen by the sense over the key output ora
- letter 1, 6v16 `271772` {socore} (probable) - blocker: workable; key output: soccorre
- letter 1, 6v18 `055` {man} (probable) - blocker: workable; Dengel "dalle mani del diavolo"
- letter 1, 6v18 `64` {li} (probable) - blocker: workable; a slip of the clerk? (6→3); the key needs 34: "per non havere chi li dia" (Dengel "chi gli dia")
- letter 1, 6v19 `645` {dia} (probable) - blocker: workable; Dengel "chi gli dia il batesimo", over fin
- letter 1, 6v19 `46` {il} (probable) - blocker: workable; a slip of the clerk? (6→3); the key needs 43: "il batesimo"
- letter 1, 6v19 `99`' [99] (unread) - blocker: open-codes; dotted pair with no known code value (also 6v40, 7v01)
- letter 1, 6v20 `4`' {S.S.} (probable) - blocker: workable; the dotted sign is overwritten and could be 11 (S.S.) rather than 4 (quel); "dal quale retirandosi S.S. voglia almeno proporli altri remedii"
- letter 1, 6v20 `37045` {uogia} (probable) - blocker: workable; on the image: the 6 is a 0 (37045); uogia = voglia: 'dal quale retirandosi, quel voglia almeno proporli altri remedii'
- letter 1, 6v21 `32275` {usera} (probable) - blocker: workable; chosen by the sense over the key output veera
- letter 1, 6v22 `56`' [56] (unread) - blocker: open-codes; dotted pair with no known code value
- letter 1, 6v22 `64` {li} (probable) - blocker: workable; a slip of the clerk? (6→3); the key needs 34: same sentence; 145145 "piacia" stands
- letter 1, 6v24 `57`' {monsignor di} (code?) - blocker: open-codes; a code whose value is only probable (few contexts)
- letter 1, 6v24 `034` {gui} (probable) - blocker: workable; Gui|ciardino split over the line end (same digits as 6v39)
- letter 1, 6v25 `14576457` {ciardino} (probable) - blocker: workable; Gui|ciardino split over the line end
- letter 1, 6v27 `175221272` {conoscere} (probable) - blocker: workable; a slip of the clerk? (3rd code 2→7); the key needs 175721272: "come ha loro fatto conoscere"
- letter 1, 6v27 `175212545` {conscenta} (probable) - blocker: workable; conscientia in the clerk's spelling (co n s ce n ta), with the '25' written above the line (seen on the image)
- letter 1, 6v28 `65` {la} (probable) - blocker: workable; a slip of the clerk? (6→3); the key needs 35: "per la devotione e obligo"
- letter 1, 6v28 `785407` {obligo} (probable) - blocker: workable; clerk's slip, a clear 5 for 3 (783407)
- letter 1, 6v28 `6232` [?dele] (doubtful) - blocker: workable; exact key output that does not make sense here; dangling
- letter 1, 6v31 `17334` {populi} (probable) - blocker: workable; a slip of the clerk? (a 1 missing); the key needs 171334: "tanto male sopra di questi populi in dano di tante anime"; "colui" gives no sense
- letter 1, 6v31 `6557` {dano} (probable) - blocker: workable; chosen by the sense over the key output faar
- letter 1, 6v31 `07` [?vo] (doubtful) - blocker: workable; exact key output that does not make sense here; before the unread 6v32
- letter 1, 6v32 `54450511`' [...] (unread) - blocker: workable; no key output reads
- letter 1, 6v32 `1352572` {pensare} (probable) - blocker: workable; clerk's slip 3 for 2 (1252572): 'S.S. li voglia pensare e havere li consideratione'
- letter 1, 6v33 `37`' [37] (unread) - blocker: open-codes; dotted pair with no known code value
- letter 1, 6v34 `055462547` {manifesto} (probable) - blocker: workable; clerk's slip: the image shows a clear 5 (n) where manifesto needs 2 (s, 0554622 47); 'del pericolo manifesto che si vede'. As written: manifento. The checker's 055402547 (6 read as 0) gives only mantenir, which does not fit
- letter 1, 6v37 `377` {lor} (probable) - blocker: workable; chosen by the sense over the key output loo
- letter 1, 6v37 `55472` {altre} (probable) - blocker: workable; a slip of the clerk? (2nd digit 5→3); the key needs 53472: "Altre ragioni dise Imperatore" — a 3/5 slip
- letter 1, 6v38 `3521577` {lascarò} (probable) - blocker: workable; on the image: 3521577 00 9•7; key output la-s-ca-ro = lascerò ('le quali lascarò che li nuntii sudetti … ne diano a S.S. piena relatione')
- letter 1, 6v39 `64557` {diano} (probable) - blocker: workable; chosen by the sense over the key output finno
- letter 1, 6v40 `9904`' [99]mi (unread) - blocker: open-codes; dotted pair with no known code value: 99 + 04 mi
- letter 1, 6v40 `52245` {maesta} (probable) - blocker: workable; a slip of the clerk? (leading 0 lost); the key needs 052245: a zero taken by the separator
- letter 1, 6v44 `5255` {nela} (probable) - blocker: workable; clerk's slip 5 for 3 (n for l; key 5235): 'fidava assai nela prudencia e valore di Imperatore e nela grande autorita e potere che tiene'
- letter 1, 6v44 `075362` {grande} (probable) - blocker: workable; clerk's slip 3 for 5 (l for n; key 075562), next to the mirror slip in nela
- letter 1, 6v45 `89`' [?havere] (doubtful) - blocker: workable; exact key output that does not make sense here: dotted 89 (havere) where the sense wants non (49); the image shows 89 (seen on the image)
- letter 1, 7r01 `22725x2404` {serenisimi} (probable) - blocker: workable; the x sign read as 4 (2272542404); the checker sees no 4 but the same sign as at 7r19, where 4 also gives the word (potente); without it nothing reads
- letter 1, 7r07 `842` [?bis] (doubtful) - blocker: workable; exact key output that does not make sense here; bisognaua would need 842705535, the image shows 0 (seen on the image)
- letter 1, 7r08 `5535` [?aala] (doubtful) - blocker: workable; exact key output that does not make sense here; see 7r07
- letter 1, 7r10 `4374` {tuti} (probable) - blocker: workable; a slip of the clerk? (3rd digit 7→4); the key needs 4344: "se tuti li principi cristiani"
- letter 1, 7r12 `90`' {e?} (code?) - blocker: open-codes; a code whose value is only probable (few contexts)
- letter 1, 7r12 `17524345745` {consiliaria} (probable) - blocker: workable; the sense is to be checked
- letter 1, 7r19 `17425x2` {potente} (probable) - blocker: workable; the x sign read as 4 (1742542): the same sign as at 7r01 (serenisimi); a sideways 4?
- letter 1, 7r20 `21275` {spera} (probable) - blocker: workable; chosen by the sense over the key output eeera
- letter 1, 7r22 `59347`' [?quauto] (doubtful) - blocker: workable; exact key output that does not make sense here; quanto needs 59547
- letter 1, 7r23 `45`' {V.S. Ill.ma} (code?) - blocker: open-codes; a code whose value is only probable (few contexts)
- letter 1, 7r25 `7421724` {rispose} (probable) - blocker: workable; a slip of the clerk? (last 4→2); the key needs 7421721: the Emperor answers: "rispose che questo non li era novo"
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

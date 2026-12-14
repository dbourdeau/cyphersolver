# Gustaf Lilliecrona at Czehryn (Chyhyryn) to Charles X Gustav, June-July 1657: a Swedish letter cipher of 1-109, key recovered blind (Riksarkivet 40006078)

Status: in progress (key recovered from the ciphertext alone by the contributor, with zero glosses; replayed here; the
decode cut into words and counted: 778 of 1,075 cipher words read, 72.4%; read in part, with workable gaps)

Stockholm, Riksarkivet, *Diplomatica Muscovitica, Diplomatica Cosacica*, SE/RA/2113/2113.2/1a (1654-1721), image series
40006078 (manifest `https://lbiiif.riksarkivet.se/arkis!40006078/manifest`, which answers without a login). Twenty pages of
letters from Gustaf Lilliecrona, Swedish envoy at Bohdan Chmielnicki's seat at Czehryn (Chyhyryn), June-July 1657
(images 069, 071, 074, 075, 077, 087-092, 096, 098, 099, 101, 102, 104, 105, 108, 110; page numbers are the image numbers).
Clear Swedish text with cipher passages of numbers 1-109 written in the lines; a chancery hand has glossed some of the
cipher runs (217 of the 227 runs carry a gloss, often partial and often guessed; 10 carry none). No images
are published here; link the Riksarkivet viewer.

| part | runs | cipher groups (measured) | words cut here |
|---|---|---|---|
| 20 pages, 069-110 | 227 | 5,711 | 1,075 |

Measured with `docs/_check_profile.py --measure --digits` on `transcription.txt` (one line per cipher run, the CH groups
of his corpus D in file order; unsure groups such as `37?` counted as written, four `??` not counted).

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026**, with the Zenodo deposit
10.5281/zenodo.24869549 (CC BY 4.0). The data files are in `research/kvant_zenodo_2026-12-05/lilliecrona1657/` (corpus D
as 20 page files, the locked plan, `blind.log`, `resultat.json` with the key; SHA-256 list there). His PDF report and
solver were not kept or run. The target folder was made on 11 Dec 2026 from an own replay of his files.

## What the contributor reports (his figures)

- Plan locked 4 Dec 2026, before any solver run. Corpus D: 5,711 number tokens (5,708 within 1-109, three above 120), 97
  distinct, IC 0.0322; language 17th-century Swedish (his `sv17` 5-gram model).
- A fully blind homophonic solve (no fixed symbols, the gloss column not read): 3.549 bits per character against 50
  shuffled-ciphertext null runs, median 5.71, best 5.64 (z +81.1); both seeds give the same key.
- Gate B, the check against the chancery glosses: 217 glossed blocks decoded with the blind key, mean similarity 0.6622
  against 20 frequency-matched null keys (0.2152 +- 0.0464, max 0.3186).
- Structure: three homophone series of the Swedish alphabet with a period of about 37 (8 = e, 10 = r, 17 = i, 6 = s,
  12 = d, 9 = l, 4 = f in the first series); the low numbers 4-20 are letters, not nulls; the 52 unglossed blocks became
  legible.

## Own replay (11 Dec 2026, `replay/`)

- **His decode reproduced** (`replay/decode.py`, output `decode.out`, `runs.txt`): his key applied to his corpus gives the
  first 800 letters of the decode that his `resultat.json` prints (`klartext_borjan`) letter for letter.
- **Gate B reproduced exactly** (`replay/checks.py`, output `checks.out`): the same 217 runs (three groups or more, with a
  gloss), mean similarity 0.6622. Against 200 keys made by shuffling his values over the numbers: mean 0.108, max 0.180.
  The glosses are not a clean control: the clerk's glosses are often wrong (`begärer? som några?` over what decodes as
  *begärte han ingen*), so 0.66 understates the decode; the solver did not see them.
- **The decode cut into words and counted** (`reading.txt`, `replay/count_reading.py`, which checks the cut letter for
  letter against the decode): **1,075 cipher words, 297 holes, 778 read (72.4%)**. Accepted as period spelling: i/j/y,
  u/v/w, e/ä, single or double letters, th/t, dh/d, c/k/ch and nd > nn (*unnerdånighet*, *senningebud*). Counted as holes:
  any word with a wrong letter (*cegärte* for begärte, *cotakerna* for Cosakerna), stray single letters (often *a*, *e*,
  *j*; possibly nulls, not tested), the three groups above 120 (500, 508, 1000), and fragments at run edges. Words cut by a
  gloss line are counted once (*hö-geligen*, *förbittra-de*, *krig-et*, *hä-r*).
- **What it says.** The letters report Lilliecrona's arrival at Czehryn, his conference with the Cossack chancellor
  Wyhowski ("canttlären wiovolskio", "wieuofsky"), Welling's earlier propositions, Rákóczi's campaign in Poland and the
  Cossack auxiliaries ("campid med fursten Rakocy illa tilfredt"), the Tatar Khan in the field "med här sextio [tusend]",
  Muscovite envoys, Rákóczi's defeat ("försten Rakocy af Polackerne öfwerfallen worden emellan Miedzybóż", the key's
  *mtedtibot*) and Chmielnicki's illness: "feltherrens dööd, huilken nästan på det yttersta ligger".
- **Two pages are the same text**: 069 and 087 (the start of the first letter: "begärte han ingen conference medh migh",
  "ingen wettenskap hade om Wellings propositioner"); 071 and 089 share the passage on Welling and the field-marshal; 074
  and 091 right, and 075 and 092 also run in parallel (duplicate or draft and fair copy; not examined). Both copies are
  counted as cipher words.
- **Statistics** (`replay/checks.py`): sv-modern, no-space model (no 17th-century Swedish model in `lang/`), per letter:
  decode -3.58, 200 shuffled keys mean -6.47 (sd 0.40, best -5.44, z +7.2), the decode's letters shuffled -6.17. On the
  same a-z alphabet Swedish scores best (sv -3.56, da -3.86, en -4.19, nl -4.26, de -4.50); a Latin model on its reduced
  alphabet scores -3.42, not comparable. `lm.best_language` could not run: its set needs archive.org, refused by this
  session's network. These figures show distance from chance only: the key was fitted to a Swedish model. The word count
  and the gloss agreement are the tests. `docs/_validate.py` on `validation.tsv` (all groups with his key; 5,708 read tokens,
  sv-modern order 4): **pass**, key -3.207 per letter against random keys -6.115 (sd 0.529) and a key annealed onto the
  shuffled ciphertext -3.327 (max -3.269). The annealer on the real ciphertext reaches -2.945, better than his key: a
  better key exists under this model, which fits the 297 holes.
- **Spot check of the transcription against the images** (modest size, 1,400 px): 069 lines 11-12 (`28 8 100 39 10 37 8
  31 34 101 / 108 101 100 107 36 91 97 73 [41 struck] 8 10 107 101 16 8 42 8 12 31 79 92`) and 099 line 1 (`31 34 4 66 8
  10 83 17 91 50 66 8 9 31 34 36 6 18 10 34 8 6 8 36 80 69`): as in D. The first group of 069 line 11 is a clear 28, so
  *cegärte* is a writer's slip or a second value of 28, not a misreading.
- **Known key (escalation).** The same chancery letter table is in `targets/cantersten1648` (his 1648 table, built from
  a gloss after this blind key was posted; 65 of 69 frequent codes agree, round 26 there). Where the 1648 table differs,
  `replay/known_key_1648.py` lists the words that change: 7 = z gives *cozakerna*, *cantzlären*, *chamoniez* (Kamieniec),
  *mzedziboz* (Międzybóż), *tilfredz*; 87 = k gives *kosakerna*, *kozakerne*; 65 = p gives *praetendera*; 63 = c gives
  *racoci*. About a dozen holes would read; 87 = k also turns one *emot* into *emok*, and 30 = u, 2 = e and 22 = d make
  read words worse. Not adopted: the count above is the blind key unchanged.

## Prior art

The repository: no catalogue entry, lead, target or sweep note for 40006078 or Lilliecrona before the deposit (grep, 11
Dec 2026; the volume is listed in the Riksarkivet sweep enumerations only). Kvant's plan says DECODE has no record of the
volume; not checked here (DECODE needs a login). Tomokiyo, Lasry and printed editions (Swedish-Cossack relations 1657, the
Lilliecrona embassy) not searched. A contemporary gloss over part of the cipher is in the volume itself: the chancery
interpretation of 217 runs, partial and often wrong; the solver did not use it.

## Remaining gaps

- 297 holes in the blind decode: words with one wrong letter from key values that absorbed a neighbour's letter (28 c for b, 7 t for z, 87 t for k, others), stray letters, fragments - blocker: workable; a key revision tested on the glossed runs or a held-out page, with the 1648 Cantersten table as a check
- three groups above 120 (500, 508, 1000), probably code words - blocker: workable; few occurrences, the 1648 table and other Lilliecrona letters may give them
- the duplicate pages (069/087, 071/089, 074/091, 075/092): which is draft and which is fair copy, and whether the cipher differs - blocker: workable
- his transcription checked on two lines only; four `??` groups and 47 unsure digits not re-read - blocker: workable; images are open
- prior art: DECODE (login), Tomokiyo, Lasry, editions of the 1657 embassy - blocker: not-attempted

## Escalation

- [ ] siblings: other Lilliecrona and Welling letters of 1656-1657 in Diplomatica Cosacica not paged.
- [x] clear-pages: the chancery glosses of 217 runs compared (gate B, 0.6622, reproduced).
- [x] known-keys: the 1648 Cantersten table compared word by word (`replay/known_key_1648.py`); not adopted.
- [ ] print: not searched.
- [ ] key-rebuild: not done; candidate corrections listed under Own replay.
- [ ] retry: after a key revision.

## Transcription doubts

- `28` (069 line 11, first group) - read: 28 (decodes c; the word is *begärte*); checked: image (opened here, 11 Dec
  2026), decode; a clear 28: writer's slip or a b-homophone; stays a hole
- `#41` (069 line 12) - read: 41 struck through by the writer, decoded f (*conference* needs it); checked: image, decode;
  kept as in D
- the four `??` groups and 47 groups marked unsure (`37?`, `36?` ...) - none checked here; taken as transcribed

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two readers and adjudication), the blind key, the null tests and
the gloss check. The replay, the word division and count, the statistics and the comparison with the 1648 table were made
here (Claude, AI agent, for the maintainer, 11 Dec 2026).

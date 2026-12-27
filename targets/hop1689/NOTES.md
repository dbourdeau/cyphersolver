# The States General to Jacob Hop at Vienna, 11 April 1689

A secret resolution of the States General with its draft articles for an alliance with the Emperor, in a nomenclator of about 1,880 groups. Nationaal Archief, The Hague, 1.01.02 (Staten-Generaal), inv. 4033: register extract in cipher, scans 0179-0184; minute and articles in clear, scans 0166-0173.

Status: already solved (known in clear since 1689). Read with the code book, Nationaal Archief 1.10.29 inv. 1208: 1,148 of 1,180 cipher words (97.2%).

**Already known in clear; no solution is claimed.** The clear text of the time stands in the same volume, a few scans earlier. On 24 December 2026 this folder had the transcription of the numbers and a key taken from that clear text, which failed its held-out test. On 27 December 2026 the code book of the time was found to be the key, and it passed the same test.

## The code book, 27 December 2026

The key is the book *Cijffer voor d'Heer van Citters in Engelandt*, in the archive of the Fagel family (Nationaal Archief 1.10.29 inv. 1208). Jacob Houtrouw found it and used it for a letter of 1678 (issue #3900, `targets/beuningen1678`). Its blocks of letters are those we had drawn from the clear text here, which gave the idea of trying it.

- `key_1208.tsv`: the 417 values we looked up, each read on the image of the book, with its scan. All 414 distinct groups of the transcription have a value.
- **Order of work.** The rule, the test files and the measure were hashed before any image of the book was opened, and the key before the measure (`verification/book1208/hashes.txt`; local hashes, no public registration). The test, its pass mark and its scripts are those of 24 December, unchanged.
- **What we knew.** The values quoted below in this file and the first lines of the older key had been seen by the agent who read the book. `key_v2.tsv` and the clear text of annex D had not been opened.

| Test | groups equal to the clear | shuffled keys | result |
|---|---|---|---|
| annex D | 153 of 171 (0.895) | best of 1,000: 0.275, median 0.205 | passed |
| annexes A-D | 1,091 of 1,270 (0.859) | best of 5: 0.253 | passed |

- **Shifted key.** With the word values moved by 1 to 5 places in the list, annex D gives 0.421 at best (one place back).
- **Refusals.** The groups not equal are spelling (*tegens* / *jegens*, *versogt* / *versocht*) or entries of the book for several words, which the comparison cannot match (*Syne Keys: Majt:*).
- **Other codes.** We compared the book with the 1,336 key tables of this repository, at shifts of up to 30 places. Only `beuningen1678`, `heemskerck1681` and this folder agree with it.

**The reading.** `decryption.txt` is the unedited output of the book on the transcription, `reading_nl.md` the same with words divided, `translation_en.md` a translation. `count_reading.py` checks that the reading is the output letter for letter (7,009 letters) and counts the words: 1,180 in cipher, 1,148 read. An entry of the book for several words counts as one.

**The 32 words not read.** The numbers give another word than the one the sentence wants; `reading_nl.md` lists them. The transcription was not changed. Most look like slips of the clerk who enciphered the text: 137 *eenig* and 187 *nu* for 197 *sal*, 107 *alhier* for 207 *tegens*, 143 *geen* for 149 *haar*. These four were checked at the image. In all 32 the two blind copies have the same numbers, but the other places were not looked at again. They count as not read.

## Content

Hop, envoy extraordinary at the imperial court, is to offer the Emperor an offensive and defensive alliance against Louis XIV for the present war, and a perpetual defensive alliance after it; to press the Emperor to make peace with the Turks; and to keep two points out of the treaty if he can (the Electors to be persuaded to elect the King of Hungary King of the Romans; the Spanish succession for the house of Austria), or else put them in separate secret articles. Annexes A-D in cipher are the articles of the treaty. They are the draft of the alliance Hop signed at Vienna on 12 May 1689; the printed treaty is compared below.

## System

- Numbers 1-99 (and the letters q, l, h used as signs on scan 0179) are letters, several per letter. Examples from the clear: 26, 28, 63, 64, 65 = e; 68 = r; 78 = t.
- Numbers 100-999 without a prefix are words and syllables: 142 *ende*, 197 *sal*, 210 *tot*, 212 *van*, 213 *vande*, 125 *den* (also as syllable: 84 60 64 125 = *bieden*).
- Numbers with a prefix a, b, c, d or f are words and names: d868 *vrede*, c86 *oorlogh*, d861 *[Coninck van] Vranckryck*, b458 *syne Keyserlycke Mayt*.
- `key.tsv` (the key of 24 December, now replaced by `key_1208.tsv`): 380 groups, each with its most frequent value in the aligned training text, the count, and the other values seen ("-" if none). It is `verification/test-frozen/cle_gelee.tsv`, the frozen key, with "-" written in empty cells. 35 distinct groups (39 occurrences) of the transcription have no value.

## The first key, 24 December 2026: how it was made

1. Two Claude agents copied the numbers from the 5000-pixel images, each blind to the other and to the clear text (`verification/copies/copie_A.txt`, `copie_B.txt`). They differ on four numbers, settled at the image before the clear text was opened. The first copy, so corrected, is `transcription.txt`.
2. Two other agents copied the clear text without seeing the cipher (`verification/copies/L1_*`, `L2_*`). The articles differ in 24 of 876 words, almost all word division and abbreviation; the minute differs in 53 words, mostly marginal markers and abbreviations. **These disagreements have not been reviewed at the image.**
3. A program (`verification/scripts/align.py`) aligned the cipher of the body and of annexes A-C with the clear, by hard EM: each group takes a piece of the clear text, letters for 1-99, whole words or syllables for the rest. The key is the majority value of each group. Annex D was not used.

## Its test, failed

Protocol, frozen copy and frozen key were hashed locally before the measure (`verification/test-frozen/`); there is no public registration.

- Held out: annex D, scan 0184 right, 171 groups, chosen by page and line before any clear text was opened.
- The clear text of D (the article on the election of the King of the Romans, the accession of other powers, and ratification) was opened only after the key was frozen.
- Criterion fixed before: groups equal to their value, after a monotone alignment, at least 0.85, and at least 0.30 above the best of 1,000 shuffled keys.

| | groups equal to the clear |
|---|---|
| frozen key | 116 of 154 with a value (0.753) |
| best of 1,000 shuffled keys | 0.292 (median 0.214) |

**Failed**: 0.753 is under 0.85. The margin over the shuffled keys is large.

Deviations, said plainly:
- The clear file used in the measure began two words too early (*werde geeligeert*, the end of the preceding article). Rerun after the measure with those two words removed: 119 of 154 (0.773), still under 0.85. This rerun is not a test.
- No copy letters A-D stand on the clear sheets; annex D was found inside one continuous clear annex. Before the key was frozen, a rule was written for the case that D had no clear text (`ECART-2.md`); it was not needed.
- One number (0179D 10, 181 or 183) was settled from the two copyists' notes, not at the image.

`verification/after-test/detail_D.txt` lists every group of D against the clear. Most refusals are spelling (*keiserlike* / *keiserlicke*, *tit* / *tidt*, *alliantie* / *alliancie*) or groups whose value was shifted in training (b169 d130 b21, which stand for *heeren Staten Generael* and were given *generael der ver*). 17 groups of D have no value; the clear gives *vrese*, *versocht*, *Coninck van Spaigne*, *Coninck van Engelandt*, *geapprobeert*, *geratificeert*, *maenden* and others for them. These have not been added to `key.tsv`; they are in the second key below.

## Second key, UNTESTED

`verification/v2/key_v2.tsv` was made after the failed test. It corrects the shifted values and adds the groups of annex D. All 414 distinct groups have a value: 231 seen more than once, 178 seen once, 5 doubtful. **It has not been tested and cannot be tested on this document: the whole clear text was used to make it.**

- The letters turn out to be laid out in blocks: 18-21 a, 22-25 o, 26-29 e, 30-33 u, 34-37 p, 38-41 c, 42-45 s, 46-49 m, 50-53 g, 54-56 u, 57-59 o, 60-62 i, 63-65 e, 66-67 a, 68-71 r, 72-75 d, 76-79 t, 80-83 n, and so on.
- Four groups do not fit their neighbours: 137 and 187 for 197 *sal*, 107 for 207 *tegens*, 143 for 149 *haer*. The numbers were checked at the image; they are probably slips of the clerk.
- `decryption_v2.txt` is the unedited output of this key. Only the values of the key are ours; the text was already known.
- `PROTOCOLE-2.md` (in French), the spelling rule `scripts/fold.py` and the measure `scripts/measure2.py` were hashed (`GEL-2.sha256`) before we looked for another document. `GEL-2.sha256` lists only the files published unchanged; the hashes of the originals with local paths are in `GEL-2-originaux.txt`. `calibrage_D.txt` is a run on annex D, used only to see that the program works. It gives 0.924 and prints "REUSSI" (passed), but **that is not a test**, because the key was made with D.

## Search for a second document in this cipher, 24 December 2026

A new test needs another document in the same cipher. None was found.

- We searched the machine transcriptions of 1.01.02 through the Open Archieven API (178 requests, none refused): 22 combinations of frequent groups, over the whole fonds and by years, then two pairs of groups in inv. 4026-4048, 4592 and 11682-11691. All those volumes are transcribed at least in part (45 to 687 pages with the word *ende*).
- The six scans of inv. 4033 come out first each time. The number pages found elsewhere (15 tried, among them inv. 4006, 4151, 4213, 4602, 11173, 11257, 11684 and 11691) do not decode with the key: z at most 1.2 against 200 shuffled keys, against 2.2 to 5.0 for four of the scans of this document (which gave the key, so this only shows that the comparison works). The control is weak for scan 0184 (2.2), and the machine transcription drops most prefixes, so a short passage could have been missed.
- Pages without a machine transcription, and other fonds, were not searched.

## Comparison with the printed treaty

J. Dumont, *Corps universel diplomatique du droit des gens*, vol. VII, part 2, no. CXII, pp. 229-230, in Latin, signed by Königsegg, Stratman and Hop, with a separate article of the same date (read in the machine text of the archive.org copy `corpsuniverseldi72dumo`, not checked at the page image).

| cipher | treaty of 12 May 1689 | main difference |
|---|---|---|
| A, 1st article | I | same substance |
| A, offensive alliance | II | same |
| A, no separate peace | III | same |
| A, Munster, Osnabruck and Pyrenees | IV | same, with "in ecclesiastical and political matters" for the draft's "ecclesiastical and secular" |
| A, talks in common | V | same |
| B, perpetual defensive alliance | VI | same; adds the heirs and successors of the Emperor |
| B, new French attack | VII | same; adds satisfaction to the injured party |
| B, mutual defence of rights | VIII | same |
| not in the draft | IX | disputes on border lands go to commissioners |
| C, Spanish succession | separate article, first point | the draft names the archduke, the Emperor's second son, as designated heir; the treaty says the Emperor and his heirs |
| C and D, King of the Romans | separate article, second point | the treaty names Joseph, King of Hungary |
| D, accession of others | X | Spain, England and the allies as in the draft; the treaty adds the Duke of Lorraine |
| D, ratification | XI | the draft leaves the number of months blank; the treaty has four weeks |

So both points that the resolution wanted kept out of the main treaty are in the separate article. The separate article opens with a passage on the Dauphin's claims to Spain and to the title of King of the Romans that is not in the draft. No number was changed from this comparison: the two texts are in different languages.

## Files

- `transcription.txt`: one line per line of the sheet; `{...}` words in clear on the page, `[x:..]` struck, `^` interlinear, `?` doubtful.
- `key_1208.tsv`, `decryption.txt`, `reading_nl.md`, `translation_en.md`: the values of the code book, its unedited output, the reading and its translation.
- `key.tsv`: the first key; its output is `verification/after-test/decryption_key_tsv.txt`.
- `verification/book1208/`: rule (in French), hashes, results and scripts for the code book.
- `clear_text.txt`: the clear text of the time, first copy.
- `verification/v2/`: second key, UNTESTED, with its output, protocol, hashes and scripts. `mkkey2.py` needs `verification/scripts/base.py` and the transcription as `verification/work/chiffre_gele.txt`.
- `verification/test-frozen/`: protocol, deviations, hashes, frozen key, tokens and clear of D, measure output, training alignment. The frozen copies of the scripts held local paths; they are not included, and `verification/scripts/` has the same scripts with relative paths (the hashes of the originals are in `SHA256SUMS-gel.txt`). `PYTHONPATH= python3 scripts/measure.py test-frozen/cle_gelee.tsv test-frozen/tokens_D.txt test-frozen/clair_D_L1.txt 1000` from `verification/` gives the measure again.

## Prior work, 24 December 2026

- This repository (origin/main 215289bd5ec): no folder for inv. 4033 or this cipher; no key with prefixed groups such as d861, a572, b458 found by search. `hop1687` and `hop1692` are other systems (letter ciphers with indicators).
- `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`: no line for 1.01.02 inv. 4033 (its line 2107 is another fonds).
- Pull requests and issues searched for "Hop", "4033", "Staten-Generaal", "NL-HaNA": only #3342, #3393 and #3417 (other Hop pieces).
- DECODE: searched, nothing found.
- HCPortal AI register (JSON copy of the maintainers, review of #3465): no entry for Hop or inv. 4033.
- Not searched: Cryptiana, printed resolutions of the States General.

Checked again on 27 December 2026: issue #3900 and pull requests; nobody had tied this resolution to the code book.

## Remaining gaps

- 32 words where the numbers give another word than the sentence wants - blocker: not-attempted; 28 of them could be looked at again at the image. The clear text of the time gives the words.

## Escalation

- [x] siblings: no other document in this cipher found in 1.01.02; two folders of this repository use the same book
- [x] clear-pages: minute and articles in the same volume
- [x] known-keys: the code book, 1.10.29 inv. 1208
- [ ] print: printed resolutions of the States General not searched; the printed treaty compared
- [x] key-rebuild: not needed; the book gives every value
- [x] retry: done with the book

No person has checked the numbers, the clear text or the key. No image is copied.

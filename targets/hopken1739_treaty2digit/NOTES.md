# hopken1739_treaty2digit: a two-digit Latin cipher for the secret Swedish-Ottoman treaty of December 1739 (Riksarkivet R0003582, images 286-293; catalogue 1771, issues #2534 and #3655)

Status: read in part (25 Dec 2026). The whole treaty is read with the key of Vincent Johansson: 934 of 942 words, the other eight carry a slip of the writer (issue #3655). Two Swedish despatches of R0003590 are read in part with the same key, 9/20 November 1739 (408 of 469 cipher words, 0.870) and 20/31 December 1739 (584 of 629, 0.928). Every remaining gap is blocked from outside.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 1771 is multi-system: the Höpken-Carlson correspondence of 1739-41 uses several systems in one volume (`../hopken1739/`, `../hopken1740/`, `../hopken1740_code3/`, `../hopken1739_3digit/`, `../hopken1740_3digit/`). This is a further one key, one target.

## What was submitted

Issue #2534 (Vincent Johansson, GitHub OrjanLax345, 16 Dec 2026; the work was done with an AI assistant, Antigravity / Gemini, under his direction, as he states) reports a "blind crack" of a two-digit cipher on R0003582 images 288L and 293LR, with the table of 22 values,
the 318 tokens of 288L, the decrypted lines of both, and a reading and English. Tokens of 293LR (678) are in his `results_constantinople_1740.json`
(github.com/OrjanLax345/computational-philology-cryptanalysis, `early_modern_wave2/data/`), fetched here read-only on 17 Dec 2026 and filed as `transcription_293LR.txt`.
The same issue also carries three other items, handled elsewhere: "Code 1" and "Code 2" are the codes of `../hopken1739/` and `../hopken1740/` and are not new; the postscript of images 263 and 264L is a proposal held in `../hopken1739/NOTES.md`; image 115R repeats issue #924.

## The system

A monoalphabetic substitution of Latin letters by two-digit numbers, in reversed blocks: A-F as 15 down to 10, G-L as 16 to 20, X 21, M-U as 30 down to 22 (U and V one value), Z 40 (`key.tsv`). 22 values; no nulls, no word division, no I/J or U/V distinction.
Its structure is regular enough that a table of this kind is easy to recover from a text this long: 996 letters in all.

## What was checked here (PR review of #2534 and integration, 17 Dec 2026)

`python targets/hopken1739_treaty2digit/decode.py` prints:

- 288L: the 318 tokens of the issue equal those of the contributor's JSON; all 318 groups have a value in `key.tsv`; the decode equals his literal lines
  ("ARTICULOS SEQUENTES CONCLUDERE STATUIMUS ART PRIMUS INTER SER ET POTENT REGEM FRIDERICUM ...") letter for letter, and the divided Latin of `reading_288L.md` equals the decode;
- 293LR: all 678 tokens of his JSON have a value and the decode equals his 31 literal lines; the divided Latin of `reading_293LR.md` equals the decode except at the three one-digit scribal slips he names (D for I in IMMUNITATIBUS, CT for ET, B for C in CONSTANTINOPOLI).

Not checked: the transcriptions against the images (Riksarkivet R0003582; the images were not opened here); the 293LR tokens are not in the issue body and were not compared with any image; the
superscript corrections the contributor reports in the manuscript (a "(25 18)" over the group FRIDERICUM, "(29)" in SPONDEMUS, "(28)" in MAIOREM); the Latin against the printed treaty.

## Not blind, and what "new" means

- The text is printed: the treaty of December 1739 appears in Sverges Traktater VIII:1, pp. 278-283 (Latin version, as given by FriVer+) and in F. A. W. Wenck, *Codex iuris gentium recentissimi*, vol. 1 (1781), pp. 504-518; `../hopken1740_code3/NOTES.md` had already named Wenck and identified images 282-293 as this treaty.
  The contributor's "published before: none found" should read "text printed, key not": no earlier key or decipherment of this cipher on the images was found here (grep of `targets/hopken*` for a two-digit key; DECODE and Cryptiana not searched on 17 Dec 2026).
  The Latin sense and the historical sense were available to his model and to the reviewer.
- Method: key recovered from ciphertext-only. The re-encryption test and the language-model z in the issue (+14.8 and +19.9) only show that the table is applied consistently and that the output is Latin; the key itself is what the 996 letters of Latin give.

## The whole treaty, images 286R-293R (issue #3655, added 25 Dec 2026)

Jacob Houtrouw, with Claude Opus 5.6, sent the whole enclosure: 278 lines, 6,342 groups, 942 words, read with `key.tsv` unchanged. Files: `transcription_treaty.txt`, `decryption_treaty.txt`, `reading_treaty.md`, `translation_treaty.md`, `variants_treaty.md`, `decode_treaty.py`.

- Checked in the review: every group looked up again; the letters equal the printed decryption and the Latin reading (`decode_treaty.py --check`). The scans were not opened by us (the image server was not available) and the prints were not opened. Team CIARA (issue #3931, AI, no person) typed 80 of the 6,342 groups from the scans without our copy, on images 286 right and 290 right: all 80 agree.
- The two earlier transcriptions (`transcription_288L.txt`, `transcription_293LR.txt`) stay as Vincent Johansson sent them. 994 of their 996 groups agree with the new one. The new one has 13 for 18 in 288L (*hucusque*) and 18 for 12 in 293L (*immunitatibus*); the contributor settled both on the scan. It also has the five lines above the filed text of 288L, and the corrections above the line in FRIDERICUM, SPONDEMUS and MAIOREM that Johansson reported.
- Eight words carry a one-letter slip of the writer. They are listed in the reading and counted as not read.
- The treaty was printed in 1740 (*Neueröffnetes Cabinet Grosser Herren*, part 6, pp. 455-466) and by Wenck in 1781 (pp. 504-515). The contributor compared both after freezing the reading and found 22 differences of wording. In two of them (*praesentem statum*, *Cum conclusus hic Tractatus*) the contributor thinks the cipher copy has the better text, because the Swedish version in Wenck agrees with it.
- The day is left open in the cipher copy (a row of dots). The prints have 22 December. The contributor infers that this is the text sent home before the signing; not proved.

## The Swedish despatch of 9/20 November 1739 (R0003590, images 289-294; catalogue 2245), added 21 Dec 2026

Added by William L. L. Williams V (williamsv), working with Anthropic Claude, as a credited addition to this target: the key is Vincent Johansson's, and it reads a second document in a second language.

**The document.** Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/24 (R0003590), images 289-294: Höpken and Carlson to the President of the Chancery, Pera, 9/20 November 1739, despatch No. 28 (marked *Duplicat*), signed on image 294 left, with a postscript on 294 right. Swedish clear text with cipher runs set in it; the runs are bare (no gloss) and no decipherment or print of them is known. Major Sinclair (murdered in June 1739) is named in clear on image 290.

**The cipher is this key.** The runs are dot-separated two-digit groups 10-30 and 40, and `key.tsv` reads them as Swedish without change. In Swedish the writer needs more than the Latin enclosure did, and marks the groups:
- a bar over a group doubles the letter (`20~` = ll in *fullmackt*, `24~` = ss in *oss*);
- a ring or two dots over 15 (a) and 28 (o) give å, ä, ö (*når*/*när*, *förböd*);
- a C-like sign stands for -lig (*bedröfwe-lig-a händelse*, *stränge-lig-en*, *fullkom-lig*, *tien-lig-a*): recovered from context, bracketed in the reading;
- 26 (Q in the Latin) stands for r in three words (*wåre*, 289; *förifra sig*, 290 right; *arbetar*, 292 right): recovered from context, bracketed;
- 40 = Z is confirmed (*Wizirens*, *fredz negotiation*);
- y is written in clear inside runs (*r{y}ske*, *m{y}cket*), and a correction is written above the line on 289 (`^29 ^11`, the missing *ne* of *negotiationer*);
- four-digit groups of another code (5432, 6543, 4132) stand in the runs, apparently names (5432 is a power the Porte negotiates with); they are left unread here.

**How it was done.** Google Gemini (20 Dec 2026) first transcribed 531 groups of 289, 290 and the last line of 325 and reported the table as a new "System B"; it is this key. Its numbers were mostly right, but it dropped the bars, rings and dots, the C-sign, the insertion on 289, a final 29 on 290 left, and the four-digit groups, and it missed images 291-294. Claude then transcribed every run of images 289-294 from the Riksarkivet viewer at full zoom (`transcription_R0003590_nov1739.txt`, 106 lines, 2,072 two-digit groups), and `decode_swedish.py` applies `key.tsv` to it unchanged (`decryption_R0003590_nov1739.txt`; `--check` reproduces it). The reading divides the words and brackets every letter the key does not give.

**Count.** 2,072 two-digit groups (counted without the line labels; the earlier figure of 2,180 included them), with 4 C-like signs and 11 four-digit code groups. The reading has 469 cipher words; 408 have nothing supplied and 61 have a bracket, the 11 code names counted as unread (0.870): read in part. The reading was checked letter by letter against the decryption on 22 Dec 2026 and every letter the key does not give is now bracketed: a, o or e with no mark where the word wants ä, ö, é (*h[ä]ndelse*, *str[ä]nge[ligen]*, *f[ö]rdra*, *[ä]nnu*, *missn[ö]{y}e*), letters added or dropped (*läng[e]*, *höll[e]*, *person[er]*), and the writer's *soutenerar*, *nuni scangi*, *ddetta*, *handerelens* as the key gives them. Rule for the marks: a ring or two dots over a or o is read as å, ä or ö by sense, since the two are not always told apart in this hand. The automated readability check scores this Swedish low (`_check_reading.py` has a 1800-1920 Swedish lexicon, and 1739 spellings such as *hwarpå*, *giärningen*, *swite* are not in it); the reading is sentence-level Swedish and is translated.

**What it says.** The envoys told the Porte "in fitting colours" of the barbarous murder of Major Sinclair; the French ambassador, on hearing of it at the army from Vienna, strictly forbade his suite to mention it; the Turks' resentment turns on the Russian negotiator Cangioni and Colonel Brown; someone has inspired a mistrust of Sweden at the Porte, which keeps the Swedes amused until it sees whether the ratification comes; the envoys fear they began too late, but are ready to trouble the Turks if the full powers arrive before the Russian ratification; there is general discontent over the peace; the Reis Effendi has the greatest authority; the last Kaimakam is likely to get the seal; the French ambassador keeps his usual course and, pressed, answers that they did not know *le dessous des cartes*; if the Swedish and French ministers acted together they could do what they wished; Count Bonneval keeps quiet; the Swede Otter has gone from Isfahan to Basra for the French East India Company. Postscript: the full powers and their despatch have arrived, and the envoys are starting to decipher them.

**Not done here.** The clear text between the runs is not copied.

## The Swedish despatch of 20/31 December 1739 (R0003590, images 320 right - 325 left), added 21 Dec 2026

Despatch No. 31, duplicate, Pera, 20/31 December 1739, Höpken and Carlson to the President of the Chancery. Almost the whole letter is in cipher, with single words and short phrases left in clear. Same contributor, same key, unchanged.

**The cipher.** 3,201 two-digit groups. Doubled letters are written twice here, not barred. 20 with two dots is y (7 times); in 17 words the dots are missing and plain 20 stands where the word wants y (*t[y]ckes*, *r[y]ska*), bracketed in the reading. 26 occurs once and is q, as in the Latin (*republiqven polen*). The code names 5432, 6543 and 3210 are left unread; from the sense they are Russia, the Porte and the Emperor (5432's general is Münnich; 3210 is the party for whom Neipperg signed the preliminaries), a guess from context and not a key value.

**How it was done.** Claude transcribed every line from the Riksarkivet viewer and then compared every line with the images a second time. This is the same reader twice, not an independent transcription. The reading was compared letter by letter with the unedited decryption, and every difference is bracketed.

**Count.** 605 cipher words, 584 with nothing supplied; with the 24 code names counted as unread words, 584 of 629 (0.928): read in part. *armée* is printed as the key gives it (22 Dec 2026).

**What it says.** The envoys send a copy of the newly ratified peace between 5432 and 6543 and attack the French ambassador, who mediated it and also acted as 5432's plenipotentiary. They refute his excuses: the fear that 3210 would not keep its own peace; the weariness of the army, which they put at over 200,000 men at Belgrade; and the hint that others do not know *le dessous des cartes*. The Russian peace was made half in secret, while the other was negotiated in an open tent. The negotiator Cangioni, who came home with an empty purse, may one day solve the riddle. The frontier could have followed the Samara, or the Borysthenes and the Bug with the land between given to Poland. The title *imperatrice di tutta la parte del nord* is called unreasonable.

## Transcription doubts

For the two Swedish despatches (R0003590); the Latin passages are as in "What was checked here". Line numbers 289-294 are the November letter, 320-325 the December letter.

- 20 for f (290L_18, a[f] sin suite) - read: 15 20 as written; checked: image, decode; context wants 15 10; left as written, reading a[f]
- 19 in t?rde (291R_03) - read: 23 19 25 12 11; checked: image, decode; the 19 is clear on the image: the writer's slip for 28 (o, *torde*); left as written, reading t[o]rde
- 5 and 6 in this hand (throughout) - read: by shape where it settles, otherwise as the context reads; checked: image, decode, transcription; W. L. L. Williams V's blind eye check (21 Dec 2026): the mark over 15 in 290L_09 is a ring (å); the first digit in 15 20 24 (290L_18) is a 2, apparently written over a 1; the third group of 289_B is 26 (r, as on 290R_02 and 292R_04), now transcribed so; 30 15 13 in *fullmackt* (290L_04) has a 5. A second check against a clean 5 and 6: the marked group in föreställt (290L_12) is 15 (ä), now transcribed so; the 15° in wår (289_B) could not be told from 16 and stays as the context reads (å)
- 25 in negotia[t]ion (289_B) - read: 23 18 15 25 18 28 29; checked: image, decode; context wants 23 (t); the writer's slip or a misread
- 25 11 in han[de]lens (293R_07) - read: 17 15 29 12 11 25 11 20 11 29 24; checked: image, decode; *handelens* has no 25 11
- 26 for r (290R_02, 292R_04) - read: 26 twice; checked: image, decode; recorded as a value from context (r), bracketed
- the last group of 290L_19 - read: 1?; checked: image, decode; not settled
- plain 20 where the word wants y (320R_02 n[y]s, 321L_02 s[y]nes and 15 more in the December letter) - read: 20, no dots; checked: image, decode; left as written, y bracketed
- 23 in vede[r]lägga (321L_14) - read: 11 23 20 15''; checked: image, decode; the 23 is clear, the word wants 25 (r); the writer's slip
- 28 in ex[p]edition (321R_16) - read: 11 21 28 11 12; checked: image, decode; the 28 is clear, the word wants 27 (p); the writer's slip
- [a]lt for bekant (321R_02) - read: 22 15 25 15 / 20 23; checked: image, decode; one 15 is written where vara alt wants two
- ins[in]uationer (323L_06) - read: 18 29 24 22 15 23; checked: image, decode; the writer skipped a syllable
- i nyza (323R_06) - read: 18 29 20'' 40 15; checked: image, decode; the dots over the 20 are faint; taken as Niš (Nissa)
- saliva kovski vodi (323R_16) - read: 24 15 20 18 22 15 19 28 22 24 19 18 22 28 12 18; checked: image, decode; the digits are clear, the place name was not identified and its word division is a guess

## Remaining gaps

- The four-digit groups 5432, 6543, 4132 and 3210 in the Swedish despatches - blocker: open-codes; code names, no key sheet seen
- Groups lost at the cut outer edge of image 292 right (lines 1-4) - blocker: needs-physical-access; the scan stops at the edge

## Escalation

- [x] siblings: the volume's other systems (`../hopken1739/` and the folders named above) opened; none holds a two-digit key
- [x] clear-pages: the treaty is printed (Wenck 1781; Sverges Traktater VIII:1), not glossed on the images
- [n/a] known-keys: the key is a simple substitution; no archive sheet is known
- [x] print: Wenck and Sverges Traktater the prints of 1740 and 1781 were compared with the whole reading by the contributor of issue #3655
- [n/a] key-rebuild: the contributor's key stands, reproduced here by the decode
- [x] retry: the key applied to all 6,342 groups of the enclosure: all decode

## Credits

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: the whole treaty, its transcription, reading and translation and the comparison with the prints (issue #3655, CC BY 4.0).

William L. L. Williams V (williamsv), working with Anthropic Claude: the transcription and reading of the Swedish despatches of 9/20 Nov and 20/31 Dec 1739 (21 Dec 2026), after a first partial pass by Google Gemini. The key is Vincent Johansson's.

Vincent Johansson (OrjanLax345; an AI assistant, Antigravity / Gemini, as he states): the key, the transcriptions, the readings (issue #2534). The treaty text is printed in Wenck 1781 and in Sverges Traktater VIII:1.
`../hopken1739/` and `../hopken1740_code3/`: the volume's work that identified the enclosure.

## Files

| File | Content |
|---|---|
| `key.tsv` | the 22 values |
| `transcription_288L.txt`, `transcription_293LR.txt` | the groups, line division from the contributor's decoded lines |
| `decryption_288L.txt`, `decryption_293LR.txt` | his literal decryption, line by line |
| `reading_288L.md`, `reading_293LR.md`, `translation.md` | the Latin, divided, and English |
| `transcription_treaty.txt`, `decryption_treaty.txt`, `reading_treaty.md`, `translation_treaty.md`, `variants_treaty.md` | the whole treaty (issue #3655) |
| `decode_treaty.py` | applies `key.tsv` to it (`--check` compares) |
| `decode.py` | applies `key.tsv` to the transcriptions and compares with the decryptions |
| `transcription_R0003590_nov1739.txt`, `decryption_R0003590_nov1739.txt` | the Swedish despatch of 9/20 Nov 1739: groups with their marks, and the unedited key output |
| `reading_R0003590_nov1739.md`, `translation_R0003590_nov1739.md` | its Swedish, divided, and English |
| `transcription_R0003590_dec1739.txt`, `decryption_R0003590_dec1739.txt`, `reading_R0003590_dec1739.md`, `translation_R0003590_dec1739.md` | the same four files for the despatch of 20/31 Dec 1739 |
| `decode_swedish.py` | applies `key.tsv` to the two Swedish transcriptions (`--check` compares with the decryptions) |
| `profile.json` | the target profile |

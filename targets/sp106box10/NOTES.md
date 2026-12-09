# TNA SP 106/10: the codebreaker's "Venetian Cifer", 1624 (DECODE R664, R660; his grid R658; glossed strings R702 p. 2)

Status: read in part (9 Dec 2026). Both letters are transcribed group by group, decoded through and identified.
Outcome: read in part. R664 is the Venetian Senate to Alvise Contarini, ambassador at The Hague, [27 September 1624];
R660 is Alvise Valaresso, ambassador in England, to the Doge and Senate, London, 19 July 1624 (the ciphered passages).
R664: 173 of 213 cipher words sure, 35 probable, 5 holes. R660: 28 of 53 sure, 22 probable, 3 holes. Reading, key
extension and identification by Andrew Aymeloglu with Claude (`aymeloglu/`); the table it starts from is the
project's rebuild of the codebreaker's grid (2026-09-20/21, below).

**Split on 14 Oct 2026** from the old one-folder entry for the whole SP 106/10 codebreaker's file, under the one-key
rule (George Lasry, 14 Oct 2026). The file held one English codebreaker's work on several different ciphers; each now
has its own entry and page (a different cipher in each):

- [`sp106r725`](../sp106r725/NOTES.md): system A, the two-figure nomenclator with bar and tick marks; his key sheet
  R725 and the worksheets R657. The dating of the file to 1623-24 rests on that key's vocabulary and is set out there.
- [`sp106r722`](../sp106r722/NOTES.md): the second three-figure code, the 1625 letter of a Venetian secretary (R722),
  with the worksheets R656, R661, R662, R663, R667, R684, R701 p. 3, R702 p. 1, R703 and R720.
- [`sp106r704`](../sp106r704/NOTES.md): system C, the letter-and-figure syllabary of R704 and R721.
- [`sp106r931`](../sp106r931/NOTES.md): R931, an English royalist letter of September 1645 in a numerical code, which
  only shares the box with the file (catalogue 58).

This folder keeps system B, the three-figure code the codebreaker calls "the Venetian Cifer" (R701 p. 1), because the
old page's reading and its hero line were of this code. Not part of any entry: a five-line letter cipher on R701 p. 2
(about 120 letters; `cat62/mono701.py`, simple-substitution annealing in five languages failed; too short).

## The documents

| record | ff. | what it is |
|---|---|---|
| R664 | 167-169 | intercept, ~500 groups (DECODE), 45 numbered lines, half in clear Italian, glossed by the codebreaker |
| R660 | 139-140 | intercept, 15 lines, solutions written above the groups |
| R658 | 125 | **the codebreaker's grid of the code**: every group 136-565 in columns by hundreds, his count under each and his value over it; side list of word groups (238 esser, 369 nostro/nostra/nostre, 411 qui, 430 passato/passata, 467 questo, 568 vostro, 440 Spagn-). Upside down in the scan. |
| R702 p. 2 | 182 | his group strings of this code with his glosses (p. 1 belongs to sp106r722) |
| R701 p. 1 | 175 | his heading "Wordes marked with letters in the Venetian Cifer": 369° nostro, 340° misura(?), 467° questo, 369ᵉ nostre, 420' altri, 233ʳ esser, 121ᶜ, 430ᵃ passata (p. 3 belongs to sp106r722, p. 2 is the letter cipher above) |

DECODE lists them as separate anonymous "partially decrypted" ciphertexts, "1558/1625" (the volume's span).
Images fetched from DECODE with the project cookie (git-ignored, main checkout `targets/sp106box10/img/`, rotated
copies in `rot/`).

## System B read in part (R664, R660), 2026-09-20

R664 and R660 are letters written half in clear and half in code: the writer encodes only what matters and leaves
the connective Italian open, which is what made them breakable. R664 f. 1 line 44 is wholly clear:

> "potrete continuare nel modo cominciato, osservando però il [mutamento … alle volte … col … numeri suppositi]"

The code is **syllabic**: one three-figure group per letter or syllable. Values recovered by aligning the
codebreaker's interlinear solutions against the groups (each confirmed by at least one unambiguous word):

    111 al    145 nume(ri)  146 nu    151 ra    152 re    153 tri   154 ro    165 che
    211 del   233 ?         240 et    245 si    252 se    253 si    254 so    255 sa
    260 ta    261 te        262 ti    263 to    312 ?     316 ta?   319 cu    320 in
    340 lette(re) 344 el    356 i     357 l     359 n     366 col   367 ?     411 qui/que
    430 a     433 la        434 le    436 lo    439 ?     456 o     459 r     461 ve
    463 volte 468 quel(lo)  515 da    516 de    518 do    533 ?     535 mi    536 mol
    537 mu    542 quan      544 gua   560 za    568 vostre

(260, 262, 263 and 459 as corrected by the grid, below.) Worked example, R664 f. 1 line 38:

    211 433 436 154 253 319 152 560 312 359 518 367 433
    del la  lo  ro  si  cu  re  za  ·   n   do  ·   la
    → "della loro sicurezza … -ndo … la"

and line 41: `240 | hoggi terzo giorno | 468 434 516 146 456 461 252 359` + line 42 `560`
→ "et hoggi terzo giorno quelle de nuovo senza…". The one apparent conflict (252 sen/se, 359 za/n) resolves when
*senza* runs over the line break (252 se + 359 n + 560 za), which confirms the alignment.

## The grid R658 and "the Venetian Cifer", 2026-09-21

R701 p. 1 names the three-figure code with superscript word-endings "the Venetian Cifer", and those words (369
nostro, 467 questo, 430 passato) are the ones on R658's side list, so the grid R658 is that code, the code of R664
and R660. The grid shows it is a **systematic syllabary**: each consonant takes five consecutive rows in the order
a e i o u, and each hundreds column a different consonant:

    row  x51-x55: 1 ra-ru   2 sa-su   3 sca-scu  4 stra-stru  5 sta-stu
    row  x42-x46: 1 na-nu   2 pa-pu   3 ?        4 pra-pru    5 qua-quo
    row  x60-x64: 1 ?       2 ta-tu   3 tra-tru  4 va-vu      5 za-zu
    row  x56:     a  e  i  o  s(?)     x57-x59: single consonants (157 b, 257 f, 357 l, 457 p; 158 c, 258 g, 358 m, 458 q; 159 d, 359 n, 459 r)
    x33-x37: 4 la-lu, 5 ma-mu;  x15-x19: 3 ca-cu, 5 da-du;  words: 339 liga, 340 lettere, 439 per, 165 che, 465 quel

A word group takes a superscript letter for its ending (369° nostro, 369ª nostra, 369ᵉ nostre). The table is in
`cat62/venetian_code.tsv` (grade H where the codebreaker wrote the value, P where only the pattern predicts it):
117 values, 102 written by him, 15 predicted.

**Check.** `cat62/check_r702.py` decodes every group string the codebreaker glossed on R702 p. 2: 46/46 groups
fall in the table, and each string gives his gloss:

    356 318 436 143 435   i co lo ne li      "i colonelli"
    341 433 436 154       del la lo ro       "della loro"
    252 359 518 253       se n do si         "sendosi"
    167 252 459 [459] 253 con se r (r) si   "conservarsi"
    165 245 556 253 156 526 445 534 261 459  che po s si a mo pro me te r  "che possiamo prometter"
    260 359 263           ta n to            "(in) tanto"
    260 261               ta te              "(capi)tate"

He also glossed "di 24 di maggio", "del campo", "per nome suo", "sono capitate", "nol portar", "efficacia",
"medesime conciette" on the same sheet: the letter he was reading dates from late May and speaks of a camp and of
colonels, which fits 1624 (Mansfeld's levies) or 1625 but is not proof.

**Corrections to the 2026-09-20 values** (from gloss alignment on R664 alone): 260 is ta (not "mento"), 262 ti (not
to), 263 to (not ti), 459 r (not v), 411 is qui in the grid (R664 gloss "que"); 316 "ta" does not fit the
ca-cu run 315-319 and is doubtful.

**Which code is "the Venetian Cifer"?** The R703 session first read R701's heading as naming the code of the 1625
letter (now sp106r722). The heading's words are the words of R658's side list, and R658 is the grid of the R664/R660
code (152 re, 154 ro, 165 che, 560 za, all fixed on R664). The 1625 letter's table (R701 p. 3: 244 ra, 245 re,
366-370 la-lu) is different (R658: 244 pi, 245 po, 433-437 la-lu). So the label belongs to this code; the 1625
letter, whose endorsement calls it a Venetian secretary's, is in a second table built the same way.

## Date

The sheets carry no date. The reading of 9 Dec 2026 dates them from the calendar: R660 is Valaresso's dispatch of
19 July 1624 and R664 the Senate's letter of 27 September 1624 (below). The earlier estimate of c. 1623-24 came from
the vocabulary of the codebreaker's system-A key (sp106r725); R702 p. 2 adds a 24 May and colonels.

## Verification 3, 23 Oct 2026

The v3 sweep listed R664, R658 and R702 as read documents scoring under 0.60. None is a reading: R664's file holds the
two decoded phrases and one clear line, not the letter (0.545 on explicit holes over 98 words), so **R664 is decoded,
not read**; R658 is the codebreaker's grid of the code, R702 p. 2 his worksheet of glossed strings (all 46 groups
decode to his glosses) and R701 p. 1 his heading and word list, so these three are now `not prose`. No document of
the entry reads: class not read, method not solved, fraction_read 0. The way on is the open retry below: transcribe
R664 and R660 group by group and decode them with `cat62/venetian_code.tsv`.

## The reading, 9 Dec 2026 (Andrew Aymeloglu, `aymeloglu/`)

Full account: `aymeloglu/README.md`. Italian: `aymeloglu/reading_R664.md`, `aymeloglu/reading_R660.md`; English:
`aymeloglu/translation_R664.md`, `aymeloglu/translation_R660.md`; line by line: `aymeloglu/decryption_*.txt` against
`aymeloglu/transcription_*.txt`.

**What they say.** R664: the Senate is pleased that Captain Scot set out at the first order and wants the same of
the two colonels Thinen and Ver; Contarini may say so to the Prince (Maurice). No one in the Dutch army will do as
head of the Venetian militia, but he is to ask in the camp for a colonel fit to command a regiment of some thousands
of foot. His dispatches, sent "in pacheto grande soto a nome suposito", now arrive "senza che siano state aperte,
quello che non e sucesso da molti mesi in qua"; he is to go on, changing the false names now and then. R660: the
ciphered lines of Valaresso's report on the French marriage (the marriage before any other league; an offensive and
defensive league; the Pope's dispensation; the English Catholics "imutabilmente Spagnoli"; Mansfeld's secretary).

**Identification.** Neither sheet has a date, signature or address. R664 names "capitan Scot" and "li duoi coloneli
Thinen et Ver" and answers letters "del 2": Contarini's dispatch of 2 September 1624 (*Calendar of State Papers,
Venice*, xviii, no. 564) names Lieutenant-Colonels Tinen and Vere and Captain Scoth, and the Senate's letter to him
of 27 September (no. 590) has the substance of the opening here. R660 follows no. 507 phrase by phrase. The calendar
gives English summaries only; no Italian edition of either letter was found, and the registers in Venice were not
seen. The codebreaker may be Thomas Phelippes (no. 840, Pesaro, 24 Jan 1625: Phelippes "showed a copy apparently of
a letter of your Serenity to the Hague in the last cipher"; CSP Domestic 1623-25, p. 480); who wrote the sheets is
not known and the hands were not compared.

**Method.** Three blind transcription passes by Claude agents shown only the page images (two of the whole text, a
third of the 27 lines where they differed); majority rule fixed before decoding; the result frozen and hashed
(`aymeloglu/transcription.txt`), then decoded. The key (`aymeloglu/key.tsv`, 148 values) starts from
`cat62/venetian_code.tsv`; each value is graded by where it comes from, and only values the codebreaker wrote (his
grid as a fourth blind reader gave it, or his gloss as both full readers gave it) make a word sure. Andrew Aymeloglu
then read the 34 doubted places himself from crops with no candidate reading (`aymeloglu/human.tsv`): 19 match the
reading taken and are counted as settled. Reviewed by OpenAI Codex (read-only); its findings on the counts, the
London table and the attribution were applied. Tools: Claude (Anthropic) for transcription, decoding, edition and
translation; Codex for review; Pillow for crops.

**Corrections to `cat62/venetian_code.tsv`.** 557 is t (not l): gloss "T" and *Scot*; 526 is gni (*bisogni*, his
gloss on f. 167), not mo; 465 is qual, as on his grid; 411 is -oni (*informationi*, *conditioni*), not qui; 451 is
read spa (*dispaci*) where his grid has stra, an inference; the side list's Spagn- entry, read 440 above, is 540 in
both letters (540^i Spagnoli). `cat62/venetian_code.tsv` is left as it was; the values used are in `aymeloglu/key.tsv`.

**The London letter's table differs.** In R660 the groups 315, 316, 317 carry d-syllables (the codebreaker glossed
them da, da, de), where R664 has ca, ce, ci there and da, de, di at 515-517; 318 co and 319 cu keep their values
in the same dispatch. `aymeloglu/key-r660.tsv` holds the ten values that differ or occur only there.

## Maintainer review (9 Dec 2026, PR #1554, round 28)

- `python3 aymeloglu/verify.py` reproduces the counts (R664 213 cipher words, 173 sure, 35 probable, 5 open; R660 53, 28,
  22, 3). Probable words count as holes under the read bar, so R664 is 0.812 and R660 0.528 (0.756 overall): read in part.
- Both readings were read as Italian sentences against the decryptions and the English: R664 construes throughout as one
  chancery letter (grade A); R660 is eight short ciphered fragments that construe with the clear words around them
  (grade B). The images were not re-viewed in this review; the transcription is the contributor's three blind AI passes
  with his own check of the 34 doubted groups.
- The blocker on the 57 probable words (needs-physical-access: the Senate's register and Valaresso's dispatch in Venice)
  is accepted: they rest on values inferred from the grid's layout or the sense, which only the clear text or more of
  the code can confirm, and no other text in this code survives in the file. With the 8 valueless code groups (open
  codes) every open piece has an outside blocker, so the entry is finished as read in part and the page is rewritten.
- The identification against CSP Venetian xviii (nos. 507, 564, 590, 840) is the contributor's reading of the calendar
  and was not re-checked here. Method stays "read with known key" (the codebreaker's own grid filed with the letters).
- `cat62/venetian_code.tsv` is left as it was; the corrected and extended table is `aymeloglu/key.tsv`.

## Transcription doubts

The doubts are those of the three blind passes: every `{a/b}` in the frozen text, every alternative a single reader
gave (`aymeloglu/doubts.tsv`), and the five edits made after the freeze (`aymeloglu/edits.tsv`). Each was looked at
enlarged with no overlay by a person (`aymeloglu/human.tsv`) and checked against the decode; "transcription" means
the other blind passes. A word over a place the person did not read the same in full stays probable (`word*`).

- `165` (R660 L1, group 1) - read: 165; checked: image, decode, transcription; person read ?65: a person's legible figures agree, one figure unread; the word stays probable
- `145` (R660 L2, group 3) - read: 145; checked: image, decode, transcription; person read 145: a person read the same from the crop, and the decode gives a word
- `31` (R660 L5, group 3) - read: 317; checked: image, decode, transcription; person read 31: the reading departs from the frozen text here (edits.tsv); the word stays probable
- `556` (R660 L13, group 8) - read: 556; checked: image, decode, transcription; person read 556: a person read the same from the crop, and the decode gives a word
- `111` (R664 L13, group 6) - read: 111; checked: image, decode, transcription; person read 111: a person read the same from the crop, and the decode gives a word
- `553` (R664 L14, group 1) - read: 553; checked: image, decode, transcription; person read 553: a person read the same from the crop, and the decode gives a word
- `{1/7}45` (R664 L14, group 2) - read: 145; checked: image, decode, transcription; person read 145: a person read the same from the crop, and the decode gives a word
- `262` (R664 L14, group 13) - read: 262; checked: image, decode, transcription; person read 262: a person read the same from the crop, and the decode gives a word
- `~5?6~` (R664 L17, group 13) - read: 516; checked: image, decode, transcription; person read 5??: the reading departs from the frozen text here (edits.tsv); the word stays probable
- `53{6/9}` (R664 L20, group 11) - read: 536; checked: image, decode, transcription; person read 53?: a person's legible figures agree, one figure unread; the word stays probable
- `534` (R664 L20, group 13) - read: 534; checked: image, decode, transcription; person read 534: a person read the same from the crop, and the decode gives a word
- `515` (R664 L21, group 8) - read: 515; checked: image, decode, transcription; person read 515: a person read the same from the crop, and the decode gives a word
- `165` (R664 L21, group 13) - read: 165; checked: image, decode, transcription; person read ?65: a person's legible figures agree, one figure unread; the word stays probable
- `45{9/3}` (R664 L22, group 10) - read: 459; checked: image, decode, transcription; person read 453: a person read otherwise (a 3 written over a 9); the decode needs the 9 (servirci); the word stays probable
- `245` (R664 L22, group 14) - read: 245; checked: image, decode, transcription; person read 245: a person read the same from the crop, and the decode gives a word
- `{1/2}79` (R664 L30, group 1) - read: 179; checked: image, decode, transcription; person read 179: a person read the same from the crop, and the decode gives a word
- `240` (R664 L32, group 2) - read: 240; checked: image, decode, transcription; person read 24?: a person's legible figures agree, one figure unread; the word stays probable
- `24{2/9/7}` (R664 L35, group 3) - read: 242; checked: image, decode, transcription; person read 242: a person read the same from the crop, and the decode gives a word
- `255` (R664 L35, group 14) - read: 255; checked: image, decode, transcription; person read 2?5: a person's legible figures agree, one figure unread; the word stays probable
- `26{3/9}` (R664 L36, group 3) - read: 263; checked: image, decode, transcription; person read 263: a person read the same from the crop, and the decode gives a word
- `111` (R664 L36, group 14) - read: 111; checked: image, decode, transcription; person read ?11: a person's legible figures agree, one figure unread; the word stays probable
- `{1/?}44` (R664 L39, group 13) - read: 144; checked: image, decode, transcription; person read ?44: a person's legible figures agree, one figure unread; the word stays probable
- `26` (R664 L40, group 5) - read: 26; checked: image, decode, transcription; person read 26: a person read the same from the crop, and the decode gives a word
- `521` (R664 L42, group 3) - read: 521; checked: image, decode, transcription; person read 521: a person read the same from the crop, and the decode gives a word
- `451` (R664 L42, group 5) - read: 551; checked: image, decode, transcription; person read ?51: the reading departs from the frozen text here (edits.tsv); the word stays probable
- `5{3/8}7` (R664 L45, group 1) - read: 537; checked: image, decode, transcription; person read 537: a person read the same from the crop, and the decode gives a word
- `3{5/6}6` (R664 L45, group 9) - read: 356; checked: image, decode, transcription; person read 3?6: a person's legible figures agree, one figure unread; the word stays probable
- `213` (R664 U1, group 1) - read: 213; checked: image, decode, transcription; person read 213: the reading departs from the frozen text here (edits.tsv); the word stays probable
- `{3/2}54` (R664 U2, group 7) - read: 354; checked: image, decode, transcription; person read ?54: a person's legible figures agree, one figure unread; the word stays probable
- `518` (R664 U2, group 11) - read: 518; checked: image, decode, transcription; person read 518: a person read the same from the crop, and the decode gives a word
- `263` (R664 U4, group 14) - read: 263; checked: image, decode, transcription; person read 263: a person read the same from the crop, and the decode gives a word
- `46{2/3}` (R664 U7, group 7) - read: 462; checked: image, decode, transcription; person read 462: a person read the same from the crop, and the decode gives a word
- `5{1/8}3` (R664 U11, group 1) - read: 553; checked: image, decode, transcription; person read 553: the reading departs from the frozen text here (edits.tsv); the word stays probable
- `15{4/9}` (R664 U11, group 8) - read: 154; checked: image, decode, transcription; person read 154: a person read the same from the crop, and the decode gives a word

## Remaining gaps
- R664 code groups 447, 429, 110, 179, 278 - blocker: open-codes; five whole-word or number groups with no value on the grid or in a gloss (429 has his gloss "altri", the calendar "present needs"; 179 and 278 are numbers before "mile fanti")
- R660 code group 469^i and the two words with a supplied letter (imutabi[l]mente, soste[n]tar) - blocker: open-codes; 469^i stands on the side list with no word
- 35 probable words in R664 and 22 in R660 - blocker: needs-physical-access; they rest on inferred values, edits, word groups with no raised ending, or digits still in doubt, which the clear texts in Venice (Senato, Secreta, Deliberazioni; Dispacci Inghilterra) would settle
- the part of Valaresso's dispatch in clear - blocker: needs-physical-access; the codebreaker copied only the ciphered lines, the whole dispatch is in Venice
- who wrote the worksheets - blocker: needs-physical-access; Phelippes is an inference from CSP Venetian xviii no. 840, the hands were not compared

## Escalation
- [x] siblings: every record of the file R656-R725 opened and placed (the other ciphers are the entries listed above)
- [x] clear-pages: the codebreaker's interlinear glosses on R664 and his glossed strings on R702 p. 2 aligned (46/46 groups)
- [x] known-keys: the codebreaker's own grid R658 applied
- [x] print: CSP Venice vol. 18 (1623-25) and CSP Domestic 1623-25 searched (9 Dec 2026): English summaries of both letters (nos. 590, 507), no Italian text
- [x] key-rebuild: code rebuilt as a systematic syllabary (cat62/venetian_code.tsv, 117 values); extended to 148 in aymeloglu/key.tsv
- [x] retry: done 9 Dec 2026 - R664 and R660 transcribed in full and decoded through (aymeloglu/)

## Files

- `cat62/venetian_code.tsv`, `cat62/check_r702.py`: the table and its check (this entry).
- `cat62/fetch.py`, `cat62/img.py`: image fetchers for the whole file (shared with the sibling entries).
- `cat62/mono701.py`: the failed attack on the R701 p. 2 letter cipher (not part of any entry).
- `aymeloglu/`: the reading of 9 Dec 2026: frozen transcription, blind passes, keys, edits, the person's check, decryptions, readings, translations, `verify.py`, `make_texts.py`.
- Images: main checkout `targets/sp106box10/img/` and `rot/` (all records of the file; git-ignored).

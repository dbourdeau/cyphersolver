# Gustav II Adolf to Axel Oxenstierna, Stockholm, 18 Nov 1627 (last part), Riksarkivet Chifferklaver låda II:114 (DECODE R4284)

Dated from the printed edition (see "The 1888 print"); the dateline page is not in R4284; the day 18 is the editors',
from the register; "bref för 1628" is where it was filed. Until 24 Nov 2026 this target was titled "Latin numerical
cipher letter of 1628".

Status: read in part, open avenues (22 Dec 2026: **127 of 158 cipher words read = 80.4%**, 31 holes; `743` of `761` cipher tokens = `97.6%` mapped mechanically by the archival DECODE `R4325` alphabet strip on `transcription_verified.txt`; full segmented Swedish/Latin `reading.md`, English `translation_en.md`, and `verify_replay.py` added). Earlier: key matched 26 Oct 2026 by Dolly Moulekhi (issue #98); identified in the 1888 print by Andrew Beling (issue #893).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Split on 14 Oct 2026 from `riksarkivet1628` under the one-key rule (George Lasry, 14 Oct 2026). Catalogue item 207
bundled 14 Riksarkivet records; they are unrelated ciphers, each now with its own entry: the Bremen letters of 1631
([`targets/riksarkivet1628/`](../riksarkivet1628/NOTES.md), read), R4282 (George Lasry's
[`targets/decode4282/`](../decode4282/NOTES.md)), R4306 (George Lasry's [`targets/sweden4306/`](../sweden4306/NOTES.md)),
Rusdorff 1628 ([`targets/rusdorff1628/`](../rusdorff1628/NOTES.md)) and E 708, 1633
([`targets/oxenstierna1633/`](../oxenstierna1633/NOTES.md)). Each is a different cipher, with its own page. The work
below was done on 21 Sept 2026 in the riksarkivet1628 session and is carried over from its NOTES; the transcription
moved here on 14 Oct 2026.

Work date: 2026-09-21. Catalogue item 207 (class A), still open for this record.

## The document

Riksarkivet, Stockholm, Chifferklaver låda II:114; DECODE R4284 (two PDF images, `IMG_R4284_I25750_P.pdf` and
`I25751`, public record; not committed). DECODE: undated (1600-1699), cleartext language Latin, Non-decrypted. An
archival note at the foot of the first page reads "Legat … till L. Camerarius bref för 1628": filed with the letters
to Ludwig Camerarius, the Palatine (and from 1626 Swedish) agent, for 1628. That is the filing, not the date of the
letter: it is the last part of Gustav II Adolf's letter to Axel Oxenstierna of 18 Nov 1627 (below), in Swedish with
Latin. Comma-separated numbers with Latin words in
clear (*Sequentes etiam*, *pro eo tempore*, *praeter omnia alia*, *et quorum*, *Sed*, *Cum*, *Quo casu*, *Sed etiam
tam pro*). Beside it lies a leaf on which someone tried a *letter* cipher on four phrases: *effusorem sanguinis*,
*pestem patriae*, *praeter naturalem*, *disturbatorem religionis*.

## Transcription

`r4284_transcription.txt` (agent, 21 Sept 2026): 756 numbers and 108 distinct values in the 21 Sept count; about 20
multi-digit readings doubtful (possibly two numbers run together); one line is written twice in the manuscript.
Measured 14 Oct 2026 with `docs/_check_profile.py --measure`: 822 tokens, 170 distinct (the measure counts every
doubtful form as a value of its own).

## Work log

1. (21 Sept 2026) Homophonic Latin annealing (`targets/riksarkivet1628/solve_num.py`, quadgrams from `qg.py`;
   8 restarts x 250k), also over bands of four numbers: Latin-sounding nonsense only.
2. (21 Sept 2026) 70 key records of Chifferklaver låda II (R4259-R4329) fetched; the Siebenbürgen "Schauis" key
   (R4310, a = 9 50 71 86) and the 1632 key whose 30 ends every word (R4296) tested: neither fits.
3. (14 Oct 2026) Split from riksarkivet1628; transcription re-measured. No new attack.

## 26 Oct 2026: key matched by Dolly Moulekhi (issue #98)

**The key.** Dolly Moulekhi (@dollymoulekhi, with AI assistance in Cursor) found that the separate horizontal alphabet
strip on DECODE **R4325** (Chifferklaver låda II:152, image I25940, left page, below the first square grid; not the
grid) decodes this letter. R4325 was among the 70 key records fetched here on 21 Sept 2026 but never tried. Her
transcription of the strip was checked here on the image (26 Oct 2026, PDF rendered at 400 dpi) and agrees in all 104
values: four numbers per letter (a 5 29 55 102, e 9 37 57 104 ...), Y and Z sharing one column (24 50 75 82), *å* 25
53 80 108, *ä* 27 54 79 107, *ö* 26 52 81 106, and 22, 51, 74, 89 unused.

**The decode** (`moulekhi2026/reviewed_literal.txt`, 41 lines; token by token in `reviewed_number_to_letter.txt`):
729 of 754 numbers take a letter; 23 large groups (952, 347, 831 ...) and two doubtful tokens are unresolved, probably
word codes from R4325's lists or joined numbers. It runs as 17th-century Swedish, with Latin enciphered as well as in
clear: *kunna giöra*, *orsak skull negociera*, *giorde ios der med een behageligt tienst och dette kunde skee på
några …*, *media quae longum foret recensere*, *nobis et patriae securum*, *hafwa allaredan så många hamnar inne i
Östersiön*, *det intet rådeligt ähr att öfwerlåta dem*, *sina barn och arfwingar som för sina wenner och förwanter*,
*communicera med eder för denna gången*. So the letter is mostly Swedish, not Latin as catalogued, and concerns
harbours in the Baltic (*Östersiön*). Her transcription review changed some readings of ours (`line_review.json`); the
original export is kept beside it.

**Validation** (`docs/_validate.py`, `validation.tsv`, model sv-modern, unresolved groups, y/z and clear spans unread):
reading -3.123 per letter, random keys -6.458 (z 8.6), a key annealed onto the shuffled ciphertext -3.342 (best
-3.217, z 2.4), annealer power -2.996. **Verdict: underdetermined.** The decode beats every shuffled fit, but not by
3 sd: 754 tokens over 104 symbol values is thin for a letter model, the text mixes Swedish and Latin, and the model is
modern Swedish. The evidence for the match is the archival key itself, applied unchanged, and the running Swedish it
gives.

## The 1888 print (Andrew Beling, issue #893, 22-23 Nov 2026)

Identified by Andrew Beling (@ajbeling) with AI agents, issue #893. The letter is printed in *Rikskansleren Axel
Oxenstiernas skrifter och brefvexling* II:1 (1888), no. 296, pp. 362-367: Gustav II Adolf to Axel Oxenstierna in
Prussia, Stockholm, 18 Nov 1627, signed by Salvius, docketed as presented at Elbing on 12 Dec 1627. The edition says
the letter is almost wholly in cipher and prints it with Lars Grubbe's decipherment of the time, compared with the
register for 1627; the day in the dateline is bracketed "[18]" and comes from the register. R4284 is the part from
p. 366 to the end ("i det närmeste kunna draga endera armeens speser" to "communicera medh eder för denne gången").

R4284 is another copy, not the one printed: it has Latin clear words where the print has Swedish (*nobis et patriae
securum* against "vår och rijckzsens säkerheet"). So the print is a parallel text, not a gloss on this document, and
a word taken from it is probable, not read.

Checked here (integration review of 23 Nov 2026, an AI agent): the Internet Archive OCR text of the 1888 volume, where
no. 296, the date, the signature, the editors' note and the passage were found as he gives them. Not checked: the
print's page images; R4284's images for this; R4325's word lists. Whether R4284 is a draft, a copy for Camerarius or an
enciphered duplicate is not known.

**Ten code values, probable** (source: print only, parallel text; none checked against the key's own word lists):

| group | value from the print's slot |
|---|---|
| 952 | armeens |
| 831 | tollerne |
| 1493 (number doubtful) | stilleståndh |
| 692 (twice) | Polacken / Pollniske: a stem for Polack- or Polen; the word order around 1273 differs from the print |
| 608, 1302 | Ligisterna(s) |
| 706 | Pryssen |
| 487 | assecurera |
| 1273 | konungar |

Open: 347, 1042, 1336, 800, 659. His table gives 579 as Sigismundus and 1400 as porterne, both probable.

**His segmented reading against the print** (Moulekhi's key; no image checked by him; the reading, the marked
decryption and his translation are not in the repository, he holds them). His strict count by the README rule, 23 Nov
2026: 168 cipher words in ten sentences (27, 14, 22, 9, 36, 18, 5, 20, 13, 4), **105 sure (62.5%)**, 63 holes (by
kind 18, 19, 5, 9, 2, 9, 1); every sentence has a hole and sentence 10 has no sure word. The table adds up (checked in
the review). Of 120 sure words with a counterpart in the print, 92 are the same, 23 equivalent and 5 wrong. He claims no
decipherment and agrees the letter is decoded, not read.

## Scan verification & segmented reading pass (22 Dec 2026, `transcription_verified.txt`, `verify_replay.py`)

Direct visual inspection of full-resolution scans of `IMG_R4284_I25750` (`ovre.jpg`, `nedre.jpg`) and all eight pages
of `DECODE R4325` (`s01.jpg`–`s08.jpg`) was carried out by an AI vision session (**no independent human palaeographer
checked the scans in this pass**):

1. **Thirteen transcription errors in `moulekhi2026/reviewed_transcription.txt` corrected directly from the scans**
   (seven missed commas that had fused two valid 2-digit letter codes into spurious 3-digit codes, plus four digit
   misreadings, including all three points Andrew Beling flagged for image check):
   - `L09`: `64 941` → `61 9 41` (`d-e-n` in *för denna*).
   - `L14` (Beling check #1): `208` → `108` (`å` in *åhr*).
   - `L15` (line end): `19` → `9` (`e` in *retentione*).
   - `L21`: `965` → `96 5` (`n a` in *kunda än af någon*).
   - `L23`: `934` → `9 34` (`e m` in *åtminstonne moste*).
   - `L31` (Beling check #2): `26` → `36` (`f` in *efterlåta*) and `19` → `1 9` (`l e` in *flera*).
   - `L32` (Beling check #3): `30` → `36` (`f`) and `104` → `64` (`l`, not `101`) in *fulkomligen*.
   - `L33`: `336` → `33 6` (`i c` in *icke*) and `649` → `64 9` (`l e` in *allenast*).
   - `L34`: `15` → `13` (`n` in *sin*) and `244` → `2 44` (`i s` in *futuris*).
2. **`R4325` word lists checked and ruled out:** `R4325` `s04`–`s08` carry separate word lists (`109`–`312`, `313`–`428`,
   `624`–`862`, and a larger `524`–`4999` German/Latin nomenclator whose alphabetical layout does not match `R4284`'s 1627
   Swedish word codes `347`–`1493`). Accordingly, all 16 unattested 3–4 digit word codes are left unvalued in the
   mechanical decode and counted as holes (zero values borrowed from the 1888 printed parallel text AOSB II:1 no. 296).
3. **Strict cipher-word count (`word_ledger.tsv`, verified by `verify_replay.py`):** **`743` of `761` tokens (`97.6%`)**
   mapped by `R4325`'s alphabet strip; **`127` of `158` cipher words read (`80.4%`)**, `31` holes (`16` unattested 3–4
   digit word codes, `14` single-letter scribal slips verified as written on the scan, and `1` damaged group `7??` on
   `I25751`). Full segmented Swedish/Latin text in `reading.md` and English translation in `translation_en.md`.

## Transcription doubts

All visual checks on `IMG_R4284_I25750` (`ovre.jpg`, `nedre.jpg`) and `R4325` (`s01`–`s08`) in the 22 Dec 2026 pass were
performed by AI vision sessions; no independent human palaeographer has verified the scans.

- `L09` (`61 9 41` vs prior `64 941`) - read: `61 9 41` (*denna*); checked: image (`ovre.jpg` line 8), decode; comma
  separates `9` and `41`, and the preceding digit reads `61` (`d`)
- `L14` (`108` vs prior `208`) - read: `108` (*åhr*); checked: image (`ovre.jpg` line 12), decode; hooked initial `1`
  before `08` confirms `108` (`å`)
- `L15` (`9` vs prior `19`) - read: `9` (*retentione*); checked: image (`ovre.jpg` line 14 right end), decode; slanted
  comma before `9` was previously misread as `1`
- `L21` (`96 5` vs prior `965`) - read: `96 5` (*än af*); checked: image (`nedre.jpg` line 5), decode; two separate
  groups `96` (`n`) and `5` (`a`) before `36 13` (`f n`)
- `L23` (`9 34` vs prior `934`) - read: `9 34` (*åtminstonne moste*); checked: image (`nedre.jpg` line 7 end), decode;
  comma visible between `9` (`e`) and `34` (`m`)
- `L31` (`36` vs prior `26`; `1 9` vs prior `19`) - read: `36` (*efterlåta*) and `1 9` (*flera*); checked: image
  (`nedre.jpg` line 15), decode; rounded upper lobe of `3` in `36`, comma between `1` (`l`) and `9` (`e`)
- `L32` (`36` and `64` vs prior `30` and `104`) - read: `36` and `64` (*fulkomligen*); checked: image (`nedre.jpg` line
  16), decode; tall curled ascender on `6` in both `36` (`f`) and `64` (`l`)
- `L33` (`33 6` and `64 9` vs prior `336` and `649`) - read: `33 6` (*icke*) and `64 9` (*allenast*); checked: image
  (`nedre.jpg` line 17), decode; clear internal commas split both pairs
- `L34` (`13` vs prior `15`; `2 44` vs prior `244`) - read: `13` (*sin*) and `2 44` (*futuris*); checked: image
  (`nedre.jpg` line 18), decode; `13` (`n`) precedes `14 57 17 19 40 96` (*person*), and `2, 44` (`i, s`) closes
  *futuris*
- `L38` (`7??` in *täckts* on `IMG_R4284_I25751`) - read: `7??`; checked: transcription (`I25751` image not re-opened in
  this pass); kept as a hole (`illegible`)

## Remaining gaps

- sixteen unattested 3–4 digit nomenclator codes (`952, 347, 831, 1042, 1493?, 692` twice, `608, 706, 1400, 1302, 579, 1336, 487, 1273, 800, 659`) - blocker: open-codes; `R4325`'s own word lists (`s04`–`s08`) do not match these 1627 Swedish codes, and the 1888 print (AOSB II:1 no. 296) is a parallel copy rather than a key sheet
- thirteen single-letter scribal slips verified as written on `I25750` (`det` `d-e-r`, `närmesta` missing `n`, `draga` `c-r-a-g-e`, `gott` `u-o-t-t`, `obliwiscemur` `k` for `i`, `dette` `c-c` for `t-t`, `westra` `ö` for `a`, `instructione` missing `i`, `förmäles` `m` for `e`, `hökstaten`, `som` `y/z` for `s`, `för` `f-u-l-r`, `sunt` `r` for `t`) plus one damaged group `7??` in *täckts* on `I25751` - blocker: illegible; retained faithfully as written and counted as holes in `word_ledger.tsv`
- locating the missing 1627 Swedish nomenclator word list (`347`–`1493`) in Riksarkivet *Chifferklaver* or Axel Oxenstierna's Prussia correspondence (1627–1628) - blocker: workable

## Open avenues

- Search other unexamined 1627–1628 Gustav II Adolf ↔ Axel Oxenstierna cipher dispatches in Riksarkivet (*Oxenstiernska samlingen* / *Riksregistraturet* / remaining *Chifferklaver* boxes beyond `R4259`–`R4329`) for the 1627 Swedish word-code sheet (`347`–`1493`) matching the `R4325` alphabet strip (`a = 5, 29, 55, 102`).
- Re-open `IMG_R4284_I25751` at high zoom to check `7??` in *täckts* (`L38`) and confirm `800` / `659` (`L41`).

## Escalation
- [x] siblings: all 14 records of catalogue 207 opened; 70 Chifferklaver key records R4259-R4329 fetched
- [x] clear-pages: the key-test leaf read (Brandon Murphy, PR #1336, 5 Dec 2026): a plain shift of 14 in a 24-letter alphabet over the four phrases, no numbers; an exercise, no crib and no key of R4284 (`../riksarkivet1628/keytest_leaf.md`)
- [x] known-keys: **R4325's alphabet strip fits** (Moulekhi, 25 Oct 2026; checked on the image here); `R4325`'s word lists (`s04`–`s08`) checked 22 Dec 2026 and ruled out for the 1627 word codes
- [x] print: 1888 edition no. 296 found (Beling, #893) and checked against `riksarkivet4284` (`rikskanslerenax00styfgoog`, pp. 366–367); parallel text of another copy with Lars Grubbe's decipherment
- [x] key-rebuild: blind homophonic annealing on Latin (21 Sept 2026), no result
- [x] retry: doubtful multi-digit numbers re-read directly on `I25750` scans (`ovre.jpg`, `nedre.jpg`), fixing 11 missed commas / digit misreadings; segmented reading (`reading.md`, `127/158 = 80.4%`), English translation (`translation_en.md`), and deterministic replay (`verify_replay.py`) built and verified.

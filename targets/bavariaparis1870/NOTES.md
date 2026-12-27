# Bavarian legation in Paris, July 1870: two-figure code with a sliding table (BayHStA, Gesandtschaft Paris 1534)

Status: **read** (77 of 80 words sure in six short texts; short-text floor). Two telegrams without a clear text in the volume, images 298
and 306, are decoded with a key rebuilt from drafts of the same volume that carry their clear text.

Four drafts of the Bavarian legation in **Rome**, July 1870, which carry their clear text, follow the same table with one shift per
sheet: see "The table in Rome". They are decoded, not read: no text without a clear text comes from them.

Decoded by a model (Claude Opus 5.6, second reader Claude Sonnet). No person has checked the figures, the key or the texts.
Contributed by Brice Dudout, with Claude agents.

**The first criterion failed.** Fixed and hashed before any calculation, it asked a letter-model score to put the key above 2000
shuffled keys on images 298 and 306. It did not: 179 of 2000 shuffled keys did as well on 298, 1576 of 2000 on 306.
A second test, on another piece (image 301) and with another statistic, was then fixed before that piece was opened, and was met:
**125 of 140 covered groups agree with the clear text (89.3%); best of 2000 shuffled keys 43.8%.** It does not cancel the first.

## Documents

Bayerisches Hauptstaatsarchiv, München (BayHStA), Gesandtschaft Paris 1534, political correspondence of the legation. The scans are
on the site of the Bavarian State Archives (gda.bayern.de). **No image or crop is in this folder**: use the shelfmark and the image
numbers.

| Image | Folio | Date | From, to | Groups | Clear text in the volume |
|---|---|---|---|---|---|
| 298 | 270 | Munich, 16 July 1870, 2.05 pm, signed Bray | Foreign Ministry to the legation in Paris | 80 | none found |
| 306 | 277 | Munich, 18 July 1870, 7.45 pm, no. 22446, by order, signature read "Pistel" (doubtful) | the same | 52 | none found |
| 301 (measured piece) | 272 | draft of the legation, about 16-17 July 1870 | Paris to Munich | 150 | yes, above the figures |

All images of volume 1534 (1-321) and images 1-62 of volume 1535 were looked through on reduced sheets for a decipherment of 298 and
306; none was seen. The reports in clear were not compared with them line by line.

## Texts

**298**: Benützen Sie Ihren Urlaub, um hier mündlich Aufschluss zu ge[be]n. Geschäfte sind Rudhart zu übertragen. Wichtigere
Papiere mitzunehmen.

> Use your leave to give explanations here in person. Business is to be handed over to Rudhart. The more important papers are to be
> brought along.

18 words: 17 sure, 1 probable. **"geben" is probable, not sure**: its middle group, the 36th, is clearly 69 on the sheet, which is
"für" in this key; the sense wants 97, "be". We take it as a slip in enciphering or transmission.

**306**: Die verlangten Reisegelder für Militärs bewilligt unter Führung genauer Namenslisten.

> The travel money requested for military men is granted, on condition that exact lists of names are kept.

10 words, all sure. **"für" is sure**: the value 69 was first a guess from this telegram, and then turned up with its clear text in
images 269, 270, 285 and 290.

Capitals and punctuation are ours. `texts/decryption_*.txt` is the unedited output of the key.

**Interpretation, not fact:** 298 can be understood as the recall of the envoy under cover of a leave. The telegram only says to use
the leave to report in person, and to hand over the business. The draft of image 301 says an order has been carried out and announces
a departure "morgen Abend"; that fits 298 but does not prove that it answers it.

## System

- Two-figure groups, 90 cells (10-99): letters, syllables, short words and one null (16), in alphabetical order running down the numbers.
- The whole table slides by a constant k from one dispatch to the next: base = (code - 10 + k) mod 90 + 10. k = 0 for 298, 88 for 306.
- **Rule of the shift, noticed after the fact:** the 7th group is the null, so k = 16 - (7th group), modulo 90. It holds in 19 of the 22
  pieces checked, 298 and 306 among them, and in a 20th (277) once a struck-out group is left out: these are all 20 dispatches of July 1870
  in that list. The two others are 288 right, a sheet without a null, and a draft of 1871 (Paris 1535, image 21), with the null at the end.
  Images 288 left, 321 and 287 are not in the list. We see no rule for how the sender chose k.
- `key.tsv`: 81 of 90 cells, 73 sure and 8 probable (one use each). Missing: 22, 41, 42, 49, 56, 63, 64, 83, 86.

The four-figure Bavarian codes of the legations in Vienna and London (targets in PRs #3053 and #3078) do not apply: cut in fours, 31 of
40 groups of 298 and 22 of 26 of 306 fall outside the range of the first, 25 and 17 outside the second.

### Where the key comes from

1. 42 cells from images 288 left, 321 and 287, compared by hand with their clear text (`verification/measure1/cle-base.tsv`). Their
   figures were not kept in a file.
2. 17 cells added **after** the first test (`cle-extension.tsv`), 13 of them from the sense of 298 and 306 themselves. Later each of these 13
   was met again with a clear text beside it: "unter" in 288 right, the other twelve in the drafts.
3. 22 cells added, and "end" corrected to "ent", after the second measurement, from 17 other images with clear text
   (`drafts_with_cleartext.txt`; one reader, who knew the key).

Every cell used in 298 and 306 is met in at least one piece that has its clear text.

## Tests

The protocols and result files in `verification/` are in French, kept as frozen. The hashes were made locally: **no outside timestamp.**

1. **First criterion, not met** (`measure1/PREREG.md`, `RESULTAT.txt`). 298: the right shift is first of 90 (score 96.4), but 179 of 2000
   shuffled keys score as well or better. 306: the right shift is not among the first three. The positive control, 288 right, failed too. The score is
   a sum that rewards repeated long syllables; we think it was badly chosen, but that is said afterwards.
2. **Image 288 right, after the fact** (`RESULTAT-288D.txt`). Its clear text (Dreissigtausend Mann eingeschifft Ostsee ...) is on the sheet. At
   k = 16 the 42-cell key agrees on 56 of 56 covered groups (72 in all); best of 2000 shuffled keys at the same shift: 14. The shift was found
   with the extended key. This is not a planned test.
3. **Second criterion, met** (`measure2/PREREG2.md`, `RESULTAT2.txt`). Piece, 59-cell key, statistic, shift rule, bar (80% and above every
   control) and controls were hashed before the image was opened by the agent who wrote the protocol; another agent had seen it reduced when
   sorting the volume. Two readers without the key: 300 of 300 figures the same. 125 of 140 covered groups in agreement (89.3%), 10 groups not covered.
   Next best shift: 31. 2000 shuffled keys, each free to choose its shift: at most 43 groups and 43.8%.
   Limits: the clear text is that of one reader; its bracketed doubtful words were left out before the calculation by the agent who knew the key;
   "Aber von" for "Dabei von" was left as read.

Figures of 298 and 306: two readers, 264 of 264 the same. All other pieces but 301: one reader.

To run again: `python -B scripts/decode.py`; in `verification/measure2/`: `cc -O2 -o dp dp.c`, then
`python -B mesure2.py v301.txt cle-gelee-59.tsv ./dp 2000` (run again on 22 Dec 2026, same output). The compiled `dp` named in `GEL2.sha256` is not
included. `mesure.py` needs Project Gutenberg texts 5323 and 34811, not included.

## The table in Rome

Bayerisches Hauptstaatsarchiv, Gesandtschaft Päpstlicher Stuhl 816, political correspondence of 1870. Four undated sheets with the figures
written over the clear text; image 016 also has a text dated Rome, 25 July 1870. They were first proposed as a target of their own,
`bavariarome1870` (pull request #3168). No value of `key.tsv` comes from them.

| Image | Clear text of the time, where it has figures | Groups | Shift |
|---|---|---|---|
| 016, lower part | napolitaine a Cav. Ruitz Feldaffing | 25 | 27 |
| 017 | Preussen eröffnet Arnim Credit zu Rapatriirung hier dienender Unterthanen | 44 | 19 |
| 019 | Zwei päpstliche Bataillone sollen morgen nach Viterbo und Civita marschiren (...) über Reclamationen | 62 | 22 |
| 020 | Ostreichischer Geschäftsträger versichert mir bestimmt daß Banneville heute Abzug aller französischen Truppen aus Kirchenstaat angekündigt hat | 89 | 30 |

Figures and clear text: `verification/rome1870/measure4/sheets.txt`. Output of the key, nothing corrected: `texts/decryption_rome_*.txt`
(`python -B scripts/rome1870.py`). The upper part of 016 and image 188 are in another cipher and are not treated here.

**First test, not met (22 Dec 2026, `measure3/`).** The 42-cell table with the shift +19 for all four sheets: 28 of 115 covered groups agree (24.3%, bar 70%),
and 1388 of 2000 shuffled tables do as well. With a free shift per sheet: 77 of 133 (57.9%), above every control but below the bar. The +19 came from image 018,
where 28 of 28 pairs chosen by hand fit (`exploratory_018/`, not planned).

**Second test, met (23 Dec 2026, `measure4/`).** The 81-cell `key.tsv`, one shift per sheet. The first half of each sheet chooses the shift, the second half is
measured. 200 shuffled tables choose their shifts by the same rule. Bar: 70% and above every shuffled table, in agreements and in share.

| Image | Shift chosen, agreement on the first half | Second half: agree / covered | Share | Best shuffled table (agreements; share) |
|---|---|---|---|---|
| 016 | 27, 11 of 13 | 9 / 11 | 81.8% | 4; 36.4% |
| 017 | 19, 22 of 22 | 19 / 20 | 95.0% | 8; 47.1% |
| 019 | 22, 30 of 33 | 28 / 28 | 100% | 7; 30.4% |
| 020 | 30, 41 of 45 | 39 / 43 | 90.7% | 11; 28.9% |
| **four second halves together** | | **95 / 102** | **93.1%** | **23; 26.1%** |

- **It is not a blind test.** The results of the first test, and the maintainer's trial of the 81-cell table with one shift per sheet on these sheets (020: 52 of 82
  groups against 25 for the best of 40 shuffled tables; 016 and 019 also above theirs, 017 not), were known when the rule was written. The new transcription was
  made by an agent who knew the table. `PREREG4.md` says so.
- Protocol, table, figures and script were hashed before the run, and the hash list has an outside timestamp (RFC 3161, DigiCert, 23 Dec 2026, 05:23 UTC,
  `GEL4.tsr`). One run.
- **The figures changed.** The first transcription came from scans 900 pixels wide. The archive serves these images about 4700 pixels wide, and there the figures are
  clear: of the 221 groups of the first reading only 84 stay as they were. Some words of the clear text changed as well (*Rapatriirung*, not *Reparirung*;
  *Reclamationen*, not *Parlamentiren*; *Unterthanen* read). Two groups stay doubtful and were left out of the count. We think the poor figures explain why the free shift
  missed the bar in the first test, and why 017 gave no sign of the table; that was not tested apart from the change of table and rule.
- Seen after the fact: on all four sheets the 2nd group is the null (counting the blotted one of 016), so the shift can be read off it, as with the 7th group in Paris.

To run again, in `verification/rome1870/measure4/`: `cc -O2 -o dp dp.c`, then `python -I -B mesure4.py ./dp`; in `measure3/`: `python -B mesure3.py ./dp 2000`.

## People

Gideon Rudhart was posted to the Paris legation in February 1869 and appears as Bavarian representative in the lists for 1871-1877
(Gesandtendatenbank, bavarikon; German Wikipedia). The envoy was Count Friedrich von Quadt-Wykradt-Isny (1868-1871 in the lists). Count
Bray-Steinburg was the minister in Munich. We found no outside source that says who ran the legation after Quadt left in July 1870.

## Prior art (22 Dec 2026)

- **Repository** (main 69c4edb7): `catalogue.json`, `research/leads.json`, `unsolved.htm`, all `targets/` (NOTES and keyhunt files) and
  `research/` searched for "Paris 1534", "Gesandtschaft Paris", "Quadt", "Rudhart", "22446", "Bray-Steinburg", and the catalogue and leads for Bavarian or
  Munich entries dated 1860-1879: nothing on this volume or on images 298 and 306. Pull requests and issues searched for "Paris 1534" and
  "Quadt", and the 94 open ones filtered by title and branch for Bavaria, Bray, Quadt, 1870 and 1534: only #3037, #3053 and
  #3078, other Bavarian codes (1804 and the 1860s).
- **DECODE** (public search): "Quadt", "Hohenzollern", "Paris 1534", "Bayerisches Hauptstaatsarchiv": no record. "Bray", "Gramont", "1870",
  "Munich", "Gesandtschaft": nothing on this affair. "Bavaria": only the first lines of the results were looked at.
- **Cryptiana** (S. Tomokiyo): the index page and the page crypto.htm searched for "Bavaria", "1870" and "Franco-Prussian": nothing. The other pages were
  not searched.
- **Bray-Steinburg, Denkwürdigkeiten (1901)**: the three machine texts on archive.org searched for Rudhart, Urlaub, Aufschluss, Namenslisten and
  Reisegelder, with near spellings: no telegram found. The pages on the debate of 18-19 July 1870 (126-132) were gone through in the machine text: none is
  printed there. The text is a poor reading of Fraktur, so this is weak evidence.
- **Rome sheets** (Päpstlicher Stuhl 816): this repository and its pull requests searched for "Ballesteros", "Feldafing" and "Stuhl 816", and two web searches: nothing.
  DECODE was not searched live for them, HCPortal gave an error, and the pages of Cryptiana behind crypto.htm were not opened.
- **Lord, The Origins of the War of 1870 (1924)**, full text: neither Quadt nor Rudhart.

**Not consulted:**

- R. Fester, *Briefe, Aktenstücke und Regesten zur Geschichte der Hohenzollernschen Thronkandidatur in Spanien* (1913): no text on archive.org, no pages
  shown on Google Books, HathiTrust refused our script;
- H. Oncken, *Die Rheinpolitik Kaiser Napoleons III.* (1926);
- M. Doeberl, *Bayern und die Bismarckische Reichsgründung* (1925) and his other works;
- K. Rack, on the German diplomats in Paris (2017), known only from a search-engine extract;
- the page images of Bray-Steinburg's memoirs;
- the Bavarian Hof- und Staatshandbuch for 1870;
- the Munich side of the correspondence and the cipher files of the Foreign Ministry in the BayHStA;
- the DECODE records of Bavarian archives beyond the first lines.

So we do not say that these texts are unpublished. References and corrections are welcome.

## Transcription doubts

- 298, group 36 - read: 69; checked: image, decode, transcription (second reader); the sense wants 97, taken as a slip and counted as a hole

## Four more texts in the same table (Jacob Houtrouw, 25 Dec 2026; issues #3751 and #3815)

Jacob Houtrouw (TheLightningCount), with Claude, CC BY 4.0. Files in `houtrouw/`; `python houtrouw/replay.py` undoes the transposition and decodes all four. `key.tsv` is unchanged; new cells are in `houtrouw/key_added.tsv`.

| Id | Shelfmark | Date | Chiffrant | Words sure |
|---|---|---|---|---|
| S1 | Gesandtschaft Päpstlicher Stuhl 502, image 33 | Munich, 23 Feb 1915 | 19, fifth from the end | 27 of 27 (26 with `key.tsv` alone) |
| S2 | the same, image 46 | Munich, 6 Dec 1915 | 99 | 1 of 1 (0 with `key.tsv` alone) |
| WA | Gesandtschaft Wien 1712, image 55 | Vienna, Feb 1870 | 33, first | 12 of 14 |
| WB | the same, image 56 | Vienna, 16 or 18 Feb 1870 | 37, first | 10 of 10 |

- **The null is the "Chiffrant".** The letters in Stuhl 502 give the word: one cell of the disk is empty, and its number, written at an agreed place, shows how far the disk was turned. This confirms the rule of the shift above.
- **1915:** a columnar transposition with a place name as key word lies over the disk (instruction of 20 January 1915, images 27-32). A number in front names the key word: 18 Burglengenfeld, 04 Schongau. From 1 January 1916 the key word is always Hindenburg.
- S1 has a decipherment of 1915 on image 34, and the answer of the legation names the word of S2. The contributor had read both before the last cells were fixed. The table of 1870, unchanged, gives 105 of the 106 numbers of S1 that carry a value.
- WA and WB have no clear text. WB is far above 4,000 shuffled tables. WA alone is too short to prove itself (18 of 240 shuffled tables with a free position do as well).
- The order signed "Pistel" (image 306) is most likely by Prestele, who signs letters on the disk in March to May 1870 (Stuhl 502, images 12-17); a copy of the Paris telegram has "Pestele".
- Disk still in use on 7 October 1916 for the traffic between the Cabinet and the legation (Stuhl 502, image 50).

## Remaining gaps

- "geben" in 298: blocker `workable` (the Munich draft of the telegram would settle it).
- Cells 41, 42 and 64 have no value; 22, 49 and 86 are probable (`houtrouw/key_added.tsv`): blocker `no-key-material`; none is needed for the six texts.
- WA: "Bray" (two numbers too many) and "räthe": blocker `too-short`.
- An independent reader for 298 and 306, and a blind second reader for the four Rome sheets.
- The other drafts of Gesandtschaft Päpstlicher Stuhl 816 have not been tried.

## Escalation

- siblings: done (17 images with clear text, volumes 1534 and 1535).
- clear-pages: looked through on reduced sheets, no decipherment seen.
- known-keys: Vienna and London codes of the 1860s, not applicable.
- print: open, see "Not consulted".

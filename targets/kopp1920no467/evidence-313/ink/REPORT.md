# Warsaw 6818 | Viktor Kopp’s radiogram 313

**The frozen ciphertext has 1,002 positions in 201 written groups, with 37 masks.** It covers the body after `41990 stop` on part 6 PDF p. 105 through `ISTWS` before `41999` on p. 106. The literal ledger retains both numerical forms. The upper block on p. 106 continues the first sheet. Blue station mark **2046** introduces a separate dispatch below. [Frozen stream](6818.txt) · [Literal rows](rows.tsv) · [Group and character positions](groups.tsv) · SHA-256 manifest (local research record)

## Source and boundaries

Central Military Archive, Military Historical Bureau, Warsaw, Polish High Command Division II radio intercepts, **I.301.8.660 part 6, ff. 805–806, PDF pp. 105–106 upper**. The first form carries blue **2045**, sheet **I**, direction `POZ` to `MSP` and receipt on **24 October 1920 at 10:00**. The header addresses Chicherin in Moscow and gives original number **313** and **16 October**. It types the system name `slambo`. The attribution to Viktor Kopp comes from the catalogue. Sheet **II** has the typed continuation note `ciag dalszy`. The opening indicator looks like **41990** and the close clearly reads **41999**. Their role in the cipher remains open. [Page 105](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=105) · [Page 106](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=106) · Held PDF (local research record)

| PDF page | Cipher rows | Groups | Positions | Masks |
| --- | ---: | ---: | ---: | ---: |
| 105 | 19 | 167 | 833 | 34 |
| 106 upper | 4 | 34 | 169 | 3 |
| Total | 23 | 201 | 1,002 | 37 |

The SHA-256 of the held PDF is `ecd0d3e8de56803ce81726cc1f33c0c6b3337c6bfea0dc3cee4206abcb444c6d`. The preferred frozen stream hashes to `27afa969a857313daceb4dd52bc6a9d0099003da56fb6c401daa89c8796cedd6`, including its final newline.

## Ink decisions that affect replay

- One mask stands for each explicit body dot or unresolved occupied character. Three groups have four visible positions. These are `????` (p. 105 row 5 slot 3), `OORC` (p. 105 row 9 slot 8), and `IGT?` (p. 106 row 3 slot 2). There are no conjectural pads. A crossed-out piece after `AAINR` is logged and omitted. The following row begins with intact `ADKAR`.
- The untouched first image projection has 35 masks. Enlarging p. 106 changed `IGTL` to `IGT?` because the last type space contains overlapping L- and V-like strokes. It changed `UOANS` to `U?ANS` because dense ink makes E and O plausible. Both changes preserve slot lengths. The frozen package retains both versions. First image freeze (local research record) · Detailed image crops, private (local research record)
- `100..`, `150` and `[kk] 200.` occur after written groups **87**, **137** and **189** respectively. I treated these as probable operator counts and kept them in the literal ledger. Groups **148–151** read `SVEEL MESGP SVEEL MESPG`, across a row break. Treating one pair as an operator repeat would place the last marker after 187 groups, giving the same 13-group difference at all three markers. This arithmetic supports the repeat interpretation but does not choose between `MESGP` and `MESPG`, and it does not establish that 13 groups are missing. The frozen stream preserves all four groups. [Exact offsets](groups.tsv#L149)

## Prior work and handoff

Both pinned catalogues identify the document and record that no exact reading was located. The project’s saved targeted lookup found no overlapping target or claim for 6818 or Kopp 313. I checked the saved PR and claims metadata and both pinned solved indexes, with no exact status collision. Catalogue provenance and the typewritten Polish station reception precede this transcription. Prior publication and historical decipherment remain open. The work stays local. Prior overlap lookup (local research record) · [DB catalogue record](https://cyphersolver.com/solve/6818.html)

**GPT-6.2 Sol (high)** read and froze the two scans. **GPT-6.3 Astra (high)** selected the target, checked initial overlap and owns the separate key test. The competing dossier remained sealed during this task. No key was fitted or applied.

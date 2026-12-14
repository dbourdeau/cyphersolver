# Key: Slater's Telegraphic Code (1890) with a private additive

**Codebook.** Robert Slater, *Telegraphic Code, to ensure secrecy in the transmission of telegrams*, 4th edition,
New York, American Code Company, 83 Nassau Street, 1890; Library of Congress HE7675 .S6 1890, LCCN 24016418;
archive.org `slaterroberttele00unse` (LoC scan). "All Editions of this Code are printed from identical plates";
the 1888 London printing, archive.org `telegraphiccodet00slatuoft` (University of Toronto), was used to cross-check
the OCR. Vocabulary 00001-24000 (A to Z) and 24001-25000 (Christian names, surnames, gods and heroes, places).

**Additive.** Code rank = plain rank + K (mod 25000); deciphering subtracts K:

| Correspondent | K | Documents |
|---|---|---|
| George Stephen ("Estevan") | 200 | 6186, 6193, 6206 |
| Marcus Daly | 400 | 6108, 6202, 6564 |

Example: *loquacious* 13539 − 200 = 13339 *line*; *Bosphorus* 24435 − 400 = 24035 *Conrad*.

**Files.**
- `slater1890_index.json`: rank → word, built by `scripts/build_vocab.py` from the two archive.org OCR texts
  (23 876 ranks; some gaps and a few off-by-one stretches). Frozen: it is the `sources/vocab.json` named in the
  pre-registration (SHA-256 8012f9e0bace3a23660641c5319cbfaa698457cbc53837a87b43e00b57d5ea39).
- `slater1890_patch.json`: 68 ranks added or corrected (paying 16139 added in the maintainer review, 9 Dec 2026). 12 come from the first patch, read on the raw OCR text where
  the parser had dropped them (D 6101, W 23501, by 3294, false 8779, hindrance 10811, horn 10940, I 11101, no 15140,
  Odyssey 15438, of 15439, off 15440, promise 17559). Of the original 63, the remaining 51 were read on the page images of the 1890 edition
  (archive.org leaves; rank r is on leaf n = 21 + ⌊(r − 1)/100⌋), except rank 1 (*A*, first word of the
  vocabulary; leaf n21 could not be fetched). Words checked on the pages: accepts 201, aconite 321 / absolute 121,
  Ægis 557, cantharides 3486, extended 8633 / extending 8634 / extensibility 8635 / extension 8636 / fascinate 8833 /
  fascinated 8834 / fascination 8836, Ham 10457, he 10611 / huffiness 11010 / huffish 11011, immortal 11240, idyl
  11137 / if 11138 / implore 11337 / implorer 11338, ideal 11114, injured 11901 / injury 11903 / interchange 12101 /
  intercommunicate 12102 / intercommunion 12103 / intercourse 12104, misfall 14431, outbreak 15679 / outburst 15680,
  pay 16137 / paying 16139 / permeation 16337 / permissively 16341, prefatory 17184, projection 17539, rheumatic
  19443 / rheumatism 19444, sparse 21343 / sparsely 21344, unexpected 22973, unfriendly 22991 / utensil 23191, Alice
  24154, antechamber 1129 / approximate 1329 / approximation 1330, absolutely 122 / absolution 123.
- `verification/vocab_patch_prereg.json`: the 12-rank patch used by the held-out run (frozen).

The page images are not committed (they are on archive.org).

## Five printed entries checked on 12 December 2026

Apply the patch **after** the frozen OCR index. The page links give the 1890 Library of Congress scan.
The printed page number appears above the table. The PDF numbers count from the first image.

| Rank | OCR index | Printed entry | Printed page | PDF page |
|---|---|---|---|---|
| 01104 | missing | Anomalous | 3 | [33](https://archive.org/details/slaterroberttele00unse/page/n32/mode/1up) |
| 05493 | missing | Co-operate | 14 | [76](https://archive.org/details/slaterroberttele00unse/page/n75/mode/1up) |
| 07345 | done | Do | 19 | [95](https://archive.org/details/slaterroberttele00unse/page/n94/mode/1up) |
| 08571 | explain | Expiring | 22 | [107](https://archive.org/details/slaterroberttele00unse/page/n106/mode/1up) |
| 12477 | ibing | Jibing | 32 | [146](https://archive.org/details/slaterroberttele00unse/page/n145/mode/1up) |

The [1888 printing, leaf n92](https://archive.org/details/telegraphiccodet00slatuoft/page/n92/mode/1up)
also gives *Dizzy*, *Do*, *Docile* at 07344–07346 and *Done* at 07394. In 1890 *Explain* is 08572.
The last two corrections do not contribute any coded word to these telegrams.

| Telegram | Code rank and word | Plain rank and word after subtracting 400 |
|---|---|---|
| 6108 | 01104 anomalous | 00704 aid |
| 6108 | 01422 Argentine | 01022 and |
| 6108 | 05893 Cromlech | 05493 co-operate |
| 6108 | 01595 assailing | 01195 any |
| 6108 | 22751 turf | 22351 thing |
| 6108 | 24378 Irene | 23978 you |
| 6108 and 6202 | 07745 eldest | 07345 do |
| 6564 | 08149 Equinoctial | 07749 election |
| 6564 | 05027 configurate | 04627 comes |
| 6564 | 15840 pain | 15440 off |

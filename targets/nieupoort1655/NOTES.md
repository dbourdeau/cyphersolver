# Willem Nieupoort and Johan de Witt, 1655: key from the letters of 1656 (catalogue 12209)

Status: in progress (25 December 2026: two of the three letters read in part; the key can be extended).

**The key is new to this repository; the clear text that gives it was already known.** The words above the numbers were written at the time, and the letters of 1656 were printed in clear in 1723-25, in the same volume. In his letters to De Witt from Westminster, 31 December 1655 to 3 March 1656, Nieupoort uses numbers 1-99 for letters and 100-600 for names, and somebody in The Hague wrote the words above them. We rebuilt the table from these glosses and tried it on the three letters of 1655 that were printed in 1723-25 without a reading.

| letter | result | cipher words | sure | probable | holes |
|---|---|---|---|---|---|
| 2 April 1655, Nieupoort to De Witt | **no match shown**, not read | 9 | 0 | 0 | 9 |
| 29 October 1655, De Witt to Nieupoort | same table, read in part | 8 | 4 | 0 | 4 |
| 19 November 1655, De Witt to Nieupoort | same table, read in part | 14 | 8 | 4 | 2 |

*minister* is counted as probable: the gloss *haer* gives 37 = h, and the word needs i.

What the November letter says: 285 (not identified) has a credential for a minister of the Elector of Brandenburg in England, named *Slezer*, and expects orders to go himself. See [reading](reading_nl.md) and [translation](translation_en.md).

## Sources

| | where | what |
|---|---|---|
| text | *Brieven geschreven ende gewisselt tusschen den heer Johan de Witt ...*, vol. III (1723-25), pp. 36, 134, 141-142 | numbers copied from `research/hunt_2026-12-23/print_runs2/messages.json`; compared on 25 December 2026 with the machine-read text of the volume (a local copy, archive.org brievengeschreve03witt), not with the page images |
| key | Nationaal Archief, The Hague, 3.01.17 (Johan de Witt), inv. 1664, views 0005-0032 | Nieupoort, Westminster, 14 January to 3 March 1656, with glosses |
| key | 3.01.17, inv. 1663, view 0006 | the same, 31 December 1655 |

Images: 900 px wide, except view 0016 of inv. 1664 (2000 px). No image is in this folder. **900 px is small for this hand**: 4 and 9, and 3, 5 and 8, are easily confused. The full-size scans should be read next. Views 0037-0151 of inv. 1664 and inv. 1665-1666 were not used.

The originals of the three printed letters were not looked for.

## The key

[key.tsv](key.tsv), written by [build_key.py](build_key.py): 46 letter numbers from glosses, 14 inferred from the letters of 1655, 2 probable, and 36 names or words. The tier says which is which.

The letters run in alphabetical order, one series on odd numbers and one on even numbers, each skipping some letters:

- odd: a 1-9, b 11-13, d 19-21, f 25, g 29-31, h 37 (disputed), i 39-43, k 45-49, m 51-55, o 63-67, s 77-81, v 83-93, z 99;
- even: c 4-6, e 8-26, l 36-40, n 42-54, p 62, r 64-74, t 78-84, w 88-90.

This order was noticed after the test. All the values inferred from the 1655 letters fall in their place in it, which supports them; it was not used to fill gaps in key.tsv, except 89 (marked as a guess).

Open conflicts: 37 (h in the gloss *haer*, i in *minister*); 82 or 12 in the gloss *te* (view 0027).

## The test

The [protocol](verification/protocol_fr.md) (in French), the two scripts and both copies were hashed before the run ([MANIFEST](verification/MANIFEST.sha256)); the hashes are local only, without an outside timestamp. The measure was run once ([RESULT](verification/RESULT.txt)).

**Not blind.** Before the protocol, the author had seen the numbers of 1655, had noticed by eye that four values fit *Beverningk*, and had recognised some words of the November letter.

| | result |
|---|---|
| each glossed run read with the key made from the others | 101 of 104 letters right; 104 of 124 covered; best of 1,000 shuffled keys 0.192 |
| October and November letters, Dutch trigram score | 8 of 10,000 shuffled keys do as well (bar: fewer than 10): passed, narrowly, on only 10 trigrams |
| April letter | one trigram only: **says nothing**, whatever its rank |

**Second copy.** Another AI agent copied numbers and glosses from the same images without seeing the first copy ([copy_B](verification/copy_B.tsv)). Of the 132 figures in the runs used, 42 differ or were already doubtful, most of them on the faint views; view 0016 has none. With only the figures on which both agree, the internal check is 69 of 69, but the 1655 score drops to 28 controls in 10,000, **which would miss the bar**. This check was added after the run ([RESULT_agreed](verification/RESULT_agreed.txt)).

**Blind reader.** An AI agent received the clear words around each run and four decodings, the real one and three from shuffled keys, in random order ([sheet](verification/blind_sheet.md), [answers](verification/blind_truth.json)). It chose the real one in all 8 runs of October and November, and completed *Beverningk*, *credentiael*, *minister*, *Slezer* and *ordre* by itself. For April it could not tell in three runs and chose a shuffled key in the fourth. It proposed *Strickland* for 69 78 29 36 30 45 60 76 48; that needs 29 = r and 36 = i against 29 = g and 36 = l in November, so it is only an idea.

**The print, found after the first version of this folder.** Volume III prints the letters of 1656 in clear, without numbers. The passages compared ([print_check.tsv](verification/print_check.tsv)) agree with our reading of the glosses and settle some that were hard to read: 342 is *Slezer*, 355 *Staten Generael*, 365 *Koninghsbergen*. They also give words for runs without a gloss (3 March 1656: *de reyse van de Princesse Royael*). The frozen files and the test were not changed.

## April 1655

81 92 18 and 79 90 16, both before a code number, differ by 2 throughout. With this table they give s.e and .we, not a word. A letter of early 1655 in the same volume says that De Witt had a key only up to 357 and asked for the rest (noted in the catalogue entry), so another table is possible. Not shown either way.

## Prior art

Searched on 25 December 2026: this repository (targets, catalogue, research), its issues and pull requests, for Nieupoort, Nieuwpoort, De Witt, 12209 and 3.01.17: no key and no reading of these letters. The edition of 1723-25 prints the letters of 1656 in clear but the three letters of 1655 with bare numbers. The keys of 1653-54 ([beuningen1653](../beuningen1653/NOTES.md), and the Beverningk-Nieupoort key of catalogue 11842) are other tables. The catalogue entry reports nothing in DECODE or in a local copy of Tomokiyo's pages. **Not searched**: *Brieven van Johan de Witt* and *Brieven aan Johan de Witt* (Fruin and Japikse), which may print these letters with a reading (only Japikse's short selection of 1918 was looked at, in machine-read text: nothing); Thurloe's State Papers for 1655-56.

## What is left

- Read the glossed pages again on full-size scans, and the rest of inv. 1664-1666.
- Use the whole printed clear text of 1656 with the full-size scans to extend the key.
- Values for 157, 112, 283, 285, 344, 375, 381, 396.
- Fruin and Japikse, for a clear text.
## Supplement of 25 December 2026: 3600 px key (`inv. 1663–1667`) and 10 letters (1655–1659)

Eight additional letters and two fuller 3600 px manuscript editions beside Brice Dudout's OCR files read 51 of 69 MS-bare cipher words strictly from direct glosses: Thurloe's complaints against Boreel's royalist ties and Mazarin's denial of Whitehall hostility (`1657-04-27`, `05-11`), French and English dispatches on Sweden, Poland, and Cromwell's death (`1657-04-06`, `1658-09-06`, `1659-01-31`), Anglo-Dutch commercial proposals (`1655-10-15`, `11-12`), and fuller readings of 29 October and 19 November 1655 (`1655-10-29_ms`, `1655-11-19_ms`). Contributed by Craig Vander Galien with AI agents. Craig Vander Galien checked eleven disputed signs by eye, blind, with four hidden control signs (here confirming `1659-01-31` s04 begins with `2` -> `290.`). The rest of the figures and readings were checked only by AI models (internal). Every existing file by Brice Dudout (including `key.tsv`, `COUNTS.json`, `reading_nl.md`, `translation_en.md`, and `verification/`) remains untouched; all new files live in [supplement_2026-12-25/](supplement_2026-12-25/README.md).

- **3600 px key (`supplement_2026-12-25/key_3600px.tsv`):** 474 glosses across `3.01.17 inv. 1663–1667` yield `77/99` directly glossed letter codes (`82 = t` confirmed on 9 witnesses; `36, 37, 45, 64` remain unglossed and held unread in the strict count, with parity order placing `37` in odd `i/j` `33–39` rather than even `h` `28–32`) and `100` directly glossed three-digit codes (`283 = Weijman`, `342 = Slezer`, `343/345 = de Cheurvorst van Brandenburgh`, `435 = Beverningh`, `188 = Engelandt`, `190/194 = de Protector`, `204/206 = Thurloe`, `264 = Boreel`, `523 = Mazarini`, `524 = Bordeaux Neufville`, `598 = Lockhart`, `100 = de Prins van Oraigne`, `113 = Coninck Carel`, `519 = Vranckrijck`, `350/353 = de geunieerde Provincien`). Thirteen gloss-direct values used in these 10 letters (`1, 3, 4, 12, 38, 63, 77, 89, 99, 113, 521, 548, 598`) were added from `inv. 1665–1667` after the v1 `inv. 1663–1664` freeze.
- **Counts across the 10 letters (`51/69` strict):** Complete / floor: `1657-04-27` (`7/7`), `1657-05-11` (`4/4` MS / `2/2` print), `1657-04-06` (`1/1`), `1658-09-06` (`1/1`), `1659-01-31` (`5/6` MS / `1/1` print, `290.` confirmed slip). Partial: `1655-11-12` (`6/8`), `1657-05-18` (`2/3`), `1655-10-15` (`7/11` MS / `2/5` print, exposing two 1724 mis-expansions of `353`). Fuller 3600 px MS editions: `1655-10-29_ms` (`7/10`) and `1655-11-19_ms` (`11/18`, fixing print `8913150.` -> MS `89/3/50 = van`; `selfver` masked as hole). Negative result left out: `1658-10-18` (`0/2`, open `203, 207`).
- **Clear-copy audit & checks:** No clear copy found in `1.01.02 inv. 11890, 5901, 11891, 5902` or Aitzema Vol. 4 (`bsb11055316`); `1.10.110 inv. 62–63, 66–67`, `1.01.02 inv. 5903, 12589.88–110`, and `1.01.50 inv. 1365` not checkable online. `docs/_replay.py nieupoort1655 --check` passes (`51` exact, `0` unmarked); `docs/_validate.py nieupoort1655 --write` recorded in `profile.json`.

## Transcription doubts

- `89 / 3 / 50` (`1655-11-19_ms` s04, `4:0377R`) - read: `89, 3, 50` (`van`); checked: image, decode, transcription; 3600 px manuscript scan shows slash-separated `89 / 3 / 50.`, proving Scheurleer Vol. 3 p. 141's `8913150.` is a print misreading of slashes as digits `1`.
- `290.` (`1659-01-31` s04, `1667:0022L` L12) - read: unread hole `[...]` (`290.`); checked: image, decode, transcription; blind eye check by Craig Vander Galien confirmed the first digit is `2` (`290.`, matching hidden control `2` in `292.`), an unglossed scribal slip for `190 = de Protector`, kept unread.
- `524.` (`1657-04-06` s01, `1665:0049R` L11) - read: `524` (`Bordeaux Neufville`); checked: image, decode, transcription; 3600 px scan and internal blind check confirmed `524.` (not `529.`).
- `34[...]` and `50,1,8,7[...]` (`1655-11-19_ms` s11 and s15, `4:0378L`) - read: unread holes `[...]`; checked: image, decode, transcription; final digit(s) clipped in right-edge binding gutter on `4:0378L` (Scheurleer p. 142 prints `343.` and `7,`), kept unread in strict manuscript count.
- `77,20,40,25,89,24,70` (`1655-11-19_ms` s14, `4:0378L`) - read: unread hole `[...]` (key output `selfuer`); checked: image, decode, transcription; all 7 tokens are clear and directly glossed, giving unattested `f+v` spelling `selfver` for *selver*, so masked as `[...]` and counted as a hole in `11/18`.

## Remaining gaps

- `2 April 1655` (`april`) - blocker: no-key-material; uses an earlier key prior to the October 1655 switchover (`inv. 4:0360R` on 15 October 1655 is the earliest surviving letter in the parity table).
- Open codes `112, 157, 161, 285, 290, 294, 341, 344, 375, 381, 396, 447, 553, 600` - blocker: open-codes; no contemporary manuscript gloss found across `3.01.17 inv. 1663–1667`.
- Unglossed letter codes `36, 37, 45, 64` and right-edge gutter clips on `4:0378L` (`34?`, `7?`) - blocker: no-key-material; `36=l`, `37=i/j`, `45=k`, `64=r` fit exact parity-order slots but lack a direct contemporary gloss in `inv. 1663–1667`.

## Escalation

- [x] siblings: all glossed sibling letters across `3.01.17 inv. 1663–1667` inspected at 3600 px (474 glosses extracted).
- [x] clear-pages: digitized `1.01.02 inv. 11890, 11891, 5901, 5902` searched page by page; no clear copy of the ciphered passages found (`1.10.110 inv. 62–63, 66–67` and `1.01.02 inv. 12589.*` undigitized).
- [x] known-keys: checked `beuningen1653`, `beverningk1653`, and `beuningen1666`; Nieupoort 1655–1659 uses its own two-column parity cipher.
- [x] print: searched Scheurleer Vol. 3 (page images), Fruin/Kernkamp/Japikse, Thurloe, and Aitzema Vol. 4.
- [x] key-rebuild: expanded from Brice Dudout's 900 px key (`46` alpha + `36` codes) to `77/99` alpha + `100` codes at 3600 px, directly glossing `82 = t`, `283`, `342`, `343`, `345`, `435`, `188`, `190/194`, `204/206`, `264`, `523`, `524`, `598` (`36, 37, 45, 64` remain unglossed and held unread).
- [x] retry: every bare passage re-decoded and internally audited across seven rounds; remaining holes are unglossed codes, gutter clips, or unglossed parity slots.

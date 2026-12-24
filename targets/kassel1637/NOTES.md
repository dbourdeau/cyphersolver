# A private list of 53 alchemical signs with their names in cipher, Kassel, before about 1637 (2° Ms. chem. 15)

Status: read. 153 of 154 cipher words on three leaves.
Key state: recovered. Twelve pairs of letters that change places.

New find, not in the catalogue. Found and solved by Jacob Houtrouw with Claude Opus 5.6 (issue #3426, 23 Dec 2026).

Universitätsbibliothek Kassel, 2° Ms. chem. 15 (not 4° Ms. chem. 15), ff. [58r](https://orka.bibliothek.uni-kassel.de/viewer/image/1589814289368/121/), [59r](https://orka.bibliothek.uni-kassel.de/viewer/image/1589814289368/123/) and [311r](https://orka.bibliothek.uni-kassel.de/viewer/image/1589814289368/627/). The library dates the volume 1580 to 1637; it is bound from many separate pieces. The list has no name and no date.

## What it is

Each row has a sign and, beside it, its name in cipher. F. 58r is complete, with 53 rows; f. 59r has the first 30 names and f. 311r 36. At the foot of f. 311r stands in clear "Azot. silentium." The names are German or Latin: metals, salts, materials and operations.

**Twelve of the first 13 signs are not in their usual sense.** They are folded around row 7 (lead), which has no partner. The Sun sign means sal ammoniac and the star of sal ammoniac means gold; the signs of Venus and saltpetre, Mars and vitriol, Mercury and sulphur, Jupiter and antimony change places in the same way. A stranger who met the Sun in a recipe written with this list would read gold for sal ammoniac. The contributor saw this after the reading.

An earlier reader wrote "sal armoniac" and "sal" in pencil beside rows 10 and 13 of f. 58r.

## The cipher

A substitution that works both ways: a-s, b-i, c-l, d-e, f-n, g-t, h-u, k-m, o-w, p-x, q-y, r-z. A dot divides words.

## How it was read

From the cipher. *Ascszkwfbsl* fits *Salarmoniac*, which gives nine letters. The values run both ways, and the pairs filled the gaps. The key was made from one small picture of f. 311r with 43 words; the 24 new words of the other rows then read with it unchanged (as reported). In 36 of the 39 signs that are built from capital letters, those letters stand in the name that the key gives: E and B for *Eisen Blech*, A and R for *Aqua Regis*.

Two of the three tests that the contributor set for a solver without hints missed narrowly: 304 of 310 letters (the line was 305) and 5 of 7 pairs (the line was 6). The third, on rows not seen before, passed. Both misses come from the same two letters.

## Count

`python decode.py --check`:

| Leaf | Names | Cipher words | Read |
|---|---|---|---|
| f. 58r | 53 | 74 | 74 |
| f. 59r | 30 | 34 | 33 |
| f. 311r | 36 | 46 | 46 |

It is a list and not running text, so it is filed as "not prose".

Statistical test (`docs/_validate.py`, model de-1500s): pass. The key scores -2.615 a letter; 200 random keys average -6.811, and the best key fitted to shuffled signs reaches -4.071.

The maintainers' AI agent read all three leaves on the scan on 23 Dec 2026. The rows agree with the transcription.

## Transcription doubts

- F. 59r, row 2 - read: H for K; checked: image, decode; the key gives *uercurius*. The writer made the same slip on f. 311r and corrected it there. Counted as a hole.
- F. 58r, rows 39, 40, 42, 45 and 46: single letters written over others - read: as filed; checked: image, decode.
- F. 58r, rows 46 and 50: *rectiuicirten*, *stratiuiciren* - read: u; checked: image, decode; as written, with u where one expects f.

## Who read it before

Not in Broszinski's catalogue (Manuscripta chemica in quarto, 2011) beyond the word Geheimschrift, the AI Decipherment Register (HCPortal copy of 23 Dec 2026), the HistoCrypt survey of alchemical ciphers (Lang, Zotov, Piorko 2024), or a web search. Kennedy's preprint (Zenodo, 26 Nov 2026) covers other Kassel volumes. The live DECODE list has two records that name Kassel, neither this manuscript (Tarruck Wheeler, 23 Dec 2026). Not seen: Schmitz and Winkelmann, Pharmazeutische Zeitung 106 (1961), which prints Kassel cipher alphabets A to H. The library's contents list calls f. 311r an alphabet in secret script. Broszinski's typescript catalogue of the folio volumes was not seen.

## Remaining gaps

- F. 59r, row 2: the writer's slip (too short to say more).

## Escalation

- The other leaves of the volume were not searched for recipes that use these signs; the contributor looked at eight pages between ff. 292r and 333r, which have the usual signs.

## Provenance and licence

Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.6. Licence: Jacob Houtrouw's transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3426. This does not cover the library's images; none are in this folder. No person has compared the transcription with the images.

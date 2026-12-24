# Munich and the Bavarian legation in Vienna, 1811 (BayHStA, Gesandtschaft Wien 1625): four-figure code rebuilt and tested; everything already known in clear

Status: **already known in clear; the new thing is the key.** The despatches from Munich in this volume were deciphered between the lines at the time. A key learned from 15 of these images was tested once on others kept out: **367 of 423 grade A values found in place (0.868), best of 200 permuted keys 0.161**. Two despatches carry no clear text between the lines, but **the minute in clear of each stands beside it in the same volume**. We do not claim any new reading.

Contributed by Brice Dudout, with Claude agents. No person has checked the transcriptions against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 1625**, "Politische Berichte", 1811: https://www.gda.bayern.de/mets/73aa9afa-a84e-4e50-9752-eb642b211474 . Found through the inventory of the site, by its shelfmark. No image is copied here.

| Piece | Images | Clear text | Use |
|---|---|---|---|
| No 2, Count Rechberg to the King, Vienna, 1 Jan 1811 | 007 right-008 | minute, images 005-007 left | key applied |
| The King to Rechberg, Munich, 11 Jan 1811 | 010 right-012 left | minute, images 012 right-013 left | key applied, compared |
| No 7, Munich, 3 May 1811 | 079-080 | between the lines | key |
| No 11, Munich, 30 Aug 1811 | 126-129 | between the lines | key |
| No 12, Munich, 22 Oct 1811, to M. de Koch, Rechberg being ill | 153-159 | between the lines | key |
| No 13, Munich, 19 Nov 1811 | 173-175 | between the lines | **kept out, test** |
| No 14, Munich, 27 Nov 1811 | 178-179 | between the lines | key |
| Munich, 13 Dec 1811 | 190-191 | between the lines | **kept out, test** |

The despatches from Munich are signed by the King, "Max. Joseph", and Montgelas, or by Montgelas alone. The volume names the envoy "Comte de Rechberg"; he should be Aloys von Rechberg (not in the text). The rest of the volume, some 180 images, was seen only as small pictures by a survey; images 001-008 and 014-030 were looked at by us at 900 pixels, where the only ciphered page is that of no 2.

**What they say.** Russia arms while Paris talks peace (3 May); the council of French bishops of 1811 and the investiture of bishops (30 August); the Tsar neither wants war nor shuns it, and Russia would ally with England if it came (22 October); Swiss visitors in Vienna and a libel on Masséna's retreat (19 November). On 11 January the King refuses Austrian consulates at Ratisbon and Prague: full text in `reading/11jan1811.md`, from the minute.

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/). They say nothing about AI analysis or text mining.

**How the images were taken.** On the night of 23 to 24 December 2026 (UTC 23:32 to 23:49) Claude agents drove Brice Dudout's own Chrome: ordinary browser identity, no login, nothing told the site an agent was at work. One tab, one stream; each image was opened by navigating to its IIIF address (`/full/max/0/default.jpg`), one call per image, then photographed as screenshots. No JavaScript loop, no script, no curl. It was still an automated series: 27 images listed in advance, 31 page loads, at least 15 seconds apart, 32 in the median, nobody watching each one. No refusal. The pictures at 900 pixels came from another run, a serial download inside a tab, one image about every 4 seconds.

## The code

Four-figure groups, about 1000 to 3800, in no alphabetical order: words, syllables, endings, a few phrases (3224 *et*, 1136 *de*, 1002 *que*, 1911 *empereur*, 2381 *russie*, 2031 *la France*). The figures are written without a break, or with points. **Nulls:** in many lines of the despatches from Munich one figure in five is struck through by the decipherer of the time, and there are long runs struck out or without clear text. The figures struck out are left out before the count.

It is not the code of 1799 or 1797 (`cetto1799`) nor that of 1804 (`gravenreuth1804`): of the grade A groups shared with each of their keys (130, 74 and 54), none has the same value.

- `key.tsv`: the tested key, 1,187 groups, 457 of grade A.
- `key_all_pages.tsv`: made after the test, the kept-out pages included: 1,321 groups, 534 of grade A. Not tested itself.

The program is that of `cetto1799`; it cuts the clear text into pieces, so an ending can stick to the wrong neighbour. Grade B values are proposals.

## Test

Protocol, choice of the pages kept out, copies, key and programs were hashed before the single run (local hashes only, `verification/GEL.txt`).

| | Result | Best of 200 permuted keys | Required |
|---|---|---|---|
| Grade A values found in order in the clear text of images 173-175 and 190-191 | **367 of 423 (0.868)** | 0.161 (mean 0.105) | 0.80, 60 groups, 0.30 above |
| Same, values of three letters or more (no bar set) | 245 of 272 (0.901) | 0.079 | - |

Two agents copied the figures (1,018 of 1,025 groups agree), a third the clear text. The copyists of the figures had the clear text on the same image and were told to ignore it.

**A second check, on the minute.** The figures of 11 January were decoded with the frozen key and the output hashed before the minute was opened. 182 of its 196 grade A values of three letters or more stand in the minute in the same order (0.929); best permuted key 0.137. The method was written down before the minute was opened; no bar was set. To run it again: `K1-clair.txt` (the minutes) and `N1-nombres.txt` (first copy of the figures), missing from the first version, are now in `verification/copies/`, with the hashes given in `GEL.txt`. The programs also need the tested key as `verification/cle.tsv`: `grep -v '^#' key.tsv > verification/cle.tsv`, then `python3 verification/outils/compare_minute.py`, which gives 182 of 196 again.

## The two despatches without clear text between the lines

1,293 groups copied by two agents: 1,287 agree. 639 have a grade A value, 453 a grade B value, 195 none. `decryption/` gives the mechanical output. When we took them for unread texts, we had not yet looked at the images next to them: the minute of 1 January 1811 is on images 005-007 left, that of 11 January on 012 right-013 left. The first minute was only looked at at 900 pixels, enough to follow it beside the decoded text (Metternich's welcome, the French ambassador, the annexations in the north, the Duke of Oldenburg, the consulate at Ratisbon); it is not transcribed here.

## Prior art (24 Dec 2026)

No key and no edition found on 24 Dec 2026. Searched: this repository, its pull requests and issues ("Rechberg", "Wien 1625"); two web searches, in German and in French. The papers of Eberhard Weis hold copies of letters from Montgelas to Rechberg, 1811-1823 (German Digital Library): **not opened**. **Not done:** printed works on Montgelas.

Searched later the same day:

- DECODE, public search without an account: no record for "Rechberg", "Montgelas", "Bayerisches Hauptstaatsarchiv" or "Gesandtschaft Wien". "Bavaria" gives 154 records. The archive stands there as "Bavaria Main State Archive"; sorted by place, its records are all from one volume, Kurbayern Äußeres Archiv 4591 (1475-1625). Nearest in date: Bavarian keys in British Library Add MS 32270, R8004 (from 10 June 1802, numerical) and R8005 to R8008 (1814-1838). Their images are marked as needing an account: **not opened, not compared with this key**.
- Cryptiana (its index, read in a saved copy, and the pages "Some German Ciphers: 1540-1815" and "Habsburg Codes and Ciphers", read online; the other pages not one by one): nothing on Rechberg or on 1811. The first page notes a Bavarian codebook used by Gravenreuth in 1805-1807, already cited in `gravenreuth1804`: **not compared with this key**. It also says that the King of Bavaria shared a code with the French until 1813.
- HCPortal (our copy of 23 Sept 2026: metadata of 1,493 cryptograms and an index of keys, not the live site): nothing on Rechberg, Montgelas or this archive.

## Remaining gaps

- 787 grade B values of `key_all_pages.tsv` - blocker: workable; the minutes of 1 and 11 January could be aligned with their 1,293 groups.
- Other volumes of the legation for 1810-1812 - blocker: not looked at.

## Limits

- The interlined pages used for the key were copied once. On image 154 left the last signs of a few lines are lost in the binding.
- `GEL.txt` names files under their working names: `cle.tsv` is `key.tsv` without the comment lines (same groups, grades and values; its column names were in French and some lines ended with a tab, so the hash differs); the list of alignments (`alignements.tsv`) is not included, `verification/outils/cle.py` writes it again.
- All copyists are Claude agents. Protocol and programs are in French.

# George Gerbier to Sir Balthazar Gerbier, London, 15/25 July 1653 (cat. 13086)

**Status:** read in part (45 of 54 cipher words exact = 83.3%, 9 with a wrong, missing or extra letter; 344 of 345 alphabetic numbers valued, `77` is a misprint; the person codes `109`, `115`, `124`, `229` are open).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break.** Daniel Bourdeau (23 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-23/print_runs/held.json`. The work in this folder was done without it.

## Source & Catalogue Correction
- **Author & Recipient:** Signed **Geo. Gerbier** (George Gerbier, p. 354) to **"Honored Father"** (**Sir Balthazar Gerbier**, whose former house at Bethnal Green—"Bednoll"—and affairs in Delft/Middelburg are discussed).
- **Printed edition:** Thomas Birch (ed.), *A Collection of the State Papers of John Thurloe, Esq.*, Vol. I (London, 1742), **pp. 352–354** (from Thurloe Vol. iv, p. 212). *(Note: catalogue `#13086` cites pp. 367–369; in Birch 1742 Vol. I the letter is printed on pp. 352–354, Internet Archive `collectionofstat01thur`, page images n381 to n383.)*
- **Catalogue:** Cyphersolver catalogue `#13086`. No decipherment is printed in Birch (1742).

## Cipher System
A clean alphabetical homophonic substitution on numbers `1–56` (with `g, h, i` placed at `1–8` and `a–f, k–y` running monotonically from `10` to `56`, 4 homophones per vowel and 2 per consonant):
- `1–2 = g`, `3–4 = h`, `5–8 = i`
- `10–13 = a`, `14–15 = b`, `16–17 = c`, `18–19 = d`, `20–23 = e`, `24–25 = f`
- `26 = k`, `27–28 = l`, `29–30 = m`, `31–32 = n`, `33–36 = o`, `37–38 = p`
- `41–42 = r`, `43–44 = s`, `45–46 = t`, `47–50 = u/v`, `51–52 = w`, `55–56 = y`
- Four three-digit codes (`109`, `115`, `124`, `229`) are open person nomenclator entries; `*` stands for the writer (George Gerbier) and the crossed-circle/solar symbol for the recipient (Sir Balthazar Gerbier).

## Minor 1742 Print / Copy Slips (all bracketed in `reading.md`)
- `R09` (`cha[r]itable`) and `R17` (`the[r]e`): the 1742 compositor split `42` (`r`) into `4. 2.` (`h g`).
- `R15` (`Mr. Sackvil[l]`): `77` is a print slip for `27` (`l`).
- `R32` (`ri[p]e`): `29` (`m`) is a slip for `37`/`38` (`p`).
- `R05` (`proffe[r] secret`), `R06` (`prejud[i]tial`): one letter supplied.
- `R02` (`re[a]ceave`), `R04` (`par[il]ament`), `R10` (`shed[d]ding`): here the bracketed letters do stand in the cipher (`reaceave`, `parilament`, `sheddding`); an extra letter counts as a hole, so these three words are not exact (`replay.json` counts them as exact: 48).

## Remaining gaps

- 9 words with a wrong, missing or extra letter (`proffe[r]`, `prejud[i]tial`, `cha[r]itable`, `Sackvil[l]`, `the[r]e`, `ri[p]e`, `re[a]ceave`, `par[il]ament`, `shed[d]ding`) - blocker: needs-physical-access; the 1742 print is the only copy online, and the manuscript (Bodleian, Rawlinson, Thurloe vol. iv, p. 212) would show whether the slips are the printer's
- the person codes `109`, `115`, `124`, `229` - blocker: open-codes; the letter does not say who they are

## Escalation

- [x] siblings: no other letter with this key is known here
- [x] clear-pages: Birch prints no decipherment
- [x] known-keys: the repository holds no other key of the Gerbiers (searched 28 December 2026); a letter from Bordeaux to Sir Balthazar of 1652 (catalogue 4721, Longleat) is said to be much in cipher, and its scan is not online
- [x] print: Birch (1742) compared number by number on pp. 352-354
- [x] key-rebuild: the whole letter table recovered
- [x] retry: the six words looked at again on the page

## Verification
- **Key replay (`docs/_replay.py`):** 0.0% unmarked differences across all 44 cipher runs (54 cipher words).
- **Statistical null control (`control.py`):** 10,000 random permutations of the 48 observed code-to-letter mappings (matched homophone multiplicity) give massive English bigram separation with 0/10,000 exceedances (p < 0.0001).

## Transcription doubts

- `4 2` (R09, R17) - read: 4 2; checked: image, decode; the print has the two figures apart, the word wants 42 (r).
- `77` (R15) - read: 77; checked: image, decode; no such letter number, the word wants 27 (l).
- `29` (R32) - read: 29; checked: image, decode; 29 is m elsewhere, the word wants 37 or 38 (p).

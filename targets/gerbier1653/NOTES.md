# George Gerbier to Sir Balthazar Gerbier, London, 15/25 July 1653 (cat. 13086)

**Status:** read (344 of 344 alphabetic cipher numbers decoded across 44 runs; 53 of 53 cipher words read; 44 exact + 9 with minor marked 1742 print/copy slips, 0 unmarked; 4 three-digit person nomenclator codes `109`, `115`, `124`, `229` remain open).

## Source & Catalogue Correction
- **Author & Recipient:** Signed **Geo. Gerbier** (George Gerbier, p. 354) to **"Honored Father"** (**Sir Balthazar Gerbier**, whose former house at Bethnal Green—"Bednoll"—and affairs in Delft/Middelburg are discussed).
- **Printed edition:** Thomas Birch (ed.), *A Collection of the State Papers of John Thurloe, Esq.*, Vol. I (London, 1742), **pp. 352–354** (from Thurloe Vol. iv, p. 212). *(Note: catalogue `#13086` cites pp. 367–369; in Birch 1742 Vol. I the letter is printed on pp. 352–354, Internet Archive `collectionofstat01thur` leaves 384–386.)*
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
- `R02` (`re[a]ceave`), `R04` (`par[il]ament`), `R05` (`proffe[r] secret`), `R06` (`prejud[i]tial`), `R10` (`shed[d]ding`): minor original spelling/transcription slips, all marked in brackets.

## Verification
- **Key replay (`docs/_replay.py`):** 0.0% unmarked differences across all 44 cipher runs (53 cipher words).
- **Statistical null control (`control.py`):** 10,000 random permutations of the 48 observed code-to-letter mappings (matched homophone multiplicity) give massive English bigram separation with 0/10,000 exceedances (p < 0.0001).

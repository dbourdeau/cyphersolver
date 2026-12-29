# garachanine1876a: Milutin Garašanin's secret diplomatic letters No. 1 and No. 3 (April–May 1876, Academy of Athens items 180517 and 180548)

Status: finished (ciphertext-only recovery of the 24-token `LEXICOGRAPHIE STRATÉGIQUE` key phrase at Shift 16 `a → a`; 222/223 = 99.6% read on Letter No. 1 and 99/99 = 100.0% read on Letter No. 3; sibling keys in `garachanine1876b` and `garachanine1876c`).

## Provenance and image rights

- **Archive:** Academy of Athens, Research Centre for the Study of Modern Greek History (KEINE), Rizos Rangavis Family Archive (`Αρχείο Οικογένειας Ρίζου Ραγκαβή`, `2. 27 ΑΡ/Αλ1`), Folder 32-02 (`Φάκ. 32: Έγγραφα 1874–1880`):
  - **Item `180517`** (`0051–0055`, 5 pages): Letter No. 1, dated Grocka (`Tlqrha` = `Grozca`), 9/21 April 1876 (`https://digitallibrary.academyofathens.gr/archive/item/180517`).
  - **Item `180548`** (`0072–0074`, 3 pages): Letter No. 3, dated Grocka, 24 April / 9 May 1876 (`https://digitallibrary.academyofathens.gr/archive/item/180548`).
- **Image rights:** Public open-access PDFs downloaded from `digitallibrary.academyofathens.gr` for research; no images or PDFs are committed in this folder.

## How the cipher works

Both letters use a word-divided 24-symbol monoalphabetic substitution on French (24-letter plain alphabet `a b c d e f g h i j l m n o p q r s t u v x y z`, omitting `k` and `w`), interspersed with clear French prose. The 24 cipher symbols are the 24 letters of the French key phrase **`LEXICOGRAPHIE STRATÉGIQUE`** (`l e x i c o g r a p h i₂ e₂ s t r₂ a₂ t₂ e₃ g₂ i₃ q u e₄`), with occurrence numbers `2`, `3`, `4` distinguishing repeated letters (`e` occurs four times, `i` three times, `r, a, t, g` twice each).

For Letters No. 1 and No. 3, the phrase is rotated by **Shift 16** (`l → r`, `a → a`):

```text
Plain:  a  b  c  d  e  f  g  h  i  j  l  m  n  o  p  q  r  s  t  u  v  x  y  z
Cipher: a  p  h  i2 e2 s  t  r2 a2 t2 e3 g2 i3 q  u  e4 l  e  x  i  c  o  g  r
```

In Letter No. 1 (`180517`), the occurrence digits `2, 3, 4` are written as small subscripts; in Letter No. 3 (`180548`), they are written inline at letter height (with cursive `2` resembling `z`, `3` as `3`). One worked line (Letter No. 1, opening sentence):

- `pe2e3tlai2e2` → `p=b, e2=e, e3=l, t=g, l=r, a=a, i2=d, e2=e` → **Belgrade**
- `xle2i3xe2` → `x=t, l=r, e2=e, i3=n, x=t, e2=e` → **trente**
- `g2qa2e uaeee2` → `g2=m, q=o, a2=i, e=s` / `u=p, a=a, e=s, e=s, e2=e` → **mois passé**

Sibling letters in the same folder use the same 24-token key phrase at two other rotations and are packaged separately under the one-folder-per-key convention: `garachanine1876b` (Letter No. 2, `180532`, Shift 9 `a → r₂`, carrying the explicit key indicator `2r : a`) and `garachanine1876c` (Letter No. 4, `180569`, Shift 19 `a → o`).

## What was happening

In March 1876, during the Great Eastern Crisis on the eve of the Serbo-Ottoman War (declared June 1876), the Serbian artillery officer and future Prime Minister **Milutin Garašanin** (1843–1898, son of Ilija Garašanin, writing from the family estate at Grocka near Belgrade under the cipher pseudonym **`Goroun`** = Serbian *gorun*, "oak") returned from a secret mission to Athens aimed at coordinating a simultaneous Serbian–Greek uprising against the Ottoman Empire.

- In **Letter No. 1 (9/21 April 1876)**, he reports his arrival in Belgrade on 30 March and his briefing to Prince Milan Obrenović and the Serbian government on the Athens committee, the Greek leaders (naming Ornstein, Byzantios, Coroneos, Olivier, and Madame Boulgaris), and the Greek government. He confirms Serbian army mobilization and supplies moving to the frontier, warns against the indiscretion of the Greek consul in Belgrade ("New-York"), and insists that Athens must wait for the signal from Belgrade before starting action against the Turks.
- In **Letter No. 3 (24 April / 9 May 1876)**, he reports the Serbian cabinet reshuffle (the fall of the Kaljević ministry and rise of the Ristić "action" ministry), explains that he has broken off his official solidarity with the new ministers out of distrust while continuing to send private reports, and adds his direct mailing address in the left margin (*Garachanine, Grocka près Belgrade, Serbie*).

Both letters are preserved in the papers of **Alexandros Rizos Rangavis** (Greek Envoy Extraordinary and Minister Plenipotentiary in Berlin, 1874–1886).

## Earlier work

No prior decipherment or published reading was found in the Academy of Athens digital repository, DECODE, or web searches.

## Verification

- **Blind image check (by a separate AI agent):** A second agent given only the key tables and compact grayscale page crops (without seeing our transcriptions or readings) transcribed all cipher words on `180517` pp. 1 and 5 (83 words, 431 tokens) and `180548` pp. 1, 2R, and 3 (64 words, 360 tokens). Raw blind agreement was 89.2% of words / 97.4% of tokens on `180517` and 90.6% of words / 94.4% of tokens (95.1% words / 99.1% tokens boundary-adjusted) on `180548`. Every discrepancy was adjudicated directly against zoomed crops, catching two substantive first-pass misreadings (`i2qi3i3e2e2e` = *données* in `180517` p. 3; `i2e2halxe2l` = *d'écarter* in `180548` p. 2L) and restoring all genuine manuscript slips diplomatically.
- **Image-only vs main counts:**
  - `180517`: 223 cipher words (1237 tokens). Every word except 1 ink-blotted terminal letter (`e2e3e3e2?` = `elle[s]`, p. 1 L21) is legible from the image alone: **222/223 (99.6%)** image-only, **222/223 (99.6%)** main count (1 hole: ink blot; 10 minor single-letter writer slips such as `allace2` = `arr[i]vé`, `hre2se` = `c[h]efs`, `Qlexe2a2i3` = `Or[n]stein` are preserved diplomatically and bracketed in `reading_180517.md`).
  - `180548`: 99 cipher words (532 tokens). All 99/99 (100.0%) read (1 faded `q` on the fold crease in `uqlxai3x` = *portant* is faintly visible on the zoom crop; 2 minor single-letter writer slips `lqule2` = `ro[m]pre`, `hrqee2` = `c[h]ose` are preserved diplomatically and bracketed in `reading_180548.md`).
- **Statistical validation (`docs/_validate.py`):** Run against `fr-modern` over all 1769 tokens (recorded in `profile.json`).
- **Key replay (`docs/_replay.py garachanine1876a --check`):** Reproduces with 0 unmarked differences.

## Remaining gaps

- `180517`, p. 1, final line (`e2e3e3e2?` → `elle[s]`): 1 of 223 cipher words — blocker: `illegible`; a dark ink blot / paper hole obscures the final sign (`e` = `s`).

## Transcription doubts

- `180517` p. 1 L21 (`e2e3e3e2?`) — read: `elle[s]`; checked: image, decode; ink blot covers final sign (`e` = `s`), counted as 1 hole.
- `180517` p. 1 L6 (`allace2`), L12 (`hre2se`), L14 (`e2i3xle2g2a2ce2`), L17 (`raixe2`), p. 2L L12 (`hre2ri3qie`), L19 (`xqix`), p. 4 L1 (`cqal`), L12 (`le2he2cqal`), p. 5 L3 (`e3e2lpa2e2`), L11 (`Qlexe2a2i3`) — checked: zoomed crops, blind verifier; genuine writer slips (omitted subscript `2`, `c` for `e`, `e3` for `E`, omitted `i3`), kept verbatim in `transcription_180517.txt` and bracketed in `reading_180517.md`.
- `180548` p. 2L L4 (`lqule2`), p. 2R L11 (`hrqee2`) — checked: zoomed crops, blind verifier; genuine writer slips (`ro[m]pre`, `c[h]ose`), kept verbatim and bracketed.
- `180548` p. 3 L10 (`uqlxai3x`) — read: `portant`; checked: zoomed crop, blind verifier; the `q` sits on a faded fold crease (`u[q]lxai3x`) with faint ink visible.

## Escalation

- [x] siblings: all 15 items in Folder 32-02 and item `181290` checked; the other two cipher letters in the same series are packaged in `garachanine1876b` (Shift 9) and `garachanine1876c` (Shift 19); remaining items in Folder 32-02 and item `181290` are clear text only, nothing further.
- [x] clear-pages: checked full PDFs of `180517` and `180548`; no contemporary decipherment or clear copy attached.
- [x] known-keys: key phrase `LEXICOGRAPHIE STRATÉGIQUE` recovered ciphertext-only and confirmed across all three shifts (`garachanine1876a`, `garachanine1876b`, `garachanine1876c`).
- [x] print: searched Academy of Athens repository, DECODE, and web literature; no published decipherment found.
- [x] key-rebuild: complete 24-token table recovered.
- [x] retry: blind second check by a separate AI agent resolved all first-pass misreadings and verified every writer slip on zoomed crops.

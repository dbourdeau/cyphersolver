# garachanine1876b: Milutin Garašanin's secret diplomatic letter No. 2 (16/28 April 1876, Academy of Athens item 180532)

Status: finished (ciphertext-only recovery of `LEXICOGRAPHIE STRATÉGIQUE` at Shift 9 `a → r₂`, matching the manuscript's key indicator `2r : a`; 228/228 = 100.0% of cipher words read; sibling keys in `garachanine1876a` and `garachanine1876c`).

## Provenance and image rights

- **Archive:** Academy of Athens, Research Centre for the Study of Modern Greek History (KEINE), Rizos Rangavis Family Archive (`Αρχείο Οικογένειας Ρίζου Ραγκαβή`, `2. 27 ΑΡ/Αλ1`), Folder 32-02 (`Φάκ. 32: Έγγραφα 1874–1880`), item **`180532`** (`0058–0065`, 8 pages): Letter No. 2, dated Grocka (`Grozca`), 16/28 April 1876 (`https://digitallibrary.academyofathens.gr/archive/item/180532`).
- **Image rights:** Public open-access PDF downloaded from `digitallibrary.academyofathens.gr` for research; no images or PDFs are committed in this folder.

## How the cipher works

The same 24-token `LEXICOGRAPHIE STRATÉGIQUE` substitution alphabet (`l e x i c o g r a p h i₂ e₂ s t r₂ a₂ t₂ e₃ g₂ i₃ q u e₄`) used in `garachanine1876a` and `garachanine1876c`, rotated here to **Shift 9** (`l → j`, `a → r₂`). Directly beneath the place name `Grozca` on page 1, the manuscript carries the tiny key-setting indicator **`2r : a`** (meaning the 2nd `r`, i.e., `r₂`, stands for plaintext `a`):

```text
Plain:  a  b  c  d  e  f  g  h  i  j  l  m  n  o  p  q  r  s  t  u  v  x  y  z
Cipher: r2 a2 t2 e3 g2 i3 q  u  e4 l  e  x  i  c  o  g  r  a  p  h  i2 e2 s  t
```

One worked line (page 4, referring to the Cretan insurrection of 1866–1869):

- `Er2` → `E=L, r2=a` → **La**
- `qhg2rrg2` → `q=g, h=u, g2=e, r=r, r=r, g2=e` → **guerre**
- `e3g2` → `e3=d, g2=e` → **de**
- `T2r2ie3e4g2` → `T2=C, r2=a, i=n, e3=d, e4=i, g2=e` → **Candie**

## What was happening

Writing on 16/28 April 1876, alarmed by a telegram from Athens suggesting that Greek committees were about to launch premature action against the Ottoman Empire, Milutin Garašanin urges strict coordination. He cites the bitter precedent of the Cretan insurrection ("la guerre de Candie", 1866–1869), details Serbian military preparations (artillery deployed to the frontier, munitions distributed, field ovens concentrated, war loan under negotiation, readiness expected in four to six weeks), promises that Serbia will send the funds agreed in Athens to spark uprisings in the Greek border provinces once ready, and warns of a major geopolitical contingency: the upcoming Berlin meeting of the Three Emperors' League might authorize Austria-Hungary to occupy the insurgent provinces and even Serbia militarily, reducing Serbia to silence.

## Earlier work

No prior decipherment or published reading was found in the Academy of Athens digital repository, DECODE, or web searches.

## Verification

- **Blind image check (by a separate AI agent):** A second agent given only the frozen Shift-9 table and compact grayscale crops (without our reading) transcribed all cipher words on pp. 5L, 6, and 7 (91 words, 527 tokens; adjusted blind agreement 82.8% words / 93.2% tokens), catching three substantive first-pass misreadings (`pg2rxg2` = *terme*, `e3i2e4g2ie3rr2` = *d[e]viendra* followed by plaintext *possible*, and `r2h ae4eg2it2g2` = *au silence*) and confirming every genuine writer slip on zoomed crops.
- **Image-only vs main counts:** 228/228 cipher words (1377 tokens, **100.0%**) read from the image alone (0 holes; 10 minor single-letter writer slips such as `t2e4re4qg2ip` = `[d]irigent`, `prr2i2he2` = `trav[a]ux`, `e3cicg2g2` = `don[n]ée`, `e3i2e4g2ie3rr2` = `d[e]viendra` are preserved diplomatically in `transcription_180532.txt` and bracketed in `reading_180532.md`).
- **Statistical validation (`docs/_validate.py`):** Run against `fr-modern` over all 1377 tokens (recorded in `profile.json`).
- **Key replay (`docs/_replay.py garachanine1876b --check`):** Reproduces with 0 unmarked differences.

## Remaining gaps

- None in the cipher text (all 228 cipher words read).

## Transcription doubts

- `qchi2g2r`t (p. 2L, twice) — read: `gouvert`; checked: image, decode; the final superscript `t` is written in plain French (on p. 7 L4 `qchi2p`, the superscript is cipher `p` = `t`).
- `rg2or2rpe4` (p. 5L), `tr2xor2qig2` (p. 5L), `r2t2e4i2e4pg2` (p. 5L), `t2e4re4qg2ip` (p. 5L), `prr2i2he2` (p. 5L), `e4g2xr2e4ig2a` (p. 5L), `xexg2ip` (p. 5L), `e3i2e4g2ie3rr2` (p. 5L), `e3cicg2g2` (p. 6), `t2cit2g2rpg2r` (p. 7) — checked: zoomed crops, blind verifier; genuine writer slips kept verbatim in `transcription_180532.txt` and bracketed in `reading_180532.md`.

## Escalation

- [x] siblings: packaged alongside `garachanine1876a` (Shift 16) and `garachanine1876c` (Shift 19); remaining items in Folder 32-02 and item `181290` checked, clear text only, nothing further.
- [x] clear-pages: checked all 8 pages of `180532`; no contemporary decipherment or clear copy attached.
- [x] known-keys: Shift 9 (`a → r₂`) matches the manuscript indicator `2r : a` and the same `LEXICOGRAPHIE STRATÉGIQUE` key phrase recovered from `garachanine1876a`.
- [x] print: searched Academy of Athens repository, DECODE, and web literature; no published decipherment found.
- [x] key-rebuild: complete 24-token table verified.
- [x] retry: blind second check by a separate AI agent corrected three first-pass word misreadings and verified every slip on zoomed crops.

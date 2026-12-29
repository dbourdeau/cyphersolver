# garachanine1876c: Milutin Garašanin's secret diplomatic letter No. 4 (6/18 May 1876, Academy of Athens item 180569)

Status: finished (ciphertext-only recovery of `LEXICOGRAPHIE STRATÉGIQUE` at Shift 19 `a → o`; 32/33 = 97.0% of cipher words read, 1 hole on a writer-garbled proper name `E3r2sepqo3`; sibling keys in `garachanine1876a` and `garachanine1876b`).

## Provenance and image rights

- **Archive:** Academy of Athens, Research Centre for the Study of Modern Greek History (KEINE), Rizos Rangavis Family Archive (`Αρχείο Οικογένειας Ρίζου Ραγκαβή`, `2. 27 ΑΡ/Αλ1`), Folder 32-02 (`Φάκ. 32: Έγγραφα 1874–1880`), item **`180569`** (`0080–0082`, 3 pages): Letter No. 4, dated Grocka (`I2qe3cro` = `Grozca`), 6/18 May 1876, signed `Gabriel` (`https://digitallibrary.academyofathens.gr/archive/item/180569`).
- **Image rights:** Public open-access PDF downloaded from `digitallibrary.academyofathens.gr` for research; no images or PDFs are committed in this folder.

## How the cipher works

The same 24-token `LEXICOGRAPHIE STRATÉGIQUE` substitution alphabet (`l e x i c o g r a p h i₂ e₂ s t r₂ a₂ t₂ e₃ g₂ i₃ q u e₄`) used in `garachanine1876a` and `garachanine1876b`, rotated here to **Shift 19** (`l → u`, `a → o`), with occurrence digits `2, 3, 4` written inline:

```text
Plain:  a  b  c  d  e  f  g  h  i  j  l  m  n  o  p  q  r  s  t  u  v  x  y  z
Cipher: o  g  r  a  p  h  i2 e2 s  t  r2 a2 t2 e3 g2 i3 q  u  e4 l  e  x  i  c
```

Across pages 1 and 2, Garašanin systematically wrote crossed **`t`** (which maps to `j`, immediately adjacent to `s = i` in the key phrase) for plaintext **`i`** across 9 words (15 tokens: *lien, direct, préparatifs, militaires [×2], ravitaillement, Utilisera, relation, Berlin*), reverting to `s = i` on page 3 (*Ornstein*, *Oliv[ier]*). This `i/j` interchange is folded in `docs/_replay.py` and documented verbatim in `transcription_180569.txt`.

One worked line (page 2R, on the Berlin Memorandum conference of May 1876):

- `r2o` → `r2=l, o=a` → **la**
- `re3t2hpqpt2rp` → `r=c, e3=o, t2=n, h=f, p=e, q=r, p=e, t2=n, r=c, p=e` → **conférence**
- `ap` → `a=d, p=e` → **de**
- `gpqr2tt2` → `g=b, p=e, q=r, r2=l, t=j/i, t2=n` → **Berlin**

## What was happening

Writing on 6/18 May 1876 after resigning from official liaison with the new Serbian cabinet (Letter No. 3, `garachanine1876a`), Milutin Garašanin — now signing as `Gabriel` — writes to his Athens correspondent about forwarding letters to "the colonel" and to Nasco (at Pest, the same agent sought in Letter No. 1). He apologizes for the arduous decipherment required by his earlier letters, reports that Serbian military preparations and field provisioning (*ravitaillement des troupes en campagne*) are nearly finished, notes that the outcome of the Berlin Conference (the Berlin Memorandum of 13 May 1876) will weigh heavily on Serbia's course, and confirms that he has indirectly passed his correspondent's dispatch to the Serbian government while his replacement prepares to resume contact with Athens ("Marseille").

## Earlier work

No prior decipherment or published reading was found in the Academy of Athens digital repository, DECODE, or web searches.

## Verification

- **Blind image check (by a separate AI agent):** A second agent given only the frozen Shift-19 table and compact grayscale crops (without our reading) transcribed all 33 cipher words across all 3 pages of `180569`. That blind check uncovered the writer's systematic `t` (`j`) for `s` (`i`) usage on pp. 1–2R (9 words, 15 tokens) as well as three genuine single-letter slips (`g2qpg2oqoe4te4hu`, `re3t2pt2l`, `Re3qe3t2ee3u`) and confirmed the invalid token `o3` in `E3r2sepqo3` on p. 3 L16.
- **Image-only vs main counts:** 32/33 cipher words (**97.0%**, 221 tokens) read from the image alone (1 hole: writer-garbled proper name `E3r2sepqo3` at p. 3 L16, which decodes mechanically as `Oliver?` with invalid token `o3` for `e3 = o`, clearly intended for *Olivier* who is named alongside Ornstein and Coroneos in Letters No. 1 and No. 2).
- **Statistical validation (`docs/_validate.py`):** Run against `fr-modern` over all 221 tokens (recorded in `profile.json`).
- **Key replay (`docs/_replay.py garachanine1876c --check`):** Reproduces with 0 unmarked differences.

## Remaining gaps

- `180569`, p. 3, L16 (`E3r2sepqo3` → `Oliver?`, 1 of 33 cipher words) — blocker: `illegible`; the writer penned `o3` (not in the 24-token table, a slip for `e3 = o`) and omitted the second `i` in *Olivier* (cf. `Qe3a2ca2e2l` in `180517` and plaintext `Olivier` in `180532`). Counted honestly as 1 hole.

## Transcription doubts

- `t` for `s` (`i`) on pp. 1–2R (9 words: `r2tpt2`, `atqpre4`, `g2qpg2oqoe4te4hu`, `a2tr2te4otqpu` [×2], `qoete4otr2r2pa2pt2e4`, `Le4tr2tupqo`, `qpr2oe4te3t2`, `gpqr2tt2`) — checked: zoomed crops, blind verifier; unmistakable crossed `t` (`j`) in ink, kept verbatim in `transcription_180569.txt` (folds under `i/j`).
- `g2qpg2oqoe4te4hu` (p. 2L, extra `e4`), `re3t2pt2l` (p. 3, missing `e4`), `Re3qe3t2ee3u` (p. 3, `e` for `p`) — checked: zoomed crops, blind verifier; genuine writer slips kept verbatim and bracketed in `reading_180569.md`.
- `E3r2sepqo3` (p. 3 L16) — checked: micro-zoom crop, blind verifier; unmistakable `o3` (off-table slip for `e3 = o`), kept verbatim and counted as 1 hole.

## Escalation

- [x] siblings: packaged alongside `garachanine1876a` (Shift 16) and `garachanine1876b` (Shift 9); remaining items in Folder 32-02 and item `181290` checked, clear text only, nothing further.
- [x] clear-pages: checked all 3 pages of `180569`; no contemporary decipherment or clear copy attached.
- [x] known-keys: Shift 19 (`a → o`) of the `LEXICOGRAPHIE STRATÉGIQUE` key phrase recovered from `garachanine1876a` and `garachanine1876b`.
- [x] print: searched Academy of Athens repository, DECODE, and web literature; no published decipherment found.
- [x] key-rebuild: complete 24-token table verified.
- [x] retry: blind second check by a separate AI agent audited all 33 cipher words on zoomed crops.

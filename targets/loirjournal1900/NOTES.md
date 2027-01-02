# loirjournal1900: 6., 21., and 14. (Loir / Li) in Le Journal, 9 and 23 June 1900

Status: **read**
Key state: recovered

Not in the catalogue. Previously listed as three unread OCR rows (`original_id = 9930, 9714, 9715`) in `research/audit_2026-12-13_french_shifts/review.tsv`. *Le Journal* (Paris), *Petite Correspondance*, BnF Gallica. No archival scan is redistributed here.

- Saturday 9 June 1900 (Neuvième année, N° 2810), p. 8, headed `6.`, [bpt6k7625340h](https://gallica.bnf.fr/ark:/12148/bpt6k7625340h/f8.item): 223 ciphertext letters, 36 of 41 cipher words exact (87.8%, 5 marked compositor slips, 219 of 223 letters exact): read.
- Saturday 23 June 1900 (Neuvième année, N° 2823), p. 8, headed `21.`, [bpt6k7625354j](https://gallica.bnf.fr/ark:/12148/bpt6k7625354j/f8.item): 146 ciphertext letters, 32 of 32 cipher words exact (100.0%, 0 slips, 146 of 146 letters exact): read.
- Saturday 23 June 1900 (Neuvième année, N° 2823), p. 8, headed `14. —`, [bpt6k7625354j](https://gallica.bnf.fr/ark:/12148/bpt6k7625354j/f8.item): 112 ciphertext letters, 19 of 22 cipher words exact (86.4%, 3 marked compositor slips, 108 of 112 letters exact): read.

Together 87 of 95 cipher words read verbatim from the recovered key (91.6%; 473 of 481 ciphertext letters exact = 98.3%), 8 marked compositor-slip words, 0 silent diffs, 0 unread holes. Method: key recovered from ciphertext-only (`first_break: true`).

## Found before

No earlier reading was found in this repository, on Didier Müller's *Le Figaro* list, in open GitHub issues/PRs, or on the web. All three notices appeared as unread rows (`original_id = 9930, 9714, 9715`) in `research/audit_2026-12-13_french_shifts/review.tsv` because the cipher shifts a 25-letter French alphabet (omitting `w`) by +5 rather than a standard 26-letter Caesar shift.

## The key

25-letter French-alphabet shift (`+5 mod 25` over `a b c d e f g h i j k l m n o p q r s t u v x y z`, omitting `w`; `key.json`):

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v x y z
Cipher: f g h i j k l m n o p q r s t u v x y z a b c d e
```

Twenty-three plaintext letters (`a..v, x, y`) are attested verbatim in clean French words; `p->k` and `e->z` follow from the 25-letter shift rule (and occur in the compositor slips `rjxhp` and `exfsi`).

## Why the key is right

- **Unified 3-notice correspondence over 481 letters:** One 25-letter shift reads all three notices (481 ciphertext letters, 95 cipher words, 19.24 tokens per symbol type) into a single coherent correspondence between the same writer and "Li" / "Loir" involving the "secrétaire" and poste restante at the Grand Hôtel (`{LOIR BR} du Grand Hôtel` on 9 June; `Loir, bureau restant [G]rand Hôtel` on 23 June, printed immediately beneath a cleartext notice `LOIR. — Pourquoi n'écris-tu pas dans Journal ? Ai gros chagrin pense que tu m'oublies, — Amitiés.`). Notice `21.` (23 June 1900) decodes 32 of 32 words (146 of 146 letters) verbatim with zero errors.
- **Control 1 (2,000 random 25-letter bijections on frozen repo French LMs via `control.py`):**
  - `fr-modern.o4.ns`: real = `-2.1963`, random = `-8.0991 ± 0.7361`, `z = +8.02`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-1.9347`, random = `-9.3830 ± 0.6545`, `z = +11.38`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts with identical word lengths and symbol frequency distribution, solved by the same SA optimizer on `fr-modern.o5.sp` via `control.py`):**
  - `fr-modern.o5.sp`: real = `-1.9347`, synthetic SA mean = `-6.2990 ± 0.1112` (max `-6.0158`), `z = +39.26`, `0/25` beats.

## Scan verification and compositor slips

Every printed character was verified at 4x zoom against the native BnF Gallica page 8 scans (`bpt6k7625340h/f8.item` and `bpt6k7625354j/f8.item`), and exact publication dates (`Samedi 9 Juin 1900`, `N° 2810`; `Samedi 23 Juin 1900`, `N° 2823`) were verified against the page 1 mastheads (`f1.item`). In `1900-06-23b`, the line-wrapped word `yjhxj` / `zfnxj` (`secrétaire`) was rejoined.

Eight printed words carry unambiguous 1- or 2-letter compositor slips (preserved verbatim in `transcription.txt` and bracketed in `reading.md`, giving 0 silent diffs in `replay.py`):

| Notice | Printed ciphertext | Mechanical decode | Intended French | Slip explanation |
| --- | --- | --- | --- | --- |
| `1900-06-09` | `bnzi` | `vitd` | `vit[e]` | `i` (`d`) set for `j` (`e`) |
| `1900-06-09` | `uaxitssj` | `purdonne` | `p[a]rdonne` | `a` (`u`) set for `f` (`a`) |
| `1900-06-09` | `qjzzjy` | `lettes` | `lett[r]es` | `x` (`r`) omitted |
| `1900-06-09` | `fhtaxjac` | `acoureux` | `a[m]oureux` | `h` (`c`) set for `r` (`m`) |
| `1900-06-09` | `gfnyjxxy.` | `baiserrs.` | `baise[rs].` | doubled `x` (`r`) |
| `1900-06-23b` | `rjxhp` | `merck` | `merc[i]` | `p` (`k`) set for `n` (`i`) |
| `1900-06-23b` | `ufsi` | `pand` | `pa[rs]` | `si` (`nd`) set for `xy` (`rs`) |
| `1900-06-23b` | `exfsi` | `zrand` | `[g]rand` | `e` (`z`) set for `l` (`g`) |

## Related notices (same 25-letter +5 shift in earlier 1899 issues)

Scanning all 931 rows of `research/audit_2026-12-13_french_shifts/review.tsv` with this 25-letter +5 shift also surfaces three earlier June–July 1899 *Le Journal* notices (`bpt6k7619207h` on 3 June 1899, `original_id = 9896`; `bpt6k7619214n` on 10 June 1899, `original_id = 9722`; `bpt6k76225423` on 1 July 1899, `original_id = 9675`). Those 1899 notices are not included here because their scans have not yet been downloaded and verified.

## Transcription doubts

- none: all 481 printed ciphertext letters are crisp and unambiguous on the 4x scans.

## Remaining gaps

- none: every word is read; the 8 compositor-slip words are marked in square brackets in `reading.md`.

## Escalation

- [x] siblings: scanned all 931 rows of `research/audit_2026-12-13_french_shifts/review.tsv`; all three June 1900 notices are included here and three earlier 1899 issues are noted above.
- [n/a] clear-pages: no clear copy of the enciphered texts is known (a cleartext notice `LOIR.` appears directly above `1900-06-23b` on the same page).
- [x] known-keys: checked against all 116 `targets/*/key.json` files in this repository (0 overlaps >= 7).
- [x] print: checked `targets/`, `research/`, Müller's *Le Figaro* list, and GitHub PRs/issues on `dbourdeau/cyphersolver` (0 collisions).
- [x] key-rebuild: all 25 letters of the 25-letter French-alphabet shift (+5 without `w`) are uniquely determined.
- [n/a] retry: nothing is open.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: 4x BnF scan verification, ciphertext-only key recovery, reading, translation, and replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts).

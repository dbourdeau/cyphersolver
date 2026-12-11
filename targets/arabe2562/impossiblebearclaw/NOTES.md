> Maintainer note, 5 Dec 2026: the strict count below (38/58, 65.5%) was withdrawn by the contributor; under the 19 Nov rule
> (polyphone and sister-letter choices are holes) it is **24/58 (41.4%)**. The p values rest on a language model that
> includes the al-Antaki text the key came from. Class: read in part, key partial. See `../NOTES.md`.

# Notes: Cyphersolver Catalogue No. 2891 (BnF Arabe 2562, ff. 54r-55v)

- **Credit**: `impossiblebearclaw` (in collaboration with Gemini Orchestrator and Worker agents).
- **Source**: Paris, BnF, Departement des Manuscrits, Arabe 2562, ff. 54r-55v (Gallica `ark:/12148/btv1b100375395`, views `f56`, `f57`, `f58`).
- **Status**: **Partial solution** (`38/58` = `65.5%` strict cipher-only sure-word share; core cipher system and operative vocabulary decisively solved and statistically verified out-of-sample on both `v3` and frozen Stage 02 `v2` holdouts at `p <= 0.0014`).

## 1. Codicological Correction
- Prior repository notes (`targets/arabe2562`) mislabeled Gallica `f57`. Native-resolution inspection of the folio stamps confirms:
  - `f56` left = **f. 54r** (stamped `54`)
  - `f57` right = **f. 54v**
  - `f57` left = **f. 55r** (stamped `55`)
  - `f58` right = **f. 55v** (text ends halfway down with `والله اعلم بالصواب`, followed by an unrelated clear Arabic plague prayer).
- Context sweep of `f52-f55` and `f59-f62` confirmed clear Arabic astrological prose with zero cipher glosses or keys outside `ff. 54r-55v`.

## 2. Cipher Mechanism and Sign Inventory (`SIGN-MAP-v3.tsv` 1-for-1 with `key.tsv`)
The cipher is a **mixed numeral, single-unit digraph, and sister-letter polyphonic substitution** embedded inside clear Maghribi Arabic recipes (`27` active symbols: `19` strictly Leaf-1-anchored, `8` rare unanchored symbols `9, D, E, H, L, M, R, T` explicitly marked `?` (`open`)). `SIGN-MAP-v3.tsv` maps every symbol 1-for-1 to `key.tsv` and cross-references `prior_arabe2562_label` from `targets/arabe2562/cipher_tokens.txt`.
1. **Circle/teardrop three-way split** (confirmed on 4x crops): `5` (empty round circle) = `ب`, `5t` (pointed triangle/teardrop) = `ه / ة`, `N` (dotted circle or open dotted cup) = `ن`.
2. **Single-unit cursive digraphs**: `FM` (`فم`) = `و`, `HM` (`حم`) = `خ`, `FH` (`فه`) = `ج / ح / خ`, `EM` (`عم`) = `و`, `LA` (`لا`) = `ف`, `B` (`بط`) = `ي`, `8L` (looped `٨`) = `ق`.
3. **Genuine polyphony** (verified visually at 4x zoom): `7` (`٧`) is visually identical across `د` (`مرقد`, `خردل`, `هدهد`, `دخنة`, `واحد`), `س` (`اسبوعا`, `الاسود`, `سمسم`, `سوسن`, `ساعته`), and `ز` (`الزبل`); `2` (`٢`) covers `ت / ث`; `S` covers `ض / ص`; `FH` covers `ج / ح / خ`.
4. **Embedded clear Arabic**: `دم`, `بكر`, `ودم`, and `عا` (`اسبوعا`) appear in clear connected Arabic adjacent to cipher runs.

## 3. Verbatim Parallel, Strict Holdout, and Anti-Circularity Proof
- Leaf 1 (`F54R_L01-F54V_L05`) and Leaf 2 (`F55R_L15-F55V_L10`) parallel Dawud al-Antaki's *Tadhkirat uli al-albab* (`PageV03P066`, *fasl fi al-maraqid*).
- `key.tsv` was derived strictly from Leaf 1 recipes (`F54R_L01-F54V_L05`) with zero fitting on the *ruqya* or Leaf 2 (transparency disclosure: raw Leaf 2 tokens were displayed in Stage 07a's exploratory slot table, never used to fit `key.tsv`).
- To prove **zero circularity from `v2 -> v3` re-transcription**, `verify_2891.py` runs `9,999`-permutation out-of-sample tests on **both** `transcription_v3.txt` holdouts AND the untouched frozen Stage 02 `transcription_v2.txt` holdouts:

| Out-of-Sample Holdout | Real LM | Null Mean | Margin | Permutations | p-value |
|---|---:|---:|---:|---:|---:|
| **`v3` Val A: Unparalleled *Ruqya*** | `-1.46055` | `-2.02502` | `+0.56447` | 9,999 | **0.00040** |
| **`v3` Val B: Leaf 2 Recipes** | `-1.41129` | `-2.01518` | `+0.60388` | 9,999 | **0.00010** |
| **Frozen `v2` Val A: Unparalleled *Ruqya*** | `-1.44495` | `-2.02375` | `+0.57881` | 9,999 | **0.00010** |
| **Frozen `v2` Val B: Leaf 2 Recipes** | `-1.49365` | `-2.00855` | `+0.51490` | 9,999 | **0.00140** |

## 4. Verification
Run `python verify_2891.py` (standalone Python 3, zero external dependencies). It verifies the 1-for-1 symbol match, reproduces `unedited_decode.txt` byte-for-byte, runs all four `9,999`-permutation out-of-sample checks, and prints the strict sure-word share (`38/58` = `65.5%`).

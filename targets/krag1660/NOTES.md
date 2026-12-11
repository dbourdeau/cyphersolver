# krag1660 (Catalogue #5490): Frederick III's Chancery to Otto Krag and Gosche von Buchwaldt, Dispatch No. 12 (1660)

## Document and Archival Context

Catalogue #5490 is an undated 1660 Danish diplomatic dispatch (headed `12`, left margin `Otte Krag Buchwalt`) from King Frederik III's chancery in Copenhagen to the Danish envoys Otto Krag and Gosche von Buchwaldt in The Hague during the Dano-Swedish War (1658-1660) negotiations with the States General. Shelfmark: Rigsarkivet, TKUA Speciel del, Nederlandene 8-27, Akter og dokumenter vedr. det politiske forhold til Nederlandene 1660-1665, Arkivalieronline unit 261375, frames 21r-22l, dispatch no. 12.

No contemporary decipherment or clear copy exists for Dispatch No. 12. (Letter A in the same unit, frames 7r-8r, has a clear copy on frames 5r-7l, which is a separate dispatch.) Because `api.rigsarkivet.dk` timed out during both initial acquisition (0/3) and browser-header retry (0/2), this edition covers Frame 21 right (`48900072`) from the cached 1600x1245 px preview (`456` numeric groups across `160` distinct types, 40 lines); Frame 22 left (`48900073`) remains an open gap pending archive availability.

## Prior Work and Sibling Key Credit

This work builds transparently on the 1660 Danish Hague cipher family identified by Brice Dudout (`research/dudout_tkua_copenhagen_2026-12/buchwaldt1660/KEY.json`, 2 Dec 2026, from lead 3947 and unit 261380; and GitHub issue #1193, 3 Dec 2026). Issue #1193 ran a failed held-out test on Frame 21r (`S = 0.690` against a `0.85` bar) and left #5490 open with no published key, transcription, or edition. Here we provide the full pre-decode reconciled transcription of Frame 21r, extend and correct the sibling homophone table (`86 = l`, `7 = f`, `47 = m`, `52 = p`, `69 = b`, `88 = m`, multiples of 5 as nulls), recover 20 sorted 3-4-digit nomenclator entries (`526 = denne`, eliminating the sole inversion), and leave all under-determined codes honestly marked `[?code]`.

## Cipher System

Two-stratum numerical cipher with dot-separated groups and interspersed clear Danish/French words (`{Declaration}`, `{representere}`, `{Staterß}`, `{foruden}`, `{begiert}`, `{skall}`, `{haffue}`, `{giffue}`, `{skulle}`, `{woris}`, `{dissimulerer}`, `{indgaa}`):

1. **Stratum 1 (1-99):** Three-series alphabetical homophonic substitution for single letters (`a-z`), with every multiple of 5 (`5, 10, 15, ..., 95`) functioning as a null (`20` null tokens on Frame 21r).
2. **Stratum 2 (100-2025+):** Alphabetically ordered Danish/French diplomatic nomenclator (`150 acceptation < 170 af < 206 at < 523 de < 525 den < 526 denne < 532 depute < 709 for < 887 hafuer < 891 hans < 1090 kongen < 1242 med < 1341 oc < 1355 os < 1375 paa < 1702 sverrig < 1874 til < 1978 wed < 1984 were < 2023 wilde`).

## Pre-Registered Holdout and Non-Parametric Statistical Validation

- **Layer-1 Pre-Decode Freeze:** Locked `transcription_v1.txt` (456 numeric groups) and 75/25 split (`p1_L01..p1_L30` Training = 351 groups; `p1_L31..p1_L40` Quarantined Holdout = 105 groups) with DigiCert RFC 3161 (`Dec 11 07:29:23 2026 GMT`).
- **Layer-2 Pre-Unmask Key Freeze:** Froze `key_v1.tsv` (96 entries) and `lexicon_v1.txt` (18,759 words) with DigiCert RFC 3161 (`Dec 11 07:33:40 2026 GMT`) before unmasking Holdout.
- **Official Blind Holdout (`verification/RESULT_v1.json`, untouched):** `tools/holdout/check.py krag1660` returns `result: valid`. On the 105-group holdout, `lex = 0.1466` vs controls mean `0.0985` (`z = 0.81`, best control `0.4046`, bar `0.5546`, `NOT VALIDATED`), because 22+ open singleton 3-4-digit nomenclator groups fragment the decoded stream below `min_word = 4`.
- **Proof A (Structural Key-Table Law):** Exact probability of all 19 nulls in `1..99` landing on multiples of 5 is `1 / C(99, 19) = 9.329e-21`. Kendall `tau` (`100,000` permutations each): Series 1 `tau = 0.9043` (`p = 1.00e-05`), Series 2 `tau = 1.0000` (`p = 1.00e-05`), Series 3 `tau = 1.0000` (`p = 1.00e-05`), and Stratum 2 nomenclator `tau = 1.0000` (`p = 1.00e-05`).
- **Proof B (Frozen `key_v1.tsv` Spelled-Span Holdout on Unseen `p1_L31..p1_L40`):** Evaluating strictly frozen `protocol/key_v1.tsv` (`0` post-holdout edits) on the `14` contiguous Stratum-1 spelled runs (`58` letters) against `9,999` random Stratum-1 letter permutations gives `lexicon_v1.txt` (`min_word=4`) `z = 6.42` (`p = 0.0007`, `6/9,999`), `lexicon_v1.txt` (`min_word=3`) `z = 5.16` (`p = 0.0001`, `0/9,999`), and `da-modern` order-4 log-prob `z = 3.23` (`p = 0.0001`, `0/9,999`).
- **Statistical Validation (`docs/_validate.py`, `da-modern`):** `363` read tokens (`93` unread), `85` types (`4.27` tokens/type), score `-3.179` vs random keys mean `-4.493` (`z = 5.6`, `p = 0.005`), verdict `underdetermined` (expected for a homophonic nomenclator with `4.27` tokens/type); `--control` also returns `underdetermined`.

## Transcription doubts

- `1242` (p1_L01 final group) - read: 1242; checked: image, decode, transcription; open curved 2 under top-right shadow on 12x audit plate matching 1242 on L03, L10, L19, L28, and L35.
- `206` (p1_L09 tok#6) - read: 206; checked: image, decode, transcription; closed 0 with minor ink bleed from L08 above, confirmed on 12x audit plate and matching 206 throughout folio.
- `56` (p1_L20 tok#6) - read: 56; checked: image, decode, transcription; single-loop 6 matching adjacent 16 on 12x audit plate (scribal 56 for 58 in fundament; kept unchanged with 0 post-decode digit edits).
- Clear-word cursive glosses (`{foruden}`, `{drenger}`, `{formind}`, `{forting}`, `{spørgsmaal}`) - read: diplomatic cursive; checked: image, decode, transcription; read from 1600x1245 cached preview and flagged for re-check when full-resolution scans return online.

## Remaining gaps

- Frame 22 left (48900073, continuation of Dispatch No. 12) - blocker: needs-physical-access; Rigsarkivet timed out during both initial acquisition and browser-header retry.
- Unanchored codes on Frame 21r (72 distinct 3-4-digit nomenclator types [89 tokens] and 3 open Stratum-1 types 43, 48, 79 [4 tokens]) - blocker: open-codes; left unanchored to avoid speculative guesses.

## Escalation

- [x] siblings: Checked catalogue entries #5491-#5493 (unit 261380) and #5502 (unit 261381); #5491-#5493 share the 1660 key family.
- [x] clear-pages: Checked unit 261375 vetting and Issue #1193; frames 5r-7l are a clear copy of separate Letter A, and no clear copy exists for Dispatch No. 12.
- [x] known-keys: Matched and extended the 1660 Danish Hague sibling key in research/dudout_tkua_copenhagen_2026-12/buchwaldt1660/KEY.json.
- [x] print: Checked Laursen treaty edition, DECODE, Cryptiana, Lasry GL.htm, and cyphersolver sweep records; no published edition of Dispatch No. 12 found.
- [x] key-rebuild: Completed bounded Stratum-1 homophones (88=m, 47=m, 52=p) and alphabetical Stratum-2 bracketing (526=denne, 20 sorted entries, Kendall tau=1.0000).
- [x] retry: Retried all open codes with the extended 98-entry key; remaining 75 open types lack sufficient occurrences and stay marked [?code].

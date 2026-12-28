# Japanese Legation in Peking (1900): Nishi to Aoki, 4–5 June 1900 (PAAA RZ 201/18497, images 597 & 604)

Two enciphered telegrams sent by Japanese Minister **Nishi Tokujirō** (Peking) to Foreign Minister **Aoki Shūzō** (Tokyo) during the Boxer Uprising, preserved in the Politisches Archiv des Auswärtigen Amts (`PAAA RZ 201/18497`):

- **`img597` (`#12649`, 4 June 1900, Nishi No. 39 `alketas`)**: 41 enciphered codewords — **33/41 (80.5%)** directly mapped by `key.tsv`, 8 open codewords marked `[...]`.
- **`img604` (`#12650`, 5 June 1900, Nishi No. 42 `alkindi`)**: 48 enciphered codewords — **29/48 (60.4%)** directly mapped by `key.tsv`, 19 open codewords marked `[...]`.
- **Combined**: **62/89 (69.7%)** mapped directly by `key.tsv`; 27 open-code occurrences (26 distinct codewords, with `laerche` appearing in both telegrams) left strictly bracketed as `[...]`.

## Credits and Provenance

This folder is **not a first break** (`first_break: false`). It packages, verifies, and documents the partial readings and codebook reconstructed by prior researchers:

- **George Lasry** (`lasry`, [The WWI Cipher Repository](https://www.ww1ciphers.com/code/japanese-legation-1900)): published transcriptions of [image 597](https://www.ww1ciphers.com/message/paaa-rz201-18497-img597) and [image 604](https://www.ww1ciphers.com/message/paaa-rz201-18497-img604), and reconstruction of the 423-entry Japanese Legation Code 1 codebook from 8 JACAR English clear copies (`B02031921100`, `B02031921200`, `B02031921300`, `B02031926400`).
- **Brice Dudout** (`dudout`): joint partial readings of images 597 and 604 with George Lasry (December 2026) and reverse-alphabetical values in `research/japan1900_nishi_values/`.
- **Feng-Yi (Hamilton) Wang** (`agp1p7`): repository packaging, `docs/_replay.py` verification, 5,000-permutation structural control (`control.py`), and exact reverse-alphabetical gap bounds (`gaps.tsv`).

## Cipher System

- **System**: One-part reverse-alphabetical codebook based on the 1894 Berne *Vocabulaire officiel* (8 European languages + Greek names). In the main lexical section (`calovist` onward), codewords rise alphabetically (`A -> Z`) while English meanings fall (`Z -> A`). Dedicated front sections (`a*`–`b*`) hold punctuation, times, dates, numbers, telegram numbers (`alkanet`–`alkuin` = 33–47, offset by 12637 from Lieber's 1896 code), Japanese diplomatic posts, and Chinese place names. No superencipherment.
- **Distinct from `targets/shiba1900/`**: `shiba1900` is a 2-digit Iroha kana military cipher used by Lt. Col. Shiba Gorō to the Army General Staff (zero overlap).
- **Documented transmission variants in `img604`**: `exstrantem` (for `exstantem` = `promised`) and `enstig` (for `einstig` = `to send`), retained as written in `transcription_img604.txt` and noted in `key.tsv`.

## Verification

1. **Profile schema**: `python3 docs/_check_profile.py nishi1900` -> `result: valid, 0 unknown field(s)`.
2. **Mechanical key replay**: `python3 docs/_replay.py nishi1900 --check` -> `62/62 exact (100.0%)`, `unmarked 0 (0.0%)`, `open codes 27`, `result: reproduces (every difference marked)`.
3. **Fitted-key permutation control (non-blind)**: `python3 targets/nishi1900/control.py` runs 5,000 fixed-seed random permutations of English meanings in reverse-alphabetical order (Kendall's tau):
   - Target telegrams (`img597` + `img604`, `n = 46` lexical codewords): `tau = 0.9573`, null mean `-0.0020` (sd `0.1017`, max `0.3612`), **`z = 9.44`**, **`0/5,000`** beats (`p < 0.0002`).
   - Full lexical codebook (`key.tsv >= calovist`, `n = 384`): `tau = 0.8154`, null mean `-0.0005` (sd `0.0338`, max `0.1315`), **`z = 24.14`**, **`0/5,000`** beats (`p < 0.0002`).
   - *Disclosure*: Because the codebook was fitted to JACAR clear copies and contextual readings, this control measures structural reverse-alphabetical concordance of the fitted table and is **not** a blind test.

## Remaining Gaps

All 26 distinct unmapped codewords (8 in `img597`, 19 in `img604`, with `laerche` shared by both in the window `fleet .. footing`) are tabulated with their exact reverse-alphabetical bounding entries in `gaps.tsv`. Locating the JACAR clear copies of Nishi No. 39 (4 June 1900) and No. 42 (5 June 1900) would resolve these gaps without guesswork.

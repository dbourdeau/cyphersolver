# Personal notice beginning `CQN unjawnm yrp` in The Morning Post (London), 30 November 1896 (`morningpost1896pig`)

Status: read (30 Dec 2026). One fully enciphered personal notice, 28 cipher words (118 cipher letters). Under the recovered key, 28 of 28 cipher words (100.0%) and 118 of 118 cipher units (100.0%) match verbatim with zero print slips; from the crisp image alone (excluding line 3 `Cqn`, where a faint descender directly above the column rule allows `q` or `o`), 27 of 28 cipher words (96.4%) and 117 of 118 cipher units (99.2%) are exact. Key state: recovered from the ciphertext alone. No earlier reading was found, and we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact under key | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Monday 30 November 1896 (no. 38,839) | p. 1, col. 2 (no section heading printed) | Roman, 3 lines (`CQN unjawnm yrp ... lxaanlc.`) | 28 | 28 (100.0%) | 27 (96.4%) | 0 | no |

## How the cipher works

The entire notice uses a uniform **forward Caesar shift by 9** (`key.tsv`): each plain letter is shifted 9 places forward in the 26-letter alphabet (`a -> j`, `b -> k`, ..., `q -> z`, `r -> a`, ..., `z -> i`), so decoding shifts backward by 9 (`+17 mod 26`). Word division, capitalization, apostrophes (`oarnwm'b` -> `friend's`, `cqrno'b` -> `thief's`), the playful hyphen (`uj-bc` -> `la-st`), and the periods in `F.J.B.` (`W.A.S.`) are all preserved, with no interspersed clear text.

A worked opening line:

    C Q N   u n j a w n m   y r p   w n n m n m   w x   u n j a w r w p   c x   a n j m
    T H E   l e a r n e d   p i g   n e e d e d   n o   l e a r n i n g   t o   r e a d

## What was happening

- **The paper.** *The Morning Post* (London), Monday 30 November 1896 (no. 38,839), page 1, column 2, printed immediately beneath `A. Z.` and above two `LOST` advertisements (native `4079 x 5268 px` scan archived locally; URL and SHA-256 hash in `sources.tsv`).
- **The message** (`reading_1896-11-30.md`): *"THE learned pig needed no learning to read your friend's easy cryptogram. Before he had read it he took it for a thief's advert. The la-st W.A.S. correct."*
- **Context.** "The learned pig" was a stock nineteenth-century allusion to performing showman pigs that appeared to spell words from letter cards. The notice is a mocking reply by a reader who cracked an earlier personal-column cipher ("your friend's easy cryptogram"), teasing its hyphenation (`la-st`) and punning on initials/wording (`W.A.S.`). Searches of *The Morning Post* across 1896-1897 for the same Caesar `+9` words (`cqn`, `hxda`, `oarnwm`) and for `"learned pig"` turned up no other Caesar `+9` notice and no contemporary plain-English solution.
- **Prior-art search.** Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made. Searches of the repository, *The Morning Post* (1896-1897), and web/code indices for both cipher words (`unjawnm`, `lahycxpajv`, `cqrno`) and decoded phrases (`"learned pig" "easy cryptogram"`, `"thief's advert"`) found no earlier reading; we welcome corrections if an earlier reading is known.

## Key recovery and verification

- **Ciphertext-only recovery (`derive_key.py --check`).** Exhaustive search over all 25 forward Caesar shifts and 26 reversed-alphabet slides using the repository's general `en-modern` order-4 character LM (`lang/lm.py`) places `shift_+17` (`-9 mod 26`) first at `-2.1576` per character against runner-up `revslide_4` at `-6.4814` (margin `4.32` bits/letter).
- **Random-key control (`control.py`).** Across 5,000 random permutations of the 22 attested cipher-letter values on the 118 tokens, the observed score `-2.15762` beats the null mean `-7.26840` (SD `0.67473`, max `-4.94495`, `z = 7.57`, `p = 0.0002`).
- **Repository validation (`docs/_validate.py`).** 118 tokens, 22 types (`5.36` tokens/type), `en-modern` order 4: reading `-2.158`; random keys `-7.276` (`z = 7.3`, `p = 0.005`); shuffled refit `-3.725` (max `-3.551`, `z = 14.1`); annealer on real text `-3.480`. Verdict: **`pass`**.
- **Replay (`docs/_replay.py --check` and `decode.py --check`).** 28 of 28 cipher words (100.0%) and 118 of 118 cipher units (100.0%) exact, 0 marked differences, 0 unmarked differences.

## Transcription doubts

- `Cqn` (30 November 1896, line 3, letter 2, *The*) - read: `Cqn`; checked: image (4x pixel zoom), decode, transcription (blind second pass). Pass 1 read `Cqn`; blind Pass 2 read `Con` (listing `q, a, u` as visual alternatives). At 4x pixel zoom, the round bowl sits directly above the bottom horizontal column rule with a faint descender trace on the right stem reaching the rule (matching the descender of `j` in `uj-bc` beside it). Because the image allows `{q, o}` and the shift `+9` key established from the rest of the notice admits only `q` (*The* vs *Tfe*), `Cqn` counts as read under the key-settled figure (28/28 = 100.0%) and is excluded from the crisp image-only figure (27/28 = 96.4%).
- All other 117 cipher letters (27 of 28 words) - read: verbatim as in `transcription_1896-11-30.txt`; checked: image (2x crop), decode, transcription (blind second pass). Both passes agreed 100.0% across the remaining 117 cipher letters; minor `c`/`e` wear in `lahycxpajv`, `rc`, `cxxt`, `jmenac`, `uj-bc`, and `lxaanlc` and light left inking on `a` in `oxa` were read identically by both readers.

## Remaining gaps

- **Four unattested cipher letters (`g`, `i`, `s`, `z` = plain `x`, `z`, `j`, `q`)** (`no-key-material`): None of these four plaintext letters occurs in the 118-letter notice; their values follow directly from the uniform `+9` shift rule.
- **Line 3 `Cqn` faint descender** (`illegible`): The descender of `q` sits against the horizontal column rule on the microfilmed scan (`q`/`o` allowed visually; settled uniquely to `q` by the recovered key).

## Files

- `transcription_1896-11-30.txt` — verbatim transcription from the native scan
- `key.tsv` — 26-letter substitution table derived by `derive_key.py`
- `decryption_1896-11-30.txt` — mechanical output of `decode.py`
- `reading_1896-11-30.md` — final reading
- `slips.tsv` — print-slip register (empty; 0 print slips)
- `validation.tsv`, `replay.py`, `replay.json`, `replay.tsv`, `control.py`, `derive_key.py`, `decode.py` — reproducible derivation and verification scripts
- `sources.tsv`, `work/readers.tsv`, `profile.json`, `SHA256SUMS.txt` — provenance, blind transcription comparison, metadata, and file hashes

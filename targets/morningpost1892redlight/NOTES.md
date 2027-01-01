# Personal notice headed RED LIGHT in The Morning Post (London), 15 March 1892 (`morningpost1892redlight`)

Status: read (30 Dec 2026). One personal notice, 23 printed cipher tokens (22 logical words, 87 cipher letters). Under the recovered key, all 87 of 87 cipher letters (100.0%) match verbatim with zero letter slips; counting the compositor-split word `awl np` (`pla ce` for *place*) strictly as two word-split holes gives 21 of 23 printed cipher tokens (91.3%, meeting the short-text read floor of fewer than 40 words with at most 2 holes; equivalently 21 of 22 logical words = 95.5% with 1 spacing slip). From the crisp image alone (excluding five soft-ink words where the blind second pass listed visually plausible letter alternatives — `hppv`, second `oz`, `dpp`, `mp`, and `np` — plus the crisp split-word half `awl`), 17 of 23 printed tokens (73.9%) and 82 of 87 cipher letters (94.3%) carry zero visual doubt, while both transcription passes agreed on 87 of 87 cipher letters (100.0%). Key state: recovered from the ciphertext alone. No prior reading was found; we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact under key | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Tuesday 15 March 1892 (no. 37,364) | p. 1, col. 2 (no section heading printed) | Roman, 3 lines (`RED LIGHT.—Lww estd ... qppwtyrd.`) | 23 | 21 (91.3%; short-text floor; 87/87 letters = 100.0%) | 17 (73.9%; 82/87 letters = 94.3%) | 2 (1 split word `awl np`) | no |

## How the cipher works

The notice uses a uniform **forward Caesar shift by 11** (`key.tsv`): each plain letter is shifted 11 places forward in the 26-letter alphabet (`a -> l`, `b -> m`, ..., `o -> z`, `p -> a`, ..., `z -> k`), so decoding shifts backward by 11 (`+15 mod 26`). Only the opening heading `RED LIGHT.—` stands in clear text; word division, em-dashes, and the closing period are preserved, apart from a thin compositor space inserted inside `awl np` (`pla ce` = *place*).

A worked opening line:

    L w w   e s t d   h p p v   s l g p   w z y r p o — o z   h c t e p — t q
    A l l   t h i s   w e e k   h a v e   l o n g e d — d o   w r i t e — i f

## What was happening

- **The paper.** *The Morning Post* (London), Tuesday 15 March 1892 (no. 37,364), page 1, column 2, printed at the top of the personal column immediately beneath the issue number and above `SILVER SIXPENCE` (native `4008 x 4788 px` scan archived locally; URL and SHA-256 hash in `sources.tsv`).
- **The message** (`reading_1892-03-15.md`): *"RED LIGHT.—All this week have longed—do write—if do not see you monday shall be same place tuesday you know my feelings."* (with `place` printed as two tokens `awl np` -> `[pla] [ce]`).
- **Context.** A concise Victorian personal-column rendezvous note printed on a Tuesday, expressing longing over the preceding week, urging the recipient to write, and setting a fallback appointment for Tuesday at the usual meeting place if they do not meet on Monday.
- **Prior-art search.** Searches of this repository's targets, open pull requests, and issues, local lead registers, and web searches on both distinctive cipher tokens (`hctep`, `dslww`, `efpdolj`) and decoded phrases (`"All this week have longed"`, `"you know my feelings" "REDLIGHT"`) found no prior reading. Jean Palmer's *The Agony Column Codes & Ciphers* (2005) was not consulted (we did not have direct access to it yet and plan to request it via interlibrary loan to check and follow up); we welcome corrections if an earlier reading is known.

## Key recovery and verification

- **Ciphertext-only recovery (`derive_key.py --check`).** Exhaustive search over all 25 forward Caesar shifts and 26 reversed-alphabet slides using the repository's general `en-modern` order-4 character LM (`lang/lm.py`) places `shift_+15` (`-11 mod 26`) first at `-2.0432` per character against runner-up `revslide_3` at `-6.4565` (margin `4.41` bits/letter).
- **Random-key control (`control.py`).** Across 5,000 random permutations of the 22 attested cipher-letter values on the 87 cipher tokens, the observed score `-2.04322` beats the null mean `-7.28985` (SD `0.58472`, max `-4.84096`, `z = 8.97`, `p = 0.0002`).
- **Repository validation (`docs/_validate.py`).** 87 tokens, 22 types (`3.95` tokens/type), `en-modern` order 4: reading `-2.043`; random keys `-7.257` (`z = 8.1`, `p = 0.005`); shuffled refit `-3.505` (max `-3.216`, `z = 5.8`); annealer on real text `-2.978`. Verdict: **`pass`**.
- **Replay (`docs/_replay.py --check` and `decode.py --check`).** `decode.py --check` reports 21 of 23 printed cipher words exact (`91.3%`) with 2 split-word tokens (`awl`, `np` in `slips.tsv`) and 87 of 87 cipher units exact (`100.0%`). Because every letter of `awl np` (`pla ce`) matches the key verbatim, `docs/_replay.py --check` scores 23 of 23 words and 87 of 87 units exact (`100.0%`, 0 unmarked differences).

## Transcription doubts

- `awl np` (15 March 1892, line 2, *place*) - read: `awl np`; checked: image, decode, transcription. Pass 1 read `awlnp` unspaced; the blind second pass read `awl np` with a thin word space, confirmed on the enlarged scan (`work/readers.tsv`). Because every cipher letter decodes verbatim (`pla ce`), `awl` and `np` are preserved as a compositor word-split slip (`slips.tsv`).
- `hppv` (15 March 1892, line 1, letter 2, *week*) - read: `hppv`; checked: image, decode, transcription. Both passes read `p`; the blind second pass noted a faint lower bowl and light descender base (`p`/`n` visually), and the key admits only `p` (*week* vs *wcek*).
- `oz` (15 March 1892, line 2, letter 2, *do*) - read: `oz`; checked: image, decode, transcription. Both passes read `z`; the blind second pass noted a broken diagonal with intact top and bottom horizontals (`z`/`r`/`c` visually), and the key admits only `z` (*do* vs *dg*/*dr*).
- `dpp` (15 March 1892, line 2, letter 1, *see*) - read: `dpp`; checked: image, decode, transcription. Both passes read `d`; the blind second pass noted a broken right ascender with a faint tip at ascender height (`d`/`a`/`o` visually), and the key admits only `d` (*see* vs *pee*/*dee*).
- `mp` (15 March 1892, line 2, letter 1, *be*) - read: `mp`; checked: image, decode, transcription. Both passes read `m`; the blind second pass noted worn top arches across the three legs (`m`/`in`/`rn`/`ni` visually), and the key admits only `m` (*be*).
- `np` (15 March 1892, line 2, letter 1, second half of *place*) - read: `np`; checked: image, decode, transcription. Both passes read `n`; the blind second pass noted a light top arch with an open baseline (`n`/`u`/`ii` visually), and the key admits only `n` (*ce* in *place*).
- All other 82 cipher letters (17 of 23 printed tokens) - read: verbatim as in `transcription_1892-03-15.txt`; checked: image, decode, transcription. Both passes agreed 100.0% across all 87 cipher letters of the notice; the clear-text heading `RED LIGHT.` shows a tight gap between `D` and `L` (`RED LIGHT.` / `REDLIGHT.`).

## Remaining gaps

- **Compositor word split `awl np` -> `[pla] [ce]` (*place*, `slips.tsv`)** (`needs-physical-access`): The thin printed space inside `awlnp` is clear on the native scan; the original manuscript advertisement submitted to *The Morning Post* does not survive.
- **Four unattested cipher letters (`b`, `i`, `k`, `u` = plain `q`, `x`, `z`, `j`)** (`no-key-material`): None of these four plaintext letters occurs in the 87-letter notice; their values follow directly from the uniform `+11` forward shift rule.

## Files

- `transcription_1892-03-15.txt` — verbatim transcription from the native scan with clear-text heading wrapped in `{...}`
- `key.tsv` — 26-letter substitution table derived by `derive_key.py`
- `decryption_1892-03-15.txt` — mechanical output of `decode.py`
- `reading_1892-03-15.md` — final reading with the split word bracketed
- `slips.tsv` — print-slip register (2 split-word tokens)
- `validation.tsv`, `replay.py`, `replay.json`, `replay.tsv`, `control.py`, `derive_key.py`, `decode.py` — reproducible derivation and verification scripts
- `sources.tsv`, `work/readers.tsv`, `profile.json`, `SHA256SUMS.txt` — provenance, blind transcription comparison, metadata, and file hashes

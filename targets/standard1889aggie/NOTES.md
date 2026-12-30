# Personal notice to AGGIE in The Standard (London), 24 December 1889 (`standard1889aggie`)

Status: read (30 Dec 2026). Single notice (24 December 1889), 39 cipher words (160 cipher letters), wholly enciphered with no clear text. Under the recovered key, 38 of 39 cipher words (97.4%) and 159 of 160 cipher units (99.4%) match verbatim, with 1 verified print slip (`yikej` -> `wgich` for `w[h]ich`). Excluding 12 words with dense-ink `c`/`e` or light-bar `t`/`r` visual wear flagged by the blind second pass (all constrained to two or three shapes on the scan and settled uniquely by the shift `+2` key established from the remaining crisp words), 26 of 39 cipher words (66.7%, 80 letters) are crisp with zero visual doubt on the scan alone, and Pass 1 and blind Pass 2 agreed on 155 of 160 letters (96.9%). Key state: recovered from the ciphertext alone. No earlier reading was found, and we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact under key | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Tuesday 24 December 1889 (*The Standard*, no. 20,424) | p. 1, col. 2 (no `PERSONAL, &c.` heading; below `AREA BELLE.—`, above `FOLLY.—`) | Roman, 4 lines (`CIIKG.—Ycu kv...—H.`) | 39 | 38 (97.4%) | 26 (66.7%) | 1 | no |

## How the cipher works

The entire notice uses a uniform **forward Caesar shift by 2** (`key.tsv`): every plain letter is shifted 2 places forward in the 26-letter alphabet (`a -> c`, `b -> d`, ..., `x -> z`, `y -> a`, `z -> b`), so decoding shifts backward by 2 (`+24 mod 26`). Both the recipient's name (`CIIKG` -> `AGGIE`) and the closing initial (`H.` -> `F.`) are enciphered. Word division, capitalization, and punctuation are preserved.

A worked opening:

    C I I K G .— Y c u   k v   a q w   f g c t .   U q   u q t t a   d w v   u q   e j c p i g f .
    A G G I E .— W a s   i t   y o u   d e a r .   S o   s o r r y   b u t   s o   c h a n g e d .

## What was happening

- **The paper.** *The Standard* (London), Tuesday 24 December 1889, no. 20,424, page 1, column 2 (no `PERSONAL, &c.` heading printed; placed directly below `AREA BELLE.—` and `BEST wishes...` and above `FOLLY.—`). Native scan archived locally (`3323 x 4449 px`, image `409720715`; URL and SHA-256 hash in `sources.tsv`).
- **The message** (`reading_1889-12-24.md`): *"AGGIE.—Was it you dear. So sorry but so changed. I have but one sweet vision of you, love, w[h]ich reduced me to liquid happiness, and it is my talisman. Cannot afford this mode of correspondence. With love.—F."*
- **Prior-art search.** Searches of the repository, open pull requests, subsequent issues of *The Standard* (December 1889–January 1890), and web/code indices for distinctive cipher tokens (`CIIKG`, `vcnkuocp`, `eqttgurqpfgpeg`, `jcrrkpguu`, `nkswkf`) found no earlier reading; we welcome corrections if an earlier reading is known. Not seen: Jean Palmer, *The Agony Column Codes & Ciphers* (2005), which prints solutions of more than a thousand Victorian newspaper notices.

## Key recovery and verification

- **Ciphertext-only recovery (`derive_key.py --check`).** Exhaustive search over all 25 non-trivial forward Caesar shifts and all 26 reversed-alphabet slides (Atbash family), scored on the 160 cipher letters alone with the repository's general `en-modern` order-4 character LM (`lang/lm.py`), places `shift_+24` (`-2 mod 26`) first at `-2.2619` per character against runner-up `revslide_24` at `-6.5670` (margin `4.31` bits/letter).
- **Random-key control (`control.py`).** Across 5,000 random permutations of the 22 attested cipher-letter values on the 160 cipher tokens, the observed score `-2.26192` beats the null mean `-7.60012` (SD `0.58866`, max `-5.31890`, `z = 9.07`, `p = 0.0002`).
- **Repository validation (`docs/_validate.py`).** 160 tokens, 22 types (`7.27` tokens/type), `en-modern` order 4: reading `-2.262`; random keys `-7.621` (`z = 8.8`, `p = 0.005`); shuffled refit `-4.388` (max `-4.225`, `z = 23.1`); annealer on real text `-4.023`. Verdict: **`pass`**.
- **Replay (`docs/_replay.py --check` and `decode.py --check`).** 38 of 39 cipher words (97.4%) and 159 of 160 cipher units (99.4%) exact, 1 marked difference (`yikej` -> `w[h]ich`), 0 unmarked differences.

## Transcription doubts

- `fgct`, `jcxg`, `jcrrkpguu`, `cpf`, `chhqtf` (lines 1–4, *dear*, *have*, *happiness*, *and*, *afford*) - read: `fgct`, `jcxg`, `jcrrkpguu`, `cpf`, `chhqtf`; checked: image (4x zoom), decode, transcription (blind second pass). Heavy newsprint inking fills the inner bowl of lowercase `c` (making `c` and `e` visually close) and lightly inks the top crossbar of `t` in `chhqtf` (admitting `t` or `r`); blind Pass 2 read `fget`, `jexg`, `jerrkpguu`, `epf`, `chhqrf` and explicitly noted `{c, e}` and `{t, r}` on each glyph (`work/readers.tsv`). The shift `+2` key established from the 26 crisp words settles every one uniquely (`dear` vs `decr`, `have` vs `hcvg`, `happiness` vs `hcppiness`, `and` vs `cnd`, `afford` vs `affopd`).
- `CIIKG`, `Ycu`, `ejcpigf`, `nkswkf`, `vcnkuocp`, `Ecppqv`, `eqttgurqpfgpeg` - read: verbatim as in `transcription_1889-12-24.txt`; checked: image (4x zoom), decode, transcription (blind second pass). Both passes agreed verbatim on every letter of these seven words; blind Pass 2 noted the same `c`/`e` bowl density and tight `r`/`t` serif spacing (`work/readers.tsv`), all settled uniquely by the shift `+2` key.
- `yikej` (line 3, *w[h]ich*) - read: `yikej` (mechanical `wgich`, intended `w[h]ich`); checked: image (4x zoom), decode, transcription (blind second pass). Both readers saw a crisp dotless/dotted `i` (plain `g` instead of `h` = cipher `j`), recorded as 1 verified print slip in `slips.tsv`.
- Remaining 26 crisp words (80 letters) - read: verbatim as in `transcription_1889-12-24.txt`; checked: image (2x and 4x crops), decode, transcription (blind second pass). 100.0% agreement with zero visual doubt.

## Remaining gaps

- **1 verified print slip (`yikej` -> `wgich` for `w[h]ich`)** (`needs-physical-access`): Both passes and 4x pixel zoom confirm `i` is printed in place of `j`; only an original manuscript copy could determine whether the slip arose with the writer or the compositor.
- **Four unattested cipher letters (`b` = plain `z`, `l` = plain `j`, `m` = plain `k`, `z` = plain `x`)** (`no-key-material`): None of these four plaintext letters occurs in the 160-letter notice; their values follow directly from the uniform `+2` shift rule.

## Files

- `transcription_1889-12-24.txt` — verbatim transcription
- `key.tsv` — 26-letter substitution table derived by `derive_key.py`
- `decryption_1889-12-24.txt` — mechanical output of `decode.py`
- `reading_1889-12-24.md` — final reading with the 1 print slip bracketed
- `slips.tsv` — print-slip register (1 slip)
- `validation.tsv`, `replay.py`, `replay.json`, `replay.tsv`, `control.py`, `derive_key.py`, `decode.py` — reproducible derivation and verification scripts
- `sources.tsv`, `work/readers.tsv`, `profile.json`, `SHA256SUMS.txt` — provenance, blind transcription comparison, metadata, and file hashes

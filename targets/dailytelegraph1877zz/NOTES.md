# Personal notice headed Z. Z. in The Daily Telegraph (London), 7 May 1877 (`dailytelegraph1877zz`)

Status: read (29 Dec 2026). One notice, 29 cipher words, 142 cipher tokens (22 distinct printed symbols: 15 lowercase letters and 7 Arabic digits `1, 2, 3, 4, 6, 7, 8`). From the native scan alone, 28 of 29 cipher words (96.6%) and 142 of 142 cipher units (100.0%; 141/143 positional letters = 98.6%) match the recovered alphanumeric key verbatim; the sole difference is one omitted plain `e` in `Hccywdjk` (`Appoint[e]d`). Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Monday 7 May 1877 | p. 8, col. 8 (personal column, headed `Z. Z.—`) | Roman + digits `1–4, 6–8`, 4 lines | 29 | 28 (96.6%) | 1 | no |

## How the cipher works

The notice uses a custom **alphanumeric monoalphabetic substitution** (`key.tsv`) that replaces 15 attested plaintext letters with single letters (`a -> h`, `c -> v`, `d -> k`, `e -> r`, `f -> q`, `h -> z`, `i -> w`, `l -> s`, `n -> d`, `o -> y`, `p -> c`, `r -> l`, `t -> j`, `u -> g`, `v -> p`) and 7 frequent consonants/semivowels with Arabic digits (`b -> 7`, `g -> 4`, `k -> 2`, `m -> 6`, `s -> 8`, `w -> 1`, `y -> 3`). Plain `j`, `q`, `x`, and `z` do not occur. Word division, capitalization, and punctuation are kept; the numeral `150` stands in clear text. Note that the heading `Z. Z.—` and the single capital `Z` on line 3 both decode to `H` under the same bijection (`H. H.—` ... `H must provide.`).

A worked opening line (sign by sign):

    Z . Z . — G d v s r 8   d y j   h s s y 1   q h l j z w d 4 .
    H . H . — U n c l e s   n o t   a l l o w   f a r t h i n g .

"H. H.—Uncles not allow farthing..."

## What was happening

- **The paper.** *The Daily Telegraph* (London), Monday 7 May 1877, page 8, column 8 (personal column), printed directly beneath the `JORUD.—` personal notice packaged in `dailytelegraph1877flora`.
- **The message** (`reading_1877-05-07.md`): "H. H.—Uncles not allow farthing. Appoint[e]d me till of age. Cannot have more sisters income only about 150 each. H must provide. Chalford impossible and useless. Aunty knows. Disgusted."
- **Place.** Chalford is a real village in Gloucestershire (near Stroud), corroborated by the decipherment.

## The key

Twenty-two alphanumeric substitutions (`key.tsv`), recovered directly from the ciphertext alone by `derive_key.py` using simulated annealing on the repository's general `en-modern` order-4 LM (spaced, 30 restarts, 5,000 steps each; total log-probability `-309.6487`). No cribs or wordlists are used; the annealer recovers every single one of the 22 symbols verbatim.

## Slips of the print

One omitted letter (`slips.tsv`):
- `Hccywdjk` (line 1, *Appoint[e]d*): author or compositor omitted cipher `r` (plain `e`) before final `k` (plain `d`), yielding `Appointd`.

## Transcription doubts

- `Vzhsqylk` (line 3, *Chalford*) - read: `Vzhsqylk`; checked: image (6x zoom), blind second transcription, decode. Char 2 shows the zigzag diagonals of `z` (matching `z` in `rhvz`, ruling out `a`); char 7 is a full-height unbroken lowercase `l` matching `l` in `clypwkr` immediately to its left (`{l, i}` checked), yielding *Chalford*.
- `150` (line 3, clear text) - read: `150`; checked: image (4x zoom), blind second transcription, decode (clear-text numeral outside key). Middle digit is heavily inked (`{5, 8, 6}` allowed on low zoom; flat top bar and open lower-left at 4x zoom favour `5`); because the numeral stands in clear text, neither reading alters the cipher word count or key.
- `hssy1` and `2dy18.` (lines 1 and 4, *allow*, *knows*) - read: digit `1`; checked: image (2x and 4x zoom), blind second transcription, decode. Digit `1` is visibly shorter than lowercase `l` in `qhljzwd4` and `clypwkr` with an angled top-left beak (`{1, l}` checked).

## Remaining gaps

- One omitted plain `e` in `Hccywdjk` (`Appoint[e]d`) - blocker: needs-physical-access. The original handwritten advertisement copy submitted to *The Daily Telegraph* does not survive.
- Four plaintext letters (`j`, `q`, `x`, `z`) do not occur in the notice - blocker: no-key-material. Settling their cipher symbols would require locating another notice in this same key.

## Escalation

- [x] siblings: searched Newspapers.com *The Daily Telegraph* (1876–1878) for `vhddyj` (cannot); no other notice in this key was returned.
- [x] clear-pages: checked the surrounding personal-column notices on p. 8, col. 8; the notice directly above (`JORUD.—`) uses a separate Caesar +3 key and is packaged in `dailytelegraph1877flora`.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription from a 2x crop plus 4x and 6x zooms.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Daily Telegraph* 7 May 1877, `Gdvsr8`, `Vzhsqylk`, and `Chalford impossible` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URL (`811825522`), native full-page dimensions (`2939x3563`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1877 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers all 22 alphanumeric cipher symbols from ciphertext alone on `en-modern` order-4 LM (spaced) and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1877-05-07.txt` and `validation.tsv` and confirms 28 of 29 cipher words (96.6%) and 142 of 142 cipher tokens (100.0%; 141/143 positional letters = 98.6%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.14561` vs null mean `-7.26534`, sd `0.52256`, `z = 9.80`, `p = 0.0002`).
- `docs/_replay.py dailytelegraph1877zz --check`: reproduces with 0 unmarked differences (28/29 words, 142/142 units exact).
- `docs/_validate.py dailytelegraph1877zz`: verdict `pass` on `en-modern` (142 tokens, 22 types, random keys `z = 9.8`, shuffled refit `z = 14.6`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.

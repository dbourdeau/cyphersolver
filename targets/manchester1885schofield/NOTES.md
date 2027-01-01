# Personal notice signed Charles Schofield in Manchester Evening News, 15 June 1885 (`manchester1885schofield`)

Status: read in part (29 Dec 2026). One four-line notice, 37 cipher words, 154 cipher letters (19 distinct letters). From the native scan alone, 31 of 37 cipher words (83.8%) and 148 of 154 cipher units (96.1%) match the recovered custom ROT13-variant key (`shift_+13` with `t -> s`) verbatim. All six remaining word differences are single-letter discrepancies: three stem from a systematic table collision in which cipher `t` stands for plain `s` in eight words (*Sunday* x2, *Betsy*, *see*, *is*, *necessary*, *Charles*, *Schofield*) while also standing for plain `g` in three words (`TRG` = *[G]ET*, `Zbeavat` = *Mornin[g]* x2), and three are compositor or author slips (`Thagnl` x2 = *Sun[d]ay*, `gq` = *t[o]*). Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Monday 15 June 1885 | p. 1, col. 2 (personal column, signed `PUNEYRT TPUBSVRYQ.`) | Roman, 4 lines | 37 | 31 (83.8%) | 6 | no |

## How the cipher works

The notice uses a **custom ROT13-variant monoalphabetic substitution** (`key.tsv`, 19 attested cipher letters): 18 of the 19 observed cipher letters obey standard ROT13 (`+13 mod 26`), while cipher `t` systematically replaces ROT13 `f` as the encipherment of plaintext `s` (occurring 9 times in 8 words: `Thagnl` x2, `Orgtl`, `trr`, `vt`, `arprttnel` with `tt` for `ss`, `PUNEYRT`, and `TPUBSVRYQ`). Cipher `f` never appears anywhere in the notice. Likely because of cursive `f`/`t` confusion in copying out the substitution table or the message, cipher `t` also remains in its standard ROT13 role for plaintext `g` in `TRG` (*[G]ET*) and `Zbeavat` (*Mornin[g]*, twice). Word division, capitalization, and punctuation are preserved; the date `June 13th, 1885.` stands in clear text.

A worked closing line (letter by letter, `shift_+13` with `t -> s`):

    {June 13th, 1885.}   P U N E Y R T   T P U B S V R Y Q .
    {June 13th, 1885.}   C H A R L E S   S C H O F I E L D .

"{June 13th, 1885.} CHARLES SCHOFIELD."

## What was happening

- **The paper.** *Manchester Evening News* (Manchester, England), Monday 15 June 1885, page 1, column 2 (personal column).
- **The message** (`reading_1885-06-15.md`): "[G]ET very near home, and let me receive a letter, no later than Sun[d]ay Mornin[g], and name a place for Betsy and me t[o] see you on Sun[d]ay Mornin[g] or Afternoon It is very necessary. {June 13th, 1885.} CHARLES SCHOFIELD."
- **Context.** An urgent family or personal appeal dated Saturday 13 June 1885 and printed on Monday 15 June 1885, asking an absent relative or acquaintance to return close to home and arrange a Sunday meeting with Betsy and Charles Schofield.

## The key

Nineteen bijective single-letter substitutions on the attested cipher alphabet (`key.tsv`), recovered directly from the ciphertext alone by `derive_key.py`. Without any cribs or wordlists, `derive_key.py` exhaustively evaluates all 51 base Caesar shifts and reversed-alphabet slides together with every single-symbol override on the repository's general `en-modern` order-4 LM (spaced); `shift_+13+t->s` wins cleanly (`-2.0141` vs runner-up `shift_+13+t->t` `-2.2762`), recovering all 19 attested symbols including `o -> b` (*Betsy*) and `t -> s` (*necessary*, *Charles Schofield*).

## Slips of the print

Six single-letter differences (`slips.tsv`):
- **Three `t -> g` vs `t -> s` table collisions:** `TRG` (`SET` for *[G]ET*, line 1) and `Zbeavat` (`Mornins` for *Mornin[g]*, lines 2 and 3). Under standard ROT13 `t` maps to `g`, but here the sender or typesetter also wrote `t` for every single plain `s` (9 tokens in 8 words, including double `tt` in `arprttnel` = *necessary*).
- **Two repeated `g`/`q` slips:** `Thagnl` (`Suntay` for *Sun[d]ay*, lines 2 and 3), where `g` (plain `t`) stands in place of `q` (plain `d`) — a classic handwritten `q`/`g` confusion.
- **One `q`/`b` slip:** `gq` (`td` for *t[o]*, line 3), where `q` (plain `d`) stands in place of `b` (plain `o`).

## Transcription doubts

- All 154 cipher letters - read: verbatim as in `transcription_1885-06-15.txt`; checked: image (cropped native scan), blind second transcription, decode. The first transcription and the completely blind second transcription agreed 100% on every single cipher letter, confirming that `TRG`, `Thagnl`, `Zbeavat`, `gq`, and `arprttnel` are cleanly printed in type and not scan misreadings.
- `{June 13th, 1885.}` (line 4, clear date) - read: `June 13th, 1885.`; checked: image (6x zoom), blind second transcription, decode (unenciphered clear date). On 6x zoom the second digit shows the rounded upper and lower lobes of `3` (`{13th, 15th}` checked), fitting a Saturday 13 June message printed in Monday 15 June's paper.

## Remaining gaps

- Six single-letter mismatches listed in `slips.tsv` (three from the `t` collision between plain `s` and plain `g`, plus `Thagnl` x2 and `gq`) - blocker: needs-physical-access. The original handwritten advertisement copy submitted to the *Manchester Evening News* does not survive.
- Seven plaintext letters (`g`, `j`, `k`, `q`, `w`, `x`, `z`) lack an uncollided cipher symbol in this notice - blocker: no-key-material. Settling the full 26-letter substitution table would require another notice by the same correspondent.

## Escalation

- [x] siblings: searched Newspapers.com *Manchester Evening News* (1884-1887) for `TPUBSVRYQ`, `PUNEYRT`, and `Zbeavat`; no other notice by this sender was returned.
- [x] clear-pages: checked the surrounding personal-column notices on p. 1, col. 2 of the 15 June 1885 issue; none share this key or sender.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription (100% cipher-letter agreement) plus 6x zoom of the clear date.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com follow-up issues, and the web for *Manchester Evening News* 15 June 1885, `TPUBSVRYQ`, `PUNEYRT`, and `Charles Schofield` + `Betsy` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URL (`799864200`), native full-page dimensions (`3961x4962`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1885 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 51 base shifts/slides plus single-symbol overrides on `en-modern` order-4 LM (spaced), uniquely recovering `shift_+13+t->s` (`-2.0141` vs `-2.2762`), and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1885-06-15.txt` and `validation.tsv` and confirms 31 of 37 cipher words (83.8%) and 148 of 154 cipher units (96.1%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.2237` vs null mean `-6.73975`, sd `0.63359`, `z = 7.13`, `p = 0.0002`).
- `docs/_replay.py manchester1885schofield --check`: reproduces with 0 unmarked differences (31/37 words, 148/154 units exact).
- `docs/_validate.py manchester1885schofield`: verdict `pass` on `en-modern` (154 tokens, 19 types, random keys `z = 7.1`, shuffled refit `z = 9.1`, annealer power `-2.222`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.

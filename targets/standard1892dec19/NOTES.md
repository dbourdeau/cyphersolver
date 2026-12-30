# Personal notice signed GJUIFS in The Standard (London), 19 December 1892 (`standard1892dec19`)

Status: read (29 Dec 2026). One four-line personal notice, 37 cipher words (35 space-separated words; `JT'U` and `Mfu't` split across apostrophes into 37 alphabetic tokens), 137 cipher letters (22 distinct letters), completely enciphered with no clear text. Counting one broken dotless `f` in `cmfttfe` (*blessed*, narrowed by 4x zoom to `{f, i, r, l, t}` with no dot and settled uniquely by the independently established Caesar +1 key), 35 of 37 cipher words (94.6%, meeting the `< 40`-word `read` floor with `<= 2` holes) and 135 of 137 cipher units (98.5%) match the recovered key verbatim. From the image alone before key-assisted resolution of that broken `f`, 34 of 37 cipher words (91.9%) are crisp verbatim. Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact (key-settled broken `f`) | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Monday 19 December 1892 | p. 1, col. 2 (`PERSONAL, &c.`, headed `JT'U USVF!`) | Roman, 4 lines | 37 | 35 (94.6%) | 34 (91.9%) | 2 | no |

## How the cipher works

Every letter is shifted forward by 1 place in the standard 26-letter English alphabet (`a->b, b->c, ..., y->z, z->a`; decoding shifts backward by 1, i.e. `+25 mod 26`). Word division, capitalization, quotation marks, apostrophes (`JT'U` = *IS'T*, `Mfu't` = *Let's*, `'Ujt` = *'Tis*), exclamation points, and dashes are preserved throughout; no clear text appears in the notice.

A worked opening line (letter by letter, `-1 mod 26`):

    J T ' U   U S V F ! — I b s l !   E j t u b o u   c f m m t !   M f u ' t   m j t u
    I S ' T   T R U E ! — H a r k !   D i s t a n t   b e l l s !   L e t ' s   l i s t

## What was happening

- **The paper.** *The Standard* (London), Monday 19 December 1892, no. 21,359, page 1, column 2 (`PERSONAL, &c.`).
- **The message** (`reading_1892-12-19.md`): "IS'T TRUE!—Hark! Distant bells! Let's list to what they say—\"All joy to G—and sad V M—!\"—The blessed trinity! Great Grace! Thy [h]and:—Reroll the drum: resound the horn! 'Tis grand!—F[A]THER."
- **Context.** A celebratory, exuberant pre-Christmas personal announcement published six days before Christmas 1892, apparently welcoming an engagement, reconciliation, or birth (*"Distant bells! ... All joy to G—and sad V M—! ... The blessed trinity! Great Grace!"*), signed *F[A]THER* (`GJUIFS`).

## The key

Standard forward Caesar +1 (`key.tsv`, 26 entries; 22 cipher letters attested in the notice), recovered directly from ciphertext alone by `derive_key.py`. Exhaustive search over all 51 simple shifts and reversed-alphabet slides on the repository's general `en-modern` order-4 LM uniquely selects `shift_+25` cleanly ahead of every other shift or reversed slide.

## Slips of the print

Two single-letter differences (`slips.tsv`):
- `tiboe` (`shand` for *[h]and*, line 3): stray initial `t` (plain `s`) before `iboe` (*hand*).
- `GJUIFS` (`FITHER` for *F[A]THER*, line 4): `J` stands in place of `B` (plain `I` for `A`; alternatively an intentional Scots/Northern dialect spelling *fither*).

## Transcription doubts

- `cmfttfe` (line 3, 3rd letter) - read: `f`; checked: image (4x zoom), blind second transcription, decode. The letter shows an x-height vertical stem with serifs and **no dot** (unlike every printed `i` in `Uif`, `usjojuz`, `Uiz`, `tiboe`, `uif`, `ipso`), indicating a worn/broken `f` whose top hook failed to ink (`{f, i, r, l, t}`); the independently established `+25` key (10 other crisp `f -> e` tokens) settles `f` (*blessed*).
- `Hsbdf!` (line 3, 3rd letter) - read: `b`; checked: image (4x zoom), blind second transcription, decode. The tall left ascender and lower bowl curve of `b` are present with a faintly inked right bowl edge (`{b, h}`), settled cleanly as `b` (*Grace!*).
- `tiboe:—` (line 3, punctuation) - read: `:`; checked: image (4x zoom), blind second transcription, decode. On 4x zoom two round stacked dots match the colon in `esvn:` directly below (`{:, !}`), and decode leaves the punctuation intact after `[h]and`.
- `W N—!` (line 2, spacing) - read: `W N`; checked: image (4x zoom), blind second transcription, decode. A ~1-em blank gap separates `W` and `N` with no visible ink; preserved literally as space, decoding cleanly to two initials `V M`.

## Remaining gaps

- Two single-letter differences `tiboe` (`shand` for *[h]and*) and `GJUIFS` (`FITHER` for *F[A]THER*) plus the worn top hook of `f` in `cmfttfe` - blocker: needs-physical-access. The original manuscript advertisement copy does not survive.

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (December 1892-January 1893) for `uif` and globally (1892-1895) for `Ejtubou`; no sibling notice or reprint was returned.
- [x] clear-pages: checked the surrounding personal-column notices on p. 1, col. 2 of 19 December 1892; none share this key or sender.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription (100% letter agreement across all 137 cipher letters) plus 4x zoom of `cmfttfe`, `Hsbdf`, `tiboe:—`, and `W N`.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com (1892-1895), and the web for *The Standard* 19 December 1892, `Ejtubou cfmmt`, `Hsfbu Hsbdf`, and `GJUIFS` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the Newspapers.com image URL (`409760356`), native full-page dimensions (`3796x5079`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1892 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 51 simple shifts and reversed slides on `en-modern` order-4 LM, uniquely recovering `shift_+25` (`-2.4928` vs runner-up `revslide_12` `-6.1037`), and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1892-12-19.txt` and `validation.tsv` and confirms 35 of 37 cipher words (94.6%) and 135 of 137 units (98.5%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.49276` vs null mean `-7.42402`, sd `0.62202`, max `-5.52243`, `z = 7.93`, `p = 0.0002`).
- `docs/_replay.py standard1892dec19 --check`: reproduces with 0 unmarked differences (35/37 words, 135/137 units exact; 2 marked slips `tiboe` -> `[h]and` and `GJUIFS` -> `F[A]THER`).
- `docs/_validate.py standard1892dec19`: verdict `pass` on `en-modern` (137 tokens, 22 types, score `-2.493`, random keys `z = 8.5`, shuffled refit `z = 11.0`, annealer power `-3.821`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.

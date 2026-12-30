# Personal notice headed ZIT in The Standard (London), 5 December 1890 (`standard1890zit`)

Status: read (29 Dec 2026). One notice, 56 printed cipher words (57 logical words), 247 cipher letters. From the native scan alone, 55 of 56 printed cipher words (98.2%) and 242 of 247 units (98.0%) match the recovered alternating-shift key verbatim; the sole difference is one omitted word space (`zrqrccj`, fusing odd-phase `zr` = *as* and even-phase `qrccj` = *steel*), with zero letter-substitution slips anywhere in the notice. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Friday 5 December 1890 (no. 20,721) | p. 1, col. 2 (personal column, no section heading printed) | Roman, 6 lines (`ZIT.—...`) | 56 | 55 (98.2%) | 1 | no |

## How the cipher works

The notice uses a **period-2 word-alternating Caesar shift** (`key.tsv`):
- **Phase 1 (odd logical words):** plain letters shifted backward by 1 (`a -> z`, `b -> a`, ..., `z -> y`; decoded `+1 mod 26`).
- **Phase 2 (even logical words):** plain letters shifted backward by 2 (`a -> y`, `b -> z`, ..., `z -> x`; decoded `+2 mod 26`).

Word division and sentence/proper-noun capitalization are kept; the drop-cap heading `ZIT.—` stands in clear text (and `Zit` also reappears enciphered in odd phase as `Yhs` on line 5).

A worked opening line (word by word, alternating `+1` and `+2`):

    M h m d  (+1)   u c y p w  (+2)   l n m s g r  (+1)   l m r  (+2)   g d z q c  (+1)   c v a c n r  (+2)   " r z e d "  (+1)
    N i n e         w e a r y         m o n t h s         n o t         h e a r d         e x c e p t         " s a f e "

"Nine weary months not heard except 'safe'..."

## What was happening

- **The paper.** *The Standard* (London), Friday 5 December 1890 (no. 20,721), page 1, column 2 (personal column; no `PERSONAL, &c.` banner is printed above `BROWN EYES.` at the top of column 2).
- **The message** (`reading_1890-12-05.md`): "Nine weary months not heard except 'safe' When shall I am living twenty Riggindale Road Streatham Fanny Clark here is really a sister Her affairs not settled All well Our love true [as steel] can I write you Zit been ill My heart yearns for you When writing Waithman you omitted Memo of accounts send it now."
- **Place.** Riggindale Road in Streatham (South London, SW16) is a real Victorian residential street, corroborated by the decipherment.

## The key

Two 26-letter shift alphabets (`1/<ch> -> +1`, `2/<ch> -> +2`, `key.tsv`), recovered directly from the ciphertext alone by `derive_key.py`, which exhaustively evaluates all 26 x 26 = 676 period-2 word-shift pairs (including all 26 period-1 monoalphabetic shifts) with a 2-state Viterbi word-phase model on the repository's general `en-modern` order-4 LM (spaced). Forty distinct phase-tagged symbols (`1/a..2/z`) occur across the 240 read tokens in `validation.tsv`.

## Slips of the print

One word-boundary slip (`slips.tsv`):
- `zrqrccj` (line 4, *[as steel]*): the compositor omitted the word space between logical word 33 (`zr`, phase 1 `+1` -> `as`) and logical word 34 (`qrccj`, phase 2 `+2` -> `steel`). Subsequent word 35 (`bzm` -> `can`) resumes phase 1 cleanly, confirming that the sender enciphered two separate words and the space was dropped in typesetting. In `validation.tsv`, all 7 letters of `zrqrccj` are marked unread (`?`) so no manual split enters the statistical validation.

## Transcription doubts

- `zrqrccj` (line 4, *[as steel]*) - read: `zrqrccj`; checked: image (5x zoom), blind second transcription, decode. Both `c` glyphs are cleanly open on the right without crossbars (contrasting with barred `e` in `zeezhqr`, `ne`, `enq`), confirming `cc` (+2 -> `ee` in *steel*).
- `Pgeeglbyjc` (line 2, *Riggindale*) - read: `Pgeeglbyjc`; checked: image (2x zoom), blind second transcription, decode. First `e` is slightly lighter at top-right but both `e` crossbars are visible (`{e, c}` checked), and `g` + `l` + `b` + `y` + `j` + `c` (+2) yield *Riggindale*.
- `ZIT.` (line 1, clear heading) - read: `ZIT.`; checked: image (2x zoom), blind second transcription, decode. Top-right serif of `I` is slightly lighter than the left (`{I, 1}` checked), corroborated by `Yhs` (+1 -> *Zit*) on line 5.

## Remaining gaps

None. All 55 non-fused printed words decode verbatim with 0 letter errors, and the single fused token `zrqrccj` is completely explained as `zr` (+1 = *as*) + `qrccj` (+2 = *steel*).

## Escalation

- [x] siblings: searched Newspapers.com (1890–1891) for `gdzqs` and `vqhsd`; no other notice from `ZIT` was returned.
- [x] clear-pages: checked the surrounding personal-column notices on the same page; none connect to `ZIT`.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription from a 2x crop plus 5x zoom.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Standard* 5 December 1890, `Mhmd ucypw`, and `Riggindale Road Streatham Fanny Clark` returned no prior reading.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URL (`409650869`), native full-page dimensions (`3851x4551`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1890 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 676 period-2 word-shift pairs on `en-modern` order-4 LM (spaced), uniquely recovering `(+1, +2)`, and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1890-12-05.txt` and `validation.tsv` and confirms 55 of 56 printed words (98.2%) and 242 of 247 positional letters (98.0%) exact.
- `control.py`: 5,000-trial random-key control on 240 phase-tagged tokens (`en-modern` order-4 LM: `obs -2.23175` vs null mean `-7.29958`, sd `0.41605`, `z = 12.18`, `p = 0.0002`).
- `docs/_replay.py standard1890zit --check`: reproduces with 0 unmarked differences (55/56 words, 242/247 units exact).
- `docs/_validate.py standard1890zit`: verdict `pass` on `en-modern` (240 read tokens, 7 unread, 40 types, random keys `z = 11.6`, shuffled refit `z = 11.7`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.

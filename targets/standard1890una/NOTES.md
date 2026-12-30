# Two personal notices headed UNA signed "5." in The Standard (London), 17 and 25 July 1890 (`standard1890una`)

Status: read (30 Dec 2026). Two connected notices (17 July and 25 July 1890), 40 cipher words, 192 cipher letters (21 distinct symbols). Under the recovered key, 40 of 40 cipher words (100.0%) and 192 of 192 cipher letters (100.0%) decode verbatim with 0 print slips; from the image alone without key-assisted settlement of four soft-ink `c/e` letters on 25 July (`wuwcn`, `chvgt`, `ujcnn`, `jcxg`), 36 of 40 cipher words (90.0%) and 188 of 192 letters (97.9%) are crisp and unambiguous (17 July is 11 of 11 words and 49 of 49 letters = 100.0% blind-verified). Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notices

| Issue | Place | Type | Cipher words | Exact (key-settled) | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Thursday 17 July 1890 (no. 20,600) | p. 1, col. 2 (personal column) | Roman, 2 lines (`UNA.—...—"5."`) | 11 | 11 (100.0%) | 11 (100.0%) | 0 | no |
| Friday 25 July 1890 (no. 20,607) | p. 1, col. 2 (personal column) | Roman, 4 lines (`UNA.—...—"5."`) | 29 | 29 (100.0%) | 25 (86.2%) | 0 | no |
| **Total** | | **2 connected notices** | **40** | **40 (100.0%)** | **36 (90.0%)** | **0** | **no** |

## How the cipher works

Both notices use a **forward Caesar shift by 2** (`plain -> cipher` advances two steps in the 26-letter alphabet: `a -> c`, `b -> d`, ..., `z -> b`; decoding shifts `-2` or `+24 mod 26`). Word division, capitalization, commas, and final periods are kept; the heading `UNA.—` and signature `—"5."` stand in clear text (wrapped in `{...}` in `transcription_*.txt`).

A worked line (17 July 1890, line 1, letter by letter):

    H k p f   n g v v g t   y c k v k p i   c v   c w p v u   v q y p ,   h g v e j
    F i n d   l e t t e r   w a i t i n g   a t   a u n t s   t o w n ,   f e t c h

"Find letter waiting at aunts town, fetch..."

## What was happening

- **A linked two-part exchange.** Both notices appear in the front-page personal column of *The Standard* addressed to `UNA` and signed `"5."`:
  - **17 July 1890** (`reading_1890-07-17.md`): *"Find letter waiting at aunts town, fetch letter soon as able."*
  - **25 July 1890** (`reading_1890-07-25.md`): *"Letter been waiting at usual place since the seventeenth, fetch letter soon, dont write after the thirtyfirst, send paper after seeing this, then shall know you have seen this."*
- **Likely the same writers in 1889.** The notices headed `14.` and signed `26.` (`../standard1889fourteen/`, a shift of 1) also send letters to an "aunts town" and use the phrase "after seeing this, then i shall know you have seen it". This is an inference from the wording, not proved.
- **Internal cross-reference.** The phrase *"since the seventeenth"* in the 25 July notice explicitly confirms that it is a direct follow-up to the 17 July notice after the waiting letter went uncollected for eight days. (A separate notice on 10 February 1891 in *The Standard*—addressed to `5.` and signed `UNA.`—uses a different key, forward Caesar +1, and is documented separately.)

## The key

One 26-letter shift rule (`cipher - 2 mod 26`, `key.tsv`), recovered uniquely from the pooled ciphertext letters alone by `derive_key.py` (`shift_+24`: `-1.9429` vs runner-up `revslide_13` `-6.4313` on `en-modern` order-4 LM). Twenty-one distinct cipher letters occur across the two notices; the remaining five (`b`, `l`, `o`, `s`, `z`) follow directly from the shift rule.

## Slips of the print

None (`slips.tsv` has zero entries). Every cipher word in both notices decodes verbatim (with unspaced `thirtyfirst` and unpunctuated `aunts`, `dont` reflecting normal Victorian personal-column brevity).

## Transcription doubts

- 17 July 1890 (all 49 cipher letters) - read: verbatim as in `transcription_1890-07-17.txt`; checked: image (2x crop), blind second transcription, decode. Pass 1 and completely blind Pass 2 agreed 100.0% (49 of 49 letters).
- `wuwcn`, `chvgt`, `ujcnn`, `jcxg` (25 July 1890, lines 1-4, *usual*, *after*, *shall*, *have*) - read: `wuwcn`, `chvgt`, `ujcnn`, `jcxg`; checked: image (2x crop and 8x zoom), blind second transcription, decode. In the smaller 2939 x 3483 px scan of 25 July, these four `c` glyphs are softly inked so the image allows `{c, e}` (Pass 1 read `c` in all four; completely blind Pass 2 read `e` in all four while agreeing on all other 139 of 143 letters, including `rnceg`, `ukpeg`, `yckvkpi`, `cv`, and the second `chvgt`). Each is settled uniquely to `c` (*a*) by the Caesar +2 key established from the rest of the notices.

## Remaining gaps

- Five cipher letters (`b`, `l`, `o`, `s`, `z`) do not occur across the 192 cipher letters of these two notices - blocker: no-key-material. All 26 mappings are fixed by the uniform shift rule (`-2 mod 26`).

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (May-September 1890) for `UNA`, `ngvvgt`, `yckvkpi`, and `hgvej`; recovered both the 17 July and 25 July 1890 notices signed `"5."` and found no further notices in this key.
- [x] clear-pages: checked adjacent notices on p. 1, col. 2 of 17 July and 25 July 1890; none share this key or sender.
- [x] known-keys: not needed; key recovered uniquely from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, F. E. Hulme (1898), and the web on 29-30 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by completely blind second transcriptions of both scans (`work/readers.tsv`: 49/49 = 100.0% on 17 July, 139/143 = 97.2% on 25 July, 188/192 = 97.9% overall) plus 8x pixel zoom of all four `c/e` doubts.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29-30 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com follow-up issues, F. E. Hulme (*Cryptography*, 1898), and the web for *The Standard* 17 July and 25 July 1890, `UNA`, `ngvvgt`, `yckvkpi`, and `ugxgpvggpvj` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the Newspapers.com image URLs (`409621931` and `1008277566`), native full-page dimensions (`3847x4636` and `2939x3483`), and SHA-256 checksums of the locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1890 newspaper text is out of copyright; no licensed scan images are committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+24` uniquely from ciphertext alone (`-1.9429` vs runner-up `revslide_13` `-6.4313` on `en-modern` order-4 LM).
- `decode.py --check`: reproduces `decryption_1890-07-17.txt`, `decryption_1890-07-25.txt`, and `validation.tsv` and confirms 40 of 40 cipher words (100.0%) and 192 of 192 units (100.0%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -1.94291` vs null mean `-7.23706`, sd `0.70889`, max `-4.96020`, `z = 7.47`, `p = 0.0002`).
- `docs/_replay.py standard1890una --check`: reproduces with 0 unmarked differences (40/40 words, 192/192 units exact).
- `docs/_validate.py standard1890una`: verdict `pass` on `en-modern` (192 tokens, 21 types, score `-1.943`, random keys `z = 7.9`, shuffled refit `z = 17.6`, annealer power `-1.943`).

## Credit

Andrew Beling, with AI agents, 30 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription of both notices, 8x pixel inspection, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.

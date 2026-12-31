# Personal notice headed HINDOSTAN in The Standard (London), 5 October 1889 (`standard1889hindostan`)

Status: read (30 Dec 2026). One notice, 21 cipher words, 90 cipher letters (19 distinct symbols). Counting the three soft-ink glyphs where the image allows two shapes and the shift +3 key established from the rest of the notice settles one (`rxw`, `ehg`, `zklvnhb`), 21 of 21 cipher words (100.0%) and 90 of 90 cipher letters (100.0%) match the recovered key verbatim, with 0 print slips; from the image alone without key assistance, 18 of 21 cipher words (85.7%) and 87 of 90 letters (96.7%) are crisp and unambiguous. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue | Place | Type | Cipher words | Exact (key-settled) | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Saturday 5 October 1889 (no. 20,356) | p. 1, col. 2 (personal column) | Roman, 3 lines (`HINDOSTAN.—`) | 21 | 21 (100.0%) | 18 (85.7%) | 0 | no |

## How the cipher works

The notice uses a classic **forward Caesar shift by 3** (`plain -> cipher` advances three steps in the 26-letter alphabet: `a -> d`, `b -> e`, ..., `z -> c`; decoding shifts `-3` or `+23 mod 26`). Word division, hyphens (`tartan-eyed`, `bed-clothes`), capitalization (`L` = *I*, `Wlqulev` = *Tinribs*), and final period are kept; only the heading `HINDOSTAN.—` stands in clear text (wrapped in `{...}` in `transcription_1889-10-05.txt`).

A worked line (line 1, letter by letter):

    L   k d y h   g l v f r y h u h g   w k d w   w k h
    I   h a v e   d i s c o v e r e d   t h a t   t h e

"I have discovered that the..."

## What was happening

- **The joke.** Under the heading `HINDOSTAN.—` in the front-page personal column of *The Standard* on Saturday 5 October 1889, a playful correspondent announces (`reading_1889-10-05.md`): *"I have discovered that the tartan-eyed man who wears out the bed-clothes and drinks all the whiskey is Tinribs."*
- **Context.** *Tinribs* was a humorous 19th-century British nickname (used for a thin person or comic character); *tartan-eyed* and *whiskey* give the notice a Scottish-tinged teasing tone, likely placed as an inside joke among friends or clubmates under an Anglo-Indian catchword (`HINDOSTAN`).

## The key

One 26-letter shift rule (`cipher - 3 mod 26`, `key.tsv`), recovered uniquely from the 90 cipher letters alone by `derive_key.py` (`shift_+23`: `-2.0527` vs runner-up `revslide_24` `-6.2074` on the repository's general `en-modern` order-4 LM). Nineteen distinct cipher letters occur in the notice; the remaining seven (`a`, `c`, `i`, `j`, `m`, `s`, `t`) follow directly from the shift rule.

## Slips of the print

None (`slips.tsv` has zero entries). Every cipher word decodes verbatim once the blind second transcription's `hbhg` (*eyed*) is confirmed at 8x zoom.

## Transcription doubts

- `hbhg` (line 2, *eyed*) - read: `hbhg`; checked: image (8x zoom), blind second transcription, decode. The first pass misread the initial glyph as `b` (`bbhg`); the completely blind second reader read `hbhg`, and 8x zoom confirms the open bottom arch of `h` (with a stray baseline ink speck after the final `g`).
- `rxw` (line 2, *out*) - read: `rxw`; checked: image (8x zoom), blind second transcription, decode. The middle glyph is compact and slightly blurred (`{x, z}` allowed by the image; Pass 1 read `rxw`, blind Pass 2 read `rzw`); settled uniquely to `x` (*out*) by the Caesar +3 key established from the rest of the notice.
- `ehg` (line 2, *bed*) - read: `ehg`; checked: image (8x zoom), blind second transcription, decode. The initial letter shows a faint crossbar inside its rounded bowl (`{e, c}` allowed by the image; Pass 1 read `ehg`, blind Pass 2 read `chg`); settled uniquely to `e` (*bed*) by the key established from the rest of the notice.
- `zklvnhb` (line 3, *whiskey*) - read: `zklvnhb`; checked: image (8x zoom), blind second transcription, decode. The top bar of the initial `z` is lightly inked (`{z, r}` allowed by the image), though both readers separately read `z`, confirmed by decode.
- `Wlqulev.` (line 3, *Tinribs.*) - read: `Wlqulev.`; checked: image (8x zoom), blind second transcription, decode. Both passes agreed verbatim; 8x zoom confirms every glyph cleanly (`W-l-q-u-l-e-v`).

## Remaining gaps

- Seven cipher letters (`a`, `c`, `i`, `j`, `m`, `s`, `t`) do not occur in this 90-letter notice - blocker: no-key-material. All 26 mappings are determined by the uniform shift rule (`-3 mod 26`), and no further notices by this sender were found.

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (September-December 1889) for `HINDOSTAN`, `Wlqulev`, `zklvnhb`, and `glvfryhuhg`; no other notice by this sender appeared.
- [x] clear-pages: checked adjacent notices on p. 1, col. 2 of 5 October 1889; none share this key or sender.
- [x] known-keys: not needed; key recovered uniquely from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, F. E. Hulme (1898), and the web on 29-30 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription (`work/readers.tsv`, 87/90 = 96.7% raw letter agreement) plus 8x pixel zoom of every discrepancy and doubt.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29-30 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com follow-up issues, F. E. Hulme (*Cryptography*, 1898), and the web for *The Standard* 5 October 1889, `HINDOSTAN`, `Tinribs`, `glvfryhuhg`, and `Wlqulev` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the Newspapers.com image URL (`409705945`), native full-page dimensions (`3788x4520`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1889 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+23` uniquely from ciphertext alone (`-2.0527` vs runner-up `revslide_24` `-6.2074` on `en-modern` order-4 LM).
- `decode.py --check`: reproduces `decryption_1889-10-05.txt` and `validation.tsv` and confirms 21 of 21 cipher words (100.0%) and 90 of 90 units (100.0%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.05270` vs null mean `-6.93363`, sd `0.62861`, max `-4.63847`, `z = 7.76`, `p = 0.0002`).
- `docs/_replay.py standard1889hindostan --check`: reproduces with 0 unmarked differences (21/21 words, 90/90 units exact).
- `docs/_validate.py standard1889hindostan`: verdict `pass` on `en-modern` (90 tokens, 19 types, score `-2.053`, random keys `z = 8.4`, shuffled refit `z = 6.2`, annealer power `-3.445`).

## Credit

Andrew Beling, with AI agents, 30 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, 8x pixel inspection, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.

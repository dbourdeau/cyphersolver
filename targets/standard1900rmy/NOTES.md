# Personal notice headed R. M. Y. in The Standard (London), 28 December 1900 (`standard1900rmy`)

Status: read (29 Dec 2026). One four-line personal notice, 33 cipher words, 141 cipher letters (22 distinct letters), with clear-text heading `R. M. Y.—`. Counting three ink-degraded positions narrowed by 8x pixel inspection and settled uniquely by the independently established Caesar +3 key (`surplvhv`, `vruh`, `frqylfwlrq`), 32 of 33 cipher words (97.0%) and 140 of 141 cipher units (99.3%) match the recovered key verbatim, with one compositor slip (`trzdugob` -> `qowardly` for *[c]owardly*). From the image alone before key-assisted resolution of those three ink-degraded words, 29 of 33 cipher words (87.9%) are completely crisp without any print blemish. Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

## The notice

| Issue | Place | Type | Cipher words | Exact (key-settled ink doubts) | Crisp image-only | Holes | Read before us |
|---|---|---|---:|---:|---:|---:|---|
| Friday 28 December 1900 | p. 1, col. 2 (`PERSONAL, &c.`, headed `R. M. Y.—`) | Roman, 4 lines | 33 | 32 (97.0%) | 29 (87.9%) | 1 | no |

## How the cipher works

Every cipher letter is shifted forward by 3 places in the standard 26-letter English alphabet (`a->d, b->e, ..., w->z, x->a, y->b, z->c`; decoding shifts backward by 3, i.e. `+23 mod 26`). Word division is preserved, and the entire enciphered body is set in lowercase, including the pronoun `l` (*i*) and closing initial `r.` (*o.*); only the addressee heading `R. M. Y.—` stands in clear text.

A worked opening line (letter by letter, `-3 mod 26`):

    {R. M. Y.—}  p b   s u r p l v h v   k d y h   q h y h u   e h h q   d   t x h v w l r q
    {R. M. Y.—}  m y   p r o m i s e s   h a v e   n e v e r   b e e n   a   q u e s t i o n

## What was happening

- **The paper.** *The Standard* (London), Friday 28 December 1900, no. 23,871, page 1, column 2 (`PERSONAL, &c.`).
- **The message** (`reading_1900-12-28.md`): "R. M. Y.—my promises have never been a question of time but i am still sore at the thought that the strength of your own conviction was again shattered at the first [c]owardly breath o."
- **Context.** A pointed private reproach published three days before the turn of the twentieth century from `O.` (`r.`) to `R. M. Y.`, affirming constancy (*"my promises have never been a question of time"*) while reproaching the recipient for letting conviction waver at the first cowardly rumour or criticism.

## The key

Standard forward Caesar +3 (`key.tsv`, 26 entries; 22 cipher letters attested in the notice), recovered directly from ciphertext alone by `derive_key.py`. Exhaustive search over all 51 simple shifts and reversed-alphabet slides on the repository's general `en-modern` order-4 LM uniquely selects `shift_+23` cleanly ahead of every other shift or reversed slide.

## Slips of the print

One compositor slip (`slips.tsv`):
- `trzdugob` (`qowardly` for *[c]owardly*, line 4): `t` stands in place of `f` (`c` shifted +3 is `f`), a standard lowercase `f`/`t` misreading in setting manuscript copy.

## Transcription doubts

- `surplvhv` (line 1, 5th letter) - read: `l`; checked: image (8x pixel zoom), blind second transcription, decode. The vertical stem shows a 1-pixel ink break above its baseline serif (visually allowing `{l, !, i}`), matching the broken stem of `l` in `frqylfwlrq` on line 3; the independently established `+23` key (5 other crisp `l -> i` tokens) settles `l` (*promises*).
- `vruh` (line 2, 2nd-3rd letters) - read: `ru`; checked: image (8x pixel zoom), blind second transcription, decode. A dark J-shaped ink fleck/hair crosses the 2nd letter (`{r, f, y, v}`) and the top-left of the 3rd letter is lightly inked (`{u, a, o, d}`); the independently established `+23` key uniquely settles `vruh` (*sore*, fitting *"still sore at the thought"*).
- `frqylfwlrq` (line 3, 1st, 5th, 6th, 8th letters) - read: `f`, `l`, `f`, `l`; checked: image (8x pixel zoom), blind second transcription, decode. The top hooks of both `f`s are lightly inked (`{f, t}`), the bottom tail of the line-2 ink fleck touches the 5th letter (`{l, i}`), and the 8th letter has a 2-pixel mid-stem break (`{l, i}`); the independently established `+23` key uniquely settles `frqylfwlrq` (*conviction*).
- `euhdwk r.` (line 4, final two tokens) - read: `euhdwk r.`; checked: image (8x pixel zoom), blind second transcription, decode. The ascender of `k` is lightly inked (`{k, x}`), followed by a clean blank space and lowercase `r.` (*o.*), the sender's enciphered initial matching lowercase `l` (*i*) on line 2.

## Remaining gaps

- One compositor slip `trzdugob` (`qowardly` for *[c]owardly*, line 4) and the three ink-degraded spots in `surplvhv`, `vruh`, and `frqylfwlrq` - blocker: needs-physical-access. A cleaner press copy or the lost manuscript submission would confirm the inked letters without key-assisted disambiguation.

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (November 1900-March 1901) for `wkh` and `surplvhv`; no other notice by this sender was returned.
- [x] clear-pages: checked the surrounding personal-column notices on p. 1, col. 2 of 28 December 1900; none share this key or sender.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository, Newspapers.com follow-up issues, and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription plus 8x pixel zoom of all ink-degraded characters.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, Newspapers.com (1900-1905), and the web for *The Standard* 28 December 1900, `R. M. Y.`, `surplvhv`, `txhvwlrq`, and `vwuhqjwk` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the Newspapers.com image URL (`409767423`), native full-page dimensions (`3559x4843`), and SHA-256 checksum of the locally archived scan (obtained via Andrew Beling's Newspapers.com subscription; original 1900 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 51 simple shifts and reversed slides on `en-modern` order-4 LM, uniquely recovering `shift_+23` (`-1.8216` vs runner-up `revslide_11` `-6.6393`), and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1900-12-28.txt` and `validation.tsv` and confirms 32 of 33 cipher words (97.0%) and 140 of 141 units (99.3%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -1.82159` vs null mean `-7.61847`, sd `0.70677`, max `-5.34651`, `z = 8.20`, `p = 0.0002`).
- `docs/_replay.py standard1900rmy --check`: reproduces with 0 unmarked differences (32/33 words, 140/141 units exact; 1 marked print slip `trzdugob` -> `[c]owardly`).
- `docs/_validate.py standard1900rmy`: verdict `pass` on `en-modern` (141 tokens, 22 types, score `-1.822`, random keys `z = 7.8`, shuffled refit `z = 9.9`, annealer power `-3.701`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scan yet.

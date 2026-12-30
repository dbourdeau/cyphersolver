# Seven personal notices from 26 to 14 in The Standard (London), June–December 1889 (`standard1889fourteen`)

Status: read in part (29 Dec 2026). Seven connected notices, 225 cipher words, 1,018 read cipher letters (plus 2 unread faded positions on 4 December 1889). From the native scans alone, 205 of 225 cipher words (91.1%) and 1,001 of 1,018 read units (98.3%; 998/1,023 positional letters = 97.6%) match the recovered Caesar +1 key verbatim. Five of the seven notices individually meet the read bar (4 June 20/20 = 100.0%, 20 June 44/45 = 97.8%, 24 June 55/56 = 98.2%, 28 June 20/21 = 95.2%, and 13 July 28/30 = 93.3% under the short-text floor); the remaining two issues (9 July and 4 December) carry heavy compositor slips or worn ink on line 2. Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

## The notices

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | State | Read before us |
|---|---|---|---:|---:|---:|---|---|
| Tuesday 4 June 1889 | p. 1, col. 2 (`14.—...—26.`) | Roman, 2 lines | 20 | 20 (100.0%) | 0 | read | no |
| Thursday 20 June 1889 | p. 1, col. 2 (`14.—...—26.`) | Roman, 5 lines | 45 | 44 (97.8%) | 1 | read | no |
| Monday 24 June 1889 | p. 1, col. 2 (`14.—...—26.`) | Roman, 6 lines | 56 | 55 (98.2%) | 1 | read | no |
| Friday 28 June 1889 | p. 1, col. 2 (`14. ...—26.`) | Roman, 3 lines | 21 | 20 (95.2%) | 1 | read | no |
| Tuesday 9 July 1889 | p. 1, col. 2 (`14.—...—26.`) | Roman, 4 lines | 27 | 19 (70.4%) | 8 | read in part | no |
| Saturday 13 July 1889 | p. 1, col. 2 (`14.—...—26.`) | Roman, 4 lines | 30 | 28 (93.3%) | 2 | read | no |
| Wednesday 4 December 1889 | p. 1, col. 2 (`14.—...—26.`) | Roman, 3 lines | 26 | 19 (73.1%) | 7 | read in part | no |
| **Total** | | | **225** | **205 (91.1%)** | **20** | **read in part** | |

## How the cipher works

All seven notices use a **forward Caesar shift by 1** (`a -> b`, `b -> c`, ..., `z -> a`; decoded `-1 mod 26`, `key.tsv`). Word division, capitalization, and punctuation are kept; the numeric heading `14.—`, signature `—26.`, and one clear word `and` (13 July, line 2) stand in clear text. Note that on 24 June 1889 the Poste Restante initials `B.C` are themselves shifted (`A.B`).

A worked opening line (4 June 1889, letter by letter, `-1 mod 26`):

    X i f o   z p v   d p n f   u i j t   x b z   x s j u f   b o e   u f m m   n f
    W h e n   y o u   c o m e   t h i s   w a y   w r i t e   a n d   t e l l   m e

"When you come this way write and tell me..."

## What was happening

- **The paper.** *The Standard* (London), page 1, column 2 (personal column), across seven issues from 4 June to 4 December 1889.
- **The narrative** (`reading_*.md`):
  - **4 June 1889:** "When you come this way write and tell me where to meet you out first time, try to come soon."
  - **20 June 1889:** "Utterl[y] impossible to bolt, i, never meant that, must wait till you are free, shall only write to you through the standard, seventh day of each month, safest, never telegraph, write after seeing this, then i shall know you have seen it, impossible to bolt."
  - **24 June 1889:** "Did you see thursdays standard? Shall not feel happy till you promise you wont bolt, it is impracticable for us both, we must wait darling till free, ask at general post office where aunt lives, if letters can be sent addr[e]ssed A.B there, write and tell me what days to send letter each month there."
  - **28 June 1889:** "Received, look for letter at Post Restante where aunt lives, first post saturday morning, write soon as possi[b]le after receiving letter."
  - **9 July 1889:** "Shall arrive at aunts town at twelve thirty five. Shall wait bet[wee]n station and cathol[i]c [c]hurch t[i]ll five, Try utmost. Tel[e]graph if impossi[b]le [b]efore ten tu[e]sday morning."
  - **13 July 1889:** "Every lette[r] safely received. Sending another letter same address, and place aunts town, call there after sunday, then letter will have arrived, shall send letter there every sunday, untill furt[h]er notice."
  - **4 December 1889:** "If you have receiv[e]d letter wish you would write m[e] [at] onc[e], a[n]d t[e]ll me you ar[e] not cross, if you dont shall think you are."
- **Likely the same writers later.** `../standard1890una/` (July 1890, a shift of 2, from `5.` to `UNA`) also uses an "aunts town" for letters and the phrase "after seeing this, then shall know you have seen this". `../standard1891una/` (February 1891, from `UNA` to `5.`) has the same shift of 1 as here. This is an inference from the wording, not proved.
- **Context.** A six-month clandestine correspondence in which `26` repeatedly urges `14` not to elope ("bolt") until `14` is free, arranges Poste Restante delivery under the cover initials `A.B` at the town where an aunt lives, and schedules a rendezvous between the railway station and the Catholic church.

## The key

One 26-letter Caesar shift (`cipher -> (cipher - 1) mod 26`, `key.tsv`), recovered directly from the pooled ciphertext by `derive_key.py` via exhaustive scoring over all 25 shifts and 26 reversed slides on `en-modern` order-4 LM (`shift_+25` scores `-2.2126` vs runner-up `revslide_23` `-6.8154`).

## Slips of the print

Twenty holes across six notices (`slips.tsv`), all typical Victorian typesetting confusions (`c`/`e`, `f`/`i`/`t`, `i`/`j`) plus two faded ink spots on 4 December 1889:
- **20 Jun:** `Vuufsmy` (`y` for `z` -> *Utterl[y]*).
- **24 Jun:** `beestttfe` (`t` for `f` -> *addr[e]ssed*).
- **28 Jun:** `qpttjemf` (`e` for `c` -> *possi[b]le*).
- **9 Jul:** `cfutfo` (*bet[wee]n*), `dbuipmid` (*cathol[i]c*), `civsdi` (*[c]hurch*), `uimm` (*t[i]ll*), `Ufmihsbqi` (*Tel[e]graph*), `jnqpttjemf` (*impossi[b]le*), `efgpsf` (*[b]efore*), `uvttebz` (*tu[e]sday*, `t` for `f` on Tuesday 9 July morning).
- **13 Jul:** `mfuuf` (*lette[r]*, dropped final `s`); `gvsufs` (*furt[h]er*, omitted `i`).
- **4 Dec:** `sfdfjwie` (*receiv[e]d*), `ni` (*m[e]*), `?t` (*[at]*), `podt` (*onc[e]*), `b?e` (*a[n]d*), `utmm` (*t[e]ll*), `bst` (*ar[e]*).

## Transcription doubts

- `beestttfe` (1889-06-24, line 5, *addr[e]ssed*) - read: `beestttfe`; checked: image (4x zoom), blind second transcription, decode. Three consecutive `t` sorts are visibly set before `fe` (`t` for `f` = plain `e`), kept verbatim as a print slip.
- `qpttjemf` (1889-06-28, line 3, *possi[b]le*) and `jnqpttjemf` (1889-07-09, line 3, *impossi[b]le*) - read: `e` in both; checked: image (4x zoom), blind second transcription, decode. Closed horizontal crossbar of `e` is visible in both (`{e, c}` checked), confirming the compositor set `e` for `c`.
- `ni ?t podt, b?e utmm nf zpv bst` (1889-12-04, line 2, *m[e] [at] onc[e], a[n]d t[e]ll me you ar[e]*) - read: `ni ?t podt, b?e utmm nf zpv bst`; checked: image (5x zoom), blind second transcription, decode. Line 2 suffers from both worn `f` sorts losing their top hooks (appearing as `i` in `ni` and `t` in `podt`, `utmm`, `bst`) and two washed-out ink patches (`?t` and `b?e`). Unreadable ink positions are marked `?` in `transcription_1889-12-04.txt` and recorded as `?\t?` in `validation.tsv` (omitted from the LM score by `docs/_validate.py`).
- `—26.` (clear signature across all seven notices) - read: `—26.`; checked: image (2x and 4x zoom), blind second transcription, decode (clear-text signature outside key). On 4 June and 4 December the `6` loop is slightly filled (`{6, 8}` checked), settled as `26.` by the crisp prints of 20 June, 24 June, 28 June, 9 July, and 13 July.

## Remaining gaps

- Eighteen single- or two-letter compositor/author slips listed in `slips.tsv` - blocker: needs-physical-access. The original handwritten advertisement copy submitted to *The Standard* does not survive.
- Two faded/washed-out ink spots on line 2 of 4 December 1889 (`?t` and `b?e`) - blocker: illegible. A higher-contrast scan or physical inspection of the British Library copy of *The Standard* for 4 December 1889 p. 1 would verify the faded glyphs.

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (1887–1892) for `xsjuf`, `mfuufs`, `zpv`, and `tibmm`; all seven `14.`/`26.` notices returned are included here.
- [x] clear-pages: checked the surrounding personal-column notices on p. 1, col. 2 of each issue; none connect to `14.`/`26.`.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription of all seven notices plus 4x–5x zooms.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Standard* 1889, `Vuufsmy`, `Xifo zpv dpnf`, and `impossible to bolt` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URLs (`424256250`, `409687905`, `409688321`, `409688735`, `409690111`, `409691111`, `409717262`), native full-page dimensions, and SHA-256 checksums of the locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1889 newspaper text is out of copyright; no licensed scan images are committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 25 shifts and 26 reversed slides on `en-modern` order-4 LM, uniquely recovering `shift_+25` (`-2.2126` vs `-6.8154`), and reproduces `key.tsv`.
- `decode.py --check`: reproduces all seven `decryption_*.txt` files and `validation.tsv` and confirms 205 of 225 cipher words (91.1%) and 998 of 1,023 positional letters (97.6%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.21261` vs null mean `-7.52702`, sd `0.55538`, `z = 9.57`, `p = 0.0002`).
- `docs/_replay.py standard1889fourteen --check`: reproduces with 0 unmarked differences (205/225 words, 1,001/1,018 units exact; 2 open codes on 4 December).
- `docs/_validate.py standard1889fourteen`: verdict `pass` on `en-modern` (1,018 read tokens, 2 unread, 23 types, random keys `z = 9.5`, shuffled refit `z = 35.8`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scans yet.

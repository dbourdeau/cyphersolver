# Seven Atbash personal notices headed SDOF from Johnnie in The Standard (London), June 1890–June 1891 (`standard1890sdof`)

Status: read in part (29 Dec 2026). Seven connected Saturday notices, 204 cipher words, 932 cipher letters (24 distinct letters). From the native scans alone, 185 of 204 cipher words (90.7%) and 912 of 932 cipher units (97.9%) match the recovered Atbash key verbatim; four of the seven notices individually meet the read bar (26 July 1890: 30/31 = 96.8%, 16 August 1890: 22/23 = 95.7%, 1 November 1890: 30/31 = 96.8%, and 7 March 1891: 33/33 = 100.0%). Every remaining difference is a single- or two-letter compositor or author slip (including three classic Atbash midpoint `m`/`n` oversights). Key state: recovered from the ciphertext alone. No earlier reading was found; we welcome corrections if an earlier reading is known.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notices

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | State | Read before us |
|---|---|---|---:|---:|---:|---|---|
| Saturday 14 June 1890 | p. 1, col. 2 (`SDOF.—`) | Roman, 3 lines | 26 | 22 (84.6%) | 4 | read in part | no |
| Saturday 26 July 1890 | p. 1, col. 2 (`SDOF.—`) | Roman, 4 lines | 31 | 30 (96.8%) | 1 | read | no |
| Saturday 16 August 1890 | p. 1, col. 2 (`SDOF.—`) | Roman, 4 lines (mixed clear) | 23 | 22 (95.7%) | 1 | read | no |
| Saturday 1 November 1890 | p. 1, col. 2 (`SDOF.—`) | Roman, 4 lines | 31 | 30 (96.8%) | 1 | read | no |
| Saturday 29 November 1890 | p. 1, col. 2 (`SDOF.—`) | Roman, 4 lines | 31 | 26 (83.9%) | 5 | read in part | no |
| Saturday 7 March 1891 | p. 1, col. 2 (`SDOF.—`) | Roman, 4 lines | 33 | 33 (100.0%) | 0 | read | no |
| Saturday 20 June 1891 | p. 1, col. 2 (`SDOF.—`) | Roman, 4 lines | 29 | 22 (75.9%) | 7 | read in part | no |
| **Total** | | | **204** | **185 (90.7%)** | **19** | **read in part** | |

## How the cipher works

All seven notices use **Atbash** (the reversed 26-letter alphabet: `a <-> z`, `b <-> y`, `c <-> x`, ..., `m <-> n`, `key.tsv`). Word division, capitalization, and punctuation are kept. The recurring heading `SDOF.—`, dates and clock times (`10`, `14th`, `9.40`, `16th`), the pronoun `I` on 1 November 1890, and four short English phrases on 16 August 1890 (`put yours same place`, `me`, `will put`, `when`) stand in clear text.

A worked opening line (7 March 1891, letter by letter, Atbash):

    K f g   o v g g v i   f m w v i   h v z g   o z h g   d v v p
    P u t   l e t t e r   u n d e r   s e a t   l a s t   w e e k

"Put letter under seat last week..."

## What was happening

- **The paper.** *The Standard* (London), page 1, column 2 (personal column), across seven Saturday issues from 14 June 1890 to 20 June 1891.
- **The narrative** (`reading_*.md`):
  - **14 June 1890:** "In old cupboard will find tw[o] letters tell miserable Johnnie all he has asked or cannot keep fro[m] see[i]ng you has your unhapp[y] Johnnie been true."
  - **26 July 1890:** "Tonight . will . nail . letter . underneath . to . seat . su[mm]er . house . down . by . Y . let . me . know . youve . seen . this . with match . at . M window 10 or soon after light . back . in . Answer goodnight."
  - **16 August 1890:** "See. standard 14th Find letter seat put yours same place will come get it wednes[d]ay look M window 9.40 give me something of yours will put letter when take yours Dont shun Johnnie."
  - **1 November 1890:** "You are not true now youre happy I can go to hell For what you care remember I am not dead do you inten[d] answering what I asked in last letter your miserable.—JOHNNIE."
  - **29 November 1890:** "Cannot believe youre true wouldn[t] look at me last satur[d]ay in london shall expect long letter before christmas and tell your loving [J]ohnnie truthf[u]lly try put letter before 16th March standard satur[d]ays."
  - **7 March 1891:** "Put letter under seat last week what time and days do. you. to go Harcourts do let me see you nobody shall see me write soon to your loving and Faithful. Johnnie. saturdays."
  - **20 June 1891:** "My own darling second unhappy very near mother cannot live [b]ut few days a[m] misera[b]le do write s[o]on to me my own darling le[t]ters [r]eceived safely standar[d] saturdays.—JOHNNIE."
- **Context.** A dramatic year-long Victorian secret correspondence placed exclusively in Saturday editions of *The Standard* ("Standard Saturdays"), using dead-drops in an old cupboard and nailed under a summer-house seat, match-light signals at a window at 9:40 or 10:00, and references to a London encounter and visits to Harcourt's.

## The key

One 26-letter Atbash involution (`a <-> z`, `key.tsv`), recovered directly from the pooled ciphertext by `derive_key.py` via exhaustive scoring over all 25 Caesar shifts and 26 reversed slides on `en-modern` order-4 LM (`atbash` scores `-2.3155` vs runner-up `revslide_3` `-7.2613`).

## Slips of the print

Nineteen single- or double-character slips across six notices (`slips.tsv`):
- **Three Atbash midpoint `m`/`n` oversights** (sender left `m` unswapped instead of writing `n`): `uilm` (*fro[m]*, 14 Jun 1890), `hfmmvi` (*su[mm]er*, 26 Jul 1890), and `zm` (*a[m]*, 20 Jun 1891).
- **Repeated handwritten `u`/`w` confusion (`u` set for `w` = plain `d`):** `dvwmvhuzb` (*wednes[d]ay*, 16 Aug 1890), `rmgvmu` (*inten[d]*, 1 Nov 1890), `hzgfiuzb` (*satur[d]ay*, 29 Nov 1890), `hzgfiuzbh` (*satur[d]ays*, 29 Nov 1890).
- **Other single-letter compositor or author slips:** `gdo` (*tw[o]*), `hvvimt` (*see[i]ng*), `fmszkkl` (*unhapp[y]*) on 14 Jun 1890; `dlfowmt` (*wouldn[t]*), `Olsmmrv` (*[J]ohnnie*), `gifgsutoob` (*truthf[u]lly*) on 29 Nov 1890; `bfg` (*[b]ut*), `nrhvizbov` (*misera[b]le*), `hilm` (*s[o]on*), `ovvgvih` (*le[t]ters*), `fvxvrevw` (*[r]eceived*), `hgzmwzid` (*standar[d]*) on 20 Jun 1891.

## Transcription doubts

- `hvvimt` and `fmszkkl` (1890-06-14, line 3, *see[i]ng*, *unhapp[y]*) - read: `hvvimt`, `fmszkkl`; checked: image (2.8x zoom), blind second transcription, decode. Char 4 of `hvvimt` carries an `i` dot (`{i, r}` checked) and final char of `fmszkkl` is an unbowled vertical `l` (`{l, b}` checked), both preserved verbatim as print slips.
- `blfih` (1890-08-16, lines 3 and 4, *yours*) - read: `blfih`; checked: image (2.8x zoom), blind second transcription, decode. Both occurrences use a tight `fi` ligature (confirming exact *yours*).
- `Olsmmrv` and `gifgsutoob` (1890-11-29, line 3, *[J]ohnnie*, *truthf[u]lly*) - read: `Olsmmrv`, `gifgsutoob`; checked: image (2.6x zoom), blind second transcription, decode. Initial `O` lacks the tail of `Q`, and char 7 of `gifgsutoob` is shorter than `f` with a crossbar (`{t, f}` checked), both preserved verbatim as print slips.
- `hilm`, `fvxvrevw`, `nrhvizbov`, and `hgzmwzid` (1891-06-20, lines 2–4, *s[o]on*, *[r]eceived*, *misera[b]le*, *standar[d]*) - read: hilm, fvxvrevw, nrhvizbov, hgzmwzid; checked: image (2.6x zoom), blind second transcription, decode. Every slip letter is distinctly set in type (`i` with dot in `hilm`, `f` with top hook and crossbar in `fvxvrevw`, `b` with ascender in `nrhvizbov`, `d` with ascender in `hgzmwzid`).

## Remaining gaps

- Nineteen print or author slips listed in `slips.tsv` - blocker: needs-physical-access. The original handwritten advertisement copy submitted to *The Standard* does not survive.

## Escalation

- [x] siblings: searched Newspapers.com *The Standard* (1888–1894) for `ovggvi`, `dirgv`, `droo`, and `qlsmmrv`; all seven `SDOF` / `Johnnie` notices returned are included here.
- [x] clear-pages: checked the surrounding personal-column notices on p. 1, col. 2 of all seven issues; none share the `SDOF` heading or Atbash key.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription of all seven notices plus 2.6x–2.8x zooms.

## Prior art

Not compared: Jean Palmer (Tony Gaffney), *The Agony Column Codes & Ciphers* (2005), a printed book with over a thousand Victorian newspaper cipher notices, many of them solved. It may hold this one, so no claim to be first is made.

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for *The Standard* 1890, `SDOF`, `Qlsmmrv`, and `Xznmlg` returned no prior reading. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URLs (`409608042`, `1008277606`, `1008278599`, `409641934`, `409649658`, `409748211`, `409757709`), native full-page dimensions, and SHA-256 checksums of the locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1890–1891 newspaper text is out of copyright; no licensed scan images are committed to this repository). Transcriptions, scripts, and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: exhaustively scores all 25 shifts and 26 reversed slides on `en-modern` order-4 LM, uniquely recovering `atbash` (`-2.3155` vs `-7.2613`), and reproduces `key.tsv`.
- `decode.py --check`: reproduces all seven `decryption_*.txt` files and `validation.tsv` and confirms 185 of 204 cipher words (90.7%) and 912 of 932 positional letters (97.9%) exact.
- `control.py`: 5,000-trial random-key control on `en-modern` order-4 LM (`obs -2.31554` vs null mean `-7.70106`, sd `0.51091`, `z = 10.54`, `p = 0.0002`).
- `docs/_replay.py standard1890sdof --check`: reproduces with 0 unmarked differences (185/204 words, 912/932 units exact).
- `docs/_validate.py standard1890sdof`: verdict `pass` on `en-modern` (932 tokens, 24 types, random keys `z = 10.4`, shuffled refit `z = 23.5`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, and verification. No person has compared the letters with the scans yet.

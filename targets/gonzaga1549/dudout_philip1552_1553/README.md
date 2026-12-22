# Philip to Ferrante Gonzaga, 6 Oct 1552 and 14 Mar 1553 (catalogue 1561): full sign transcriptions, tested on the Spanish sheets of the time

Status: **decoded, not read** (Brice Dudout with Claude Opus 5.6, 22 Dec 2026). The text of both letters was already known from the Spanish sheets that Andrew Beling identified and transcribed. This is a transcription and a test of WAINUT's key, not a break.

Biblioteca Estense Universitaria, Modena, Autografoteca Campori, Lettera F, Felipe II, sfasc. I. Images CC BY-NC-SA; none is copied here.

| | 6 Oct 1552 (Monzón) | 14 Mar 1553 (Madrid) |
|---|---|---|
| Cipher | cc. 32r, 32v, 34r, 36 lines | cc. 35r, 35v, 40r, 40v, 64 lines |
| Clear sheet of the time | c. 33r-v (`../beling_october1552/consensus.txt`) | cc. 37r-38r (`../beling_march1553/spanish_enclosure.txt`) |
| Images used | native tiles | whole pages at 1900 px, enlarged |
| Signs, cancelled ones left out | 773 (85 types with a value) | 1,345 (91 types with a value) |
| **Score, WAINUT's key unchanged** | **0.898** of 590 letters (cc. 32v end and 34r) | **0.926** of 2,171 letters (all) |
| Best control, permuted keys | 0.321 (2,000 keys) | 0.312 (500 keys) |
| Bar fixed before transcribing | 0.85, and 0.30 above the best control | the same |
| Words in the reading / marked | 303 / 29 | 548 / 41 |

Score: each cipher run, decoded, is fitted whole inside the clear text with free ends; 1 - edit distance / decoded letters. One run of each measure. In both cases the clear sheet was opened only after the sign file was hashed.

6 Oct 1552, the other runs (no bar was set): A 0.816, B 0.749, C 0.921, D 0.455. The published clear text has gaps "[...]" in A and B, which cost letters. D (*por que dar desenbaracado para lo que se podria ofrescer*, c. 32v) is not on the clear sheet at all, so its low score is expected. All runs together: 0.860.
14 Mar 1553 by run: A 0.950, B 0.924, C 0.908.

## What the sheets give for the key (proposed; `../wainut/key.tsv` is not edited)
Signs without a row in the key. O = 6 Oct 1552, M = 14 Mar 1553.

| sign (name here) | value | where |
|---|---|---|
| `u.` small u, one dot below | ya | O C13 E23 E25, M A03 B04 B21 B30 C36 C39. In O E24 (*coyuntura*) the dot stands beside the sign and the value is yu: perhaps another sign |
| `3u` tall 3 | u | O C13 E23 F27 F29 F32 F33 (*haura, ciudad, causas*) |
| `z+` crossed V, extra stroke | ze | O B05 F26, M A03 B03 B21 C36 C43 C48 |
| `z^` crossed V, one dot | za | M B24 *fortalezas* |
| `E:` | hi | O C16 F30, M B03 |
| `q+` | cre | M B09 B12 B15 |
| `xr^`, `xr+`, `xr:` | fra, fre, fri | M B09; O A03 D18; M C45. Same base as the key's `fo` = fro |
| `d7` | bu | M A12 B03 B13 B32; perhaps the key's `D` |
| `o7` | bo | M A14 *boluer* |
| `7+` | be | O F34 *saber* |
| `jo3` | jo | O A02 *mejor*; perhaps the key's `co` |
| `Js` | tru | M B07 *instrucion* |
| `yss` | vue | M B11 *vuestra* |
| `L.` | pe | M C36 *pedis* |
| `4x` | f | O E20 *Florencia* |
| `h:` | xi or xa | M B16 *dexar* |
| `yN` | ñ | M C35 (twice), C38, C46 |
| `ceet` | reyno | M A09 B18 C43 (plural with s) |
| `saa` | Duque | O E20 F26 |
| `lim` | Principe Doria | O E20 |
| `tac` | Principe | O F30 |
| `dis` | armada | O B05 |
| `vela` | Roma | O E23; the key has it as doubtful, the sheet has *Roma* |
| `th` | ge | O A02: the cipher then has "la ge que" for *la gente que*. It is probably the key's `o+`, badly named by the reader |

## Limits
- **One AI reader of the cipher for each letter, no second blind reading here.** The sign-by-sign check on hand-taken screenshots made for 18 Mar 1549 was not made for these two letters. No word is called sure. The marked words are listed as {word} in the reading files.
- The reader had seen the NOTES, which quote a few words of both letters.
- The sense was in view while signs were being named, so look-alikes (`on` fo / `n-o` al; low dots as value or as cancellation) were sometimes chosen by the sense. The sign files say where.
- 14 Mar 1553 is not a virgin test: WAINUT made a rough pass (`../wainut/`), Andrew Beling fitted sign labels on it (`../beling_march1553/`), and closed PR #1012 (Brice Dudout) has a double-blind transcription in other sign names, 176 edits on 865 letters under its own measure. None of those transcriptions or decodes was opened for this one. The two measures are not directly comparable. The comparison sign by sign with #1012 is not done.
- 14 Mar 1553 was read at 1900 px, not from native tiles; dots are the weak point. A12 has *mi* where the sheet has *ma(nera)*, A14 *n* where it has *(Anto)nio*.
- The March controls are 500, not 2,000, for run time; this was fixed in the protocol.
- `measure.py` expands the abbreviations of the two clear texts (Mag^t., Embax^or.) and drops their editorial marks.
- Hashes and times in the freeze files are our own record, not an outside timestamp. No person has checked the transcriptions.

## Replay
    cd oct1552
    cp ../../wainut/key.tsv key_wainut_frozen.tsv
    cp ../../beling_october1552/consensus.txt clear_c33_beling_consensus.txt
    python3 -B measure.py
    cd ../mar1553
    cp ../../wainut/key.tsv key_wainut_frozen.tsv
    cp ../../beling_march1553/spanish_enclosure.txt clear_c37-38_beling.txt
    python3 -B measure.py

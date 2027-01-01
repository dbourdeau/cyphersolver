# Two Federal army telegrams in a four-row cipher table, 1913 (catalogue 1468)

Two telegrams from the papers of General Guillermo Rubio Navarrete, both listed as unread in [rubio1913](../rubio1913/NOTES.md) ("a two-figure code (DLXXIII.1.30.5-49, 1.30.27-49)"), are read here with keys recovered from the cipher groups alone.

- **José Posada, forms (2) and (3), 1913 (after the fall of Torreón, 1 Oct 1913; inferred).** Torreón must be retaken at all costs; General Trucy "is not capable of leading troops to victory"; Posada asks that the command go to General Casso López, who is unassigned, with freedom of action, and promises an easier cipher by post the next day.
- **Rubio Navarrete to the President of the Republic, Lampazos, 8 August 1913.** He asks leave to come to Mexico City to confer with the President, "for the good of the service".

Status: **read** (short-text floor). Cipher words, sure words only: Posada 12 of 14, 8 August 13 of 15 (25 of 29 in all). Each text has fewer than 40 cipher words and two holes.

## Documents

[Centro de Estudios de Historia de México, Fundación Carlos Slim](https://www.cehm.org.mx/), Fondo DLXXIII (*Manuscritos del General Guillermo Rubio Navarrete*). Images: CEHM public viewer; all rights reserved; no image is copied here.

| CEHM record | Scan | Spanish | English | Sure cipher words |
|---|---|---|---|---|
| DLXXIII.1.30.5-49 (Posada), forms (2), (3) | [form (2)](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/1/30/5-49/DLXXIII.1.30.5-49.0001.jpg), [form (3)](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/1/30/5-49/DLXXIII.1.30.5-49.0002.jpg) | [Reading](posada-reading.txt) | [Translation](posada-translation.txt) | 12 of 14 |
| [DLXXIII.1.30.27-49](https://www.cehm.org.mx/Buscador/FichaBasica/137870?Tipo=A) (8 Aug 1913) | [form](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/1/30/27-49/DLXXIII.1.30.27-49.0001.jpg) | [Reading](agosto-reading.txt) | [Translation](agosto-translation.txt) | 13 of 15 |

The transcriptions keep the clear text in {braces} between the cipher groups, as on the forms. In the readings ⟦ ⟧ encloses what was in cipher; accents, word division and punctuation are editorial; square brackets mark supplies.

## System and key

**Four rows of 26.** The groups 01-26, 27-52, 53-78 and 79-104 (100-104 written 00-04) form four rows. Each row holds the alphabet a-z once, cyclically, from its own starting group. A key is four starting points.

| Telegram | row 1 a = | row 2 a = | row 3 a = | row 4 a = | groups that fit |
|---|---|---|---|---|---|
| Posada | 16 | 38 | 56 | 00 | 44 of 44 |
| 8 August 1913 | 10 | 44 | 54 | 86 | 29 of 29 |

The same build appears in the 1918 Clave Atoyac ([atoyac1918](../atoyac1918/NOTES.md): row 1 a = 18, extra signs 34 = a, 38 = e, 48 = o, which is row 2 from 34).

**Key recovered from ciphertext-only.** Gemini first read both texts from the clear words around the groups. That is crib work and could fit anything; the evidence is what came after:

1. All 73 group values of the two keys fall on the four-row structure above. Context guessing produces scattered values, not this.
2. [recover.py](recover.py) scores every four-row key (26^4 = 456,976) with the repository's *es-modern* four-letter model, on the cipher groups only and never across clear text. **Posada:** one maximum, equal to the table, 22.4 (log10) above the next key. **8 August:** one maximum that fixes rows 1-3 as in the table. Row 4 has only two groups (89, 99, the last two letters); the cipher prefers *comuc*, the sense gives *con Ud.* (the table ranks 6th). Both words are counted as holes.
3. Control: the groups of each text shuffled 20 times (stretch lengths kept) and searched the same way give best keys at -4.82 ± 0.30 (Posada) and -4.93 ± 0.33 (8 August) per window, against -2.44 and -2.07 for the real texts: z = 7.9 and 8.7, above every shuffled maximum. The generic [docs/_validate.py](../../docs/_validate.py) test, which lets any two of the 73 types swap values, is **underdetermined** on 156 tokens (recorded in profile.json); the structure is what decides.
4. The names that come out, Trucy and Casso López, are Federal generals of the 1913 Torreón campaign; neither was used to choose the key.

`docs/_replay.py` reports 15 groups "read with more than one value": these are the same two-figure numbers in the two telegrams, which use different keys.

## Transcription doubts

Blind sheet HU (16 Dec 2026): five doubtful figures and one control, crops only, no expected answers shown. The expected answers were written and stored with their SHA-256 (5c09401127f568ff1cd1637ef9b957a462115d7dd9549832a9e7394d6f736a98) before the sheet went out. Reader 1 (the contributor).

- 41 (Posada, form (2), line 10, group 3) - read: 41; checked: image, decode, blind reader (41); 41 is d, giving *Casso Dopez*. The ink is clear, so it is a sender's slip; the reading keeps the figure and marks [L]ópez as a hole.
- 25 (Posada, form (3), line 4, group 1) - read: 25; checked: image, decode, blind reader (25, "or possibly 75"; ink blot); 25 = j gives *dejársele*, 75 = t would give *detársele*. Kept 25; the word is counted as read.
- 01 (8 August, line 3, group 6) - read: 01; checked: image, decode, blind reader (07); the writer crosses his 7 (*47*, and 07 = x in *México*, line 6) and gives his 1 a hooked uncrossed stroke (01 in lines 4, 6, 7 and 8). Ambiguous 01/07 at native resolution; read as 01 by the sense (*servicio*), counted as a one-sign slip. Not an emendation.
- 99, 89 (8 August, line 8, groups 6 and 8) - read: 99, 89; checked: image, decode, blind reader (99, 89); with the row-4 start set by the sense they decode to n and d (*con Ud.*). Their values rest on the sense (row 4); holes.
- 31 (Posada, form (2), line 5, group 1) - read: 31; checked: image, decode; the first figure is written over another stroke. 31 = t (*Trucy*); 21 would be f. The second AI copy of 1 January 2027 also has 31.
- [struck] (Posada, form (2), line 9) - read: not read (struck-out clear word after *General*); checked: image, decode (outside the cipher, so no decode applies); illegible under the strike.

## Remaining gaps

- Posada, form (1) - blocker: needs-physical-access. Date, addressee and opening are on the missing first form; the first cipher word is the end of a name, [?Té]llez (General Joaquín Téllez commanded in the Northeast; not checked). Not in DLXXIII 1.30.1-49 to 1.30.7-49 (Gemini's search, 16 Dec 2026).
- Posada, Casso [L]ópez - the figure is a clear 41 (d), a sender's slip; counted as a hole (the profile lists it under "illegible" because the schema has no blocker for a slip).
- 8 August, *con Ud.* - blocker: too-short. Two groups cannot fix row 4.

## Escalation

- [x] siblings: DLXXIII 1.30.1-49 to 1.30.7-49 checked; all clear text except 1.30.5-49. No other telegram in either table found in the fondo; 1.29.12-30 uses the syllabary of [tellez1913](../tellez1913/NOTES.md).
- [x] clear-pages: neither form carries a decipherment.
- [x] known-keys: the Posada table fails on 8 August (04-14-25-10-01 gives *oyjul*); Clave 109 ([rubio1913](../rubio1913/key.tsv)) and the Atoyac table do not fit either text.
- [x] print: see [PRIOR_ART.md](PRIOR_ART.md); no clear text located.
- [x] key-rebuild: exhaustive over the structure (recover.py).

Not in this PR: the 19 July 1913 draft DLXXIII.1.30.17-49 (pencil decipherment over the groups) is the key source of Andrew Beling's tellez1913 and is left to that target. One gloss value it carries, 191 = *coronel* (form 2, line 1), is not in `tellez1913/candidate15.tsv`; noted for that target, not changed here.

## Reproduction and credit

```sh
python targets/rubionavarrete1913/recover.py
python targets/rubionavarrete1913/replay.py
python docs/_replay.py rubionavarrete1913 --check
python docs/_check_reading.py rubionavarrete1913
python docs/_check_profile.py rubionavarrete1913
python docs/_validate.py rubionavarrete1913
```

William Williams, with Google Gemini (transcription, first decryptions from context, archive search) and Anthropic Claude (image check, four-row structure, exhaustive search and controls, write-up). AI agents did the cryptanalysis; the contributor read the doubtful figures blind. `_check_reading.py` gives *marginal* on the 8 August reading (2 of 4 sentences): its three short clear lines (place, date, signature) count as sentences.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review the replay gave the figures below; the scans were not opened.)

Performed an independent blind verification directly from all three CEHM-Carso native scans:
- `DLXXIII.1.30.5-49.0001.jpg` (`1560×2129`, SHA-256 `e86040bd2fbc693b0c6032ee89df9dd5c8405b1a2852bbec2635ff453bb2f23a`)
- `DLXXIII.1.30.5-49.0002.jpg` (`1539×2115`, SHA-256 `b7d3c72066228eea4c84a7aa96885c5cd0cf55955fd9326625a10335876e502a`)
- `DLXXIII.1.30.27-49.0001.jpg` (`1544×2108`, SHA-256 `9b82289330e7d6ee0b5389d8e0d5cc302432848edcc39d04cdd386effbe57378`)

Generated body crops and contrast-enhanced pencil views, froze `blind_transcription.txt` before opening any repository transcription, key, or reading file, and left all existing contributor files untouched.

- **Cipher transcription (`155/156` primary exact; `156/156` within blind alternatives):**
  - **`posada` (`5-49`, 2 pages):** **`90/90` exact match** (`0` discrepancies). Confirmed `41` (`d`, sender's slip in `Casso [L]ópez`) is crystal clear; `25` (`j`, `dejársele`) has an ink blot over the `2`; the clear word after `General` on form (2) line 9 is heavily struck out; minor note: form (2) line 1's pre-printed `Sr.` is not struck out on the scan (unlike `posada-transcription.txt`'s `{[struck: Sr.]}`).
  - **`agosto` (`27-49`, 1 page):** **`65/66` primary exact (`66/66` within blind alternatives)**. The sole primary difference was `L6.7` (`07` in `México` vs. blind `01[07]`).
- **3× contrast-enhanced zoom check of `01` vs. `07` in `agosto`:** Confirmed the scribe's clear distinction: `07` (`L6.7`, `México`) and `47` (`L5.6`) carry a horizontal **crossbar**, whereas `01` at `L2.5` (`para`), `L3.6` (`servicio`), and `L6.3` (`sirva`) has **no crossbar** (hooked when written continuously out of `0`). Thus `L3.6` is confirmed `01` and `L6.7` is confirmed `07`.
- **Four-row key formula check:** Verified programmatically that all `44/44` entries in `posada-key.tsv` (`16, 38, 56, 00`) and all `29/29` entries in `agosto-key.tsv` (`10, 44, 54, 86`) follow the cyclic four-row rule with **`0` mismatches** — with the precision note that `01–04` sit in **Row 1** (`01–26`), while `00` sits in Row 4 (`100`).
- **Replay re-runs (`python -B`):**
  - `targets/rubionavarrete1913/replay.py`: exit `0` — `posada 90 groups, 12 of 14 cipher words, holes = 2 ['llez', '[L]ópez']`; `agosto 66 groups, 13 of 15 cipher words, holes = 2 ['con', 'Ud.']`; `25/29 sure`.
  - `docs/_replay.py rubionavarrete1913`: exit `0` — `29` words: `28` exact (`96.6%`), `1` marked, `0` unmarked; `156` units: `155` exact (`99.4%`), `1` marked, `0` unmarked; `result: reproduces (every difference marked)` (`replay.json` / `replay.tsv` restored after running).
- **Verdict:** **Independently verified.** Both scans, `155/156` exact (`156/156` incl. blind alternatives), the `01` vs. crossed-`07` palaeographic distinction, all `73/73` four-row key entries, and both replay checks confirm the readings cleanly.

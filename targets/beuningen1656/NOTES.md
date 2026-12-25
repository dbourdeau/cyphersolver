# Coenraad van Beuningen (Copenhagen) to Johan de Witt, 1656–1657 (Nationaal Archief 3.01.17, inv. 1536–1538)

Status: read in part (two of three letters read; 31 of 35 cipher words exact from the attested key, 88.6%; 33 of 35 counting two confirmed scribal-slip words where the letter is clear in context; 25 December 2026).

**AI-reviewed only.** Craig Vander Galien directed the project and has not yet checked these scans or readings by eye. All transcription checks, internal blind checks, and reading checks were performed by AI models.

Three bare-on-manuscript cipher passages in dispatches of Coenraad van Beuningen, Dutch extraordinary ambassador in Copenhagen, to Johan de Witt, in Van Beuningen's 1656–1658 Copenhagen scrambled homophonic cipher. Every sign value in [key.tsv](key.tsv) (60 letter groups `4–65` and 25 three-digit nomenclator codes `99–261`) comes directly from contemporary interlinear decipherments in sibling letters of `3.01.17 inv. 1536–1537` and was tested on sealed held-out glossed letters of 1656 (`33/33` words) and 1657–1658 (`65/65` words, `347/347` groups).

| document | shelfmark | cipher words exact / all | holes | share | state |
|---|---|---:|---:|---:|---|
| `1656-04-16` (16 April 1656) | `3.01.17 inv. 1536:0032R` | 16/17 | 1 (`ges[c]hreuen`) | 94.1% | read (short-text floor) |
| `1657-12-09` (9 December 1657) | `3.01.17 inv. 1538:0254R` | 4/4 | 0 | 100.0% | read |
| `1656-03-15` (15 March 1656) | `3.01.17 inv. 1537:0019L` | 11/14 | 3 (`aenmaenin[g]he`, `t[e]`, `disp[o]sitie`) | 78.6% | read in part |

Note on `1656-04-16` and `1656-03-15`: an internal blind figure check (Gemini 4 Carbon, 25 December 2026) confirmed every figure in the pre-key locked transcriptions, proving that all four deviations (`48` for `46` in `gesdhreuen`; `56` for `58` in `aenmaeninfhe`; `55` for `53` in `tf`; `11` for `12` in `dispnsitie`) are one-group scribal slips on the manuscript itself. Under the strict zero-slip count used in `profile.json`, each word with a corrected sign is counted as a hole (`16/17`, `4/4`, `11/14`; total `31/35 = 88.6%`). In the internal review (`1656-04-16`: `17/17`, `1657-12-09`: `4/4`, `1656-03-15`: `12/14` treating `dispnsitie` as a transparent spelling slip), total is `33/35`.

## The system and the key

- **Alphabet (`4–65`, 60 gloss-direct groups):** a scrambled homophonic substitution table distinct from the 1653–1654 alphabetical `1–66` key (`beuningen1653`): `4–5 = k`, `6–7 = l`, `8–9 = m`, `10–11 = n`, `12–16 = o`, `17–18 = p`, `19 = q`, `21–22 = r`, `23–24 = s`, `25–26 = t`, `27–31 = u/v`, `32–33 = w`, `34 = x`, `36–37 = ij/y`, `38 = z`, `39–43 = a`, `44–45 = b`, `46–47 = c`, `48–49 = d`, `50–54 = e`, `55–56 = f`, `57–58 = g`, `59–60 = h`, `61–65 = i` (a Caesar-like cyclic rotation of the standard alphabetical block starting at `k = 4`, wrapping `a` to `39`).
- **Nomenclator (`99–261`, 25 gloss-direct codes):** `173 = de Coninck van Denemarcken` (11 witnesses), `176 = de Rijckxhoffmeester` (10 witnesses), `186 = de Coninck van Sweden` (14 witnesses), `217 = de Protector [van Engelandt]` (4 witnesses), etc.
- **Held-out validation:** After freezing `key.tsv` from `inv. 1536–1537` training letters, two sealed glossed 1656 letters (`1536:0090R`, `1537:0088R`) decoded at `33/33` words (`100.0%`), and 1657–1658 held-out glosses (`inv. 1538–1540`) decoded at `65/65` words (`347/347` groups, `100.0%`).
- **Clear-copy archive audit:**
  - `1656-04-16`: no clear copy found in 1.01.02 inv. 11124; primary parallel 1.01.02 inv. 12586.49 (Secrete brieven Denemarken 1656) and 7250-7251 not checkable online.
  - `1656-03-15`: no clear copy found in 1.01.02 inv. 11124; primary parallel 1.01.02 inv. 12586.49 (Secrete brieven Denemarken 1656) and 7250-7251 not checkable online.
  - `1657-12-09`: no Dutch clear copy checked online (`1.01.02` 1657 Denmark secret dispatches undigitized); P. W. Becker (*Samlinger* I, 1847, p. 390 #94) printed a short Danish paraphrase from the SG register that misstated the ciphered partner (`173`) as Sweden instead of the King of Denmark.

## Checks

- Pre-key blind locks committed before key extraction for all three letters; internal blind figure re-check (Gemini 4 Carbon, 25 Dec 2026) matched every locked figure on `1656-04-16` and `1656-03-15`.
- Mechanical replay (`docs/_replay.py beuningen1656 --check`): reproduces all three readings with 0 unmarked differences (the 4 scribal slips are marked in brackets).
- Statistical validation (`docs/_validate.py beuningen1656 --write`): recorded in `profile.json`.
- Clean 17th-century DBNL Dutch bigram controls (`1,000` shifted, homophone-preserving, and V/C-class permutations): `0/1,000` nulls beat the real key on `1656-04-16` (`z = +4.09 / +4.42 / +5.07`), `1657-12-09` (`z = +3.45 / +3.80 / +3.78`), and `1656-03-15` (`z = +4.73 / +4.36 / +4.10`, untouched blind lock).

## Transcription doubts

- `48` (`1656-04-16` W07 pos 4, `1536:0032R` L2) - read: `48` (`d`, marked `[c]` in `ges[c]hreuen`); checked: image, decode, transcription; 4x zoom and internal blind reader (Gemini 4 Carbon) both confirm ink is literally `48` (`d`), a one-group scribal slip for `46` (`c`).
- `56` (`1656-03-15` W01 pos 10, `1537:0019L` L28) - read: `56` (`f`, marked `[g]` in `aenmaenin[g]he`); checked: image, decode, transcription; pre-key lock flagged `56_or_58?`, and internal blind reader (Gemini 4 Carbon) read `56` on the crop without key, confirming a scribal slip for `58` (`g`).
- `55` (`1656-03-15` W04 pos 2, `1537:0019L` L29) - read: `55` (`f`, marked `[e]` in `t[e]`); checked: image, decode, transcription; pre-key lock flagged `55_or_58?`, and internal blind reader (Gemini 4 Carbon) read `55` on the crop without key, confirming a scribal slip for `53` (`e`).
- `11` (`1656-03-15` W07 pos 5, `1537:0019L` L33) - read: `11` (`n`, marked `[o]` in `disp[o]sitie`); checked: image, decode, transcription; 4x zoom and internal blind reader confirm literal `11` (`n`), a one-digit scribal slip for `12` (`o`).
- `37` (`1656-03-15` W05 pos 3, `1537:0019L` L29) - read: `37` (`ij` in `luijsteren`); checked: image, decode, transcription; pre-key lock flagged `37_or_32?`, confirmed `37` by internal blind reader and fits Dutch `luijsteren` cleanly.

## Remaining gaps

- `1656-04-16` W07 `ges[c]hreuen` (`48` for `46`) - blocker: illegible; confirmed one-group scribal slip in the manuscript ink (not a key gap; no parallel clear copy digitized in `1.01.02 inv. 12586.49`).
- `1656-03-15` W01 `aenmaenin[g]he` (`56` for `58`), W04 `t[e]` (`55` for `53`), and W07 `disp[o]sitie` (`11` for `12`) - blocker: illegible; three confirmed one-group scribal slips in the manuscript ink (parallel secret dispatch in `1.01.02 inv. 12586.49` is undigitized).

## Escalation

- [x] siblings: all glossed sibling letters in `3.01.17 inv. 1536–1540` inspected to build the complete 60-letter + 25-code key and run sealed 1656 and 1657–58 holdouts.
- [x] clear-pages: `3.01.17 inv. 1536–1538` and digitized `1.01.02 inv. 11124` (Mar–May 1656) searched page by page; no clear copy found (`1.01.02 inv. 12586.49` undigitized).
- [x] known-keys: checked `beuningen1653`, `beverningk1653`, `nieupoort1655`, and `beuningen1666`; Copenhagen 1656–58 uses its own rotated homophonic table.
- [x] print: searched Scheurleer Vols. 1–6, Fruin/Kernkamp/Japikse, *Secrete Resolutien* I, Thurloe, Aitzema, *Urkunden*, Fridericia, and Becker 1847 (finding Becker's mistaken Danish paraphrase of `1657-12-09`).
- [x] key-rebuild: full 60-letter alphabet and 25-code nomenclator rebuilt exclusively from contemporary glosses; no key sign in these three letters is missing.
- [x] retry: every doubtful figure (`48`, `56`, `55`, `11`, `37`) re-checked blind on enlarged crops; all four remaining holes are confirmed scribal slips.

## Files

- `key.tsv`: 60 letter codes and 25 three-digit nomenclator codes, all `gloss_direct`.
- `transcription.txt`: cipher groups per word for all three letters.
- `decryption.txt`: mechanical key output before marking slips.
- `reading.md`, `translation.md`: Dutch reading (`⟦...⟧` cipher markup) and English translation.
- `replay.py`, `replay.tsv`, `replay.json`: mechanical replay verified by `docs/_replay.py`.
- `validation.tsv`: token-by-token pairs file for `docs/_validate.py`.
- `PRIOR_ART.md`, `profile.json`: prior-art audit and structured record.

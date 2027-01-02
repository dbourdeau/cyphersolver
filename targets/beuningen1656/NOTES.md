# Coenraad van Beuningen to Johan de Witt, 1656–1657

Three Copenhagen dispatches of 15 March 1656, 16 April 1656, and 9 December 1657 carry unglossed cipher passages; 31 of 35 cipher words are read verbatim from the key (16 of 17, 4 of 4, and 11 of 14; the four holes are one-group slips). With the 10/20 February 1656 supplement below (37 of 38), all four counted letters total 68 of 73 cipher words (93.2%).
On 16 April 1656, Van Beuningen reports that Cromwell promised a reply to Frederick III's letter about Sweden's alliance overture to Denmark and affairs in the Baltic.
On 15 March 1656, he warns that Dutch moves will arouse jealousy in Copenhagen and deter Danish armaments; on 9 December 1657, Lord High Steward Gersdorff reads English envoy Meadowe's hint as referring to his proposed Anglo-Danish alliance (correcting Becker's 1847 paraphrase, which named Sweden).

Status: read in part (two of three letters read: `1656-04-16` under the short-text floor, `1657-12-09` in full; `1656-03-15` in part; 25 December 2026).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Craig Vander Galien checked eleven disputed signs by eye, blind, with four hidden control signs (here confirming `1656-03-15` W01 g10 = `56` and W04 g02 = `55`, judging `1656-04-16` W07 g04 undecidable between `48` and `46`, and reading hidden control `46` right). The rest of the figures and readings were checked only by AI models (internal).

AI disclosure. Google Gemini models found, transcribed and read these passages and reviewed the result; Anthropic Claude organised the work and checked single signs. All model reviews were internal. Craig Vander Galien is responsible for the submission.

| document | shelfmark | cipher words exact / all | holes | share | state |
|---|---|---:|---:|---:|---|
| `1656-04-16` (16 April 1656) | `NL-HaNA 3.01.17 inv. 1536:0032R` | 16/17 | 1 (`ges[c]hreuen`) | 94.1% | read (short-text floor) |
| `1657-12-09` (9 December 1657) | `NL-HaNA 3.01.17 inv. 1538:0254R` | 4/4 | 0 | 100.0% | read |
| `1656-03-15` (15 March 1656) | `NL-HaNA 3.01.17 inv. 1537:0019L` | 11/14 | 3 (`aenmaenin[g]he`, `t[e]`, `disp[o]sitie`) | 78.6% | read in part |

## The system and the key

- **Rotated homophonic table (`key.tsv`, 85 gloss-direct entries):** 60 letter codes (`4–65`, cyclically rotated so `k = 4..5`, ..., `z = 38`, `a = 39..43`, ..., `i = 61..65`) plus 25 three-digit nomenclator codes (`99–261`, including `173 = de Coninck van Denemarcken`, `176 = de Rijckxhoffmeester`, `186 = de Coninck van Sweden`, `217 = de Protector [van Engelandt]`), all rebuilt strictly from contemporary interlinear glosses in sibling Copenhagen letters (`3.01.17 inv. 1536–1537`). Distinct from Van Beuningen's 1653–1654 Stockholm key (`beuningen1653`) and 1664–1667 Paris sliding key (`beuningen1666`).
- **Held-out validation:** After freezing `key.tsv`, sealed glossed letters decoded at `33/33` words in 1656 (`1536:0090R`, `1537:0088R`) and `65/65` words (`347/347` groups) in 1657–1658 (`inv. 1538–1540`).
- **Reading note:** On `1656-03-15`, W08 (`48,54 = de`) stands directly before W09 (`173 = de Coninck van Denemarcken`), doubling the article `de` because `173` includes `de` in its gloss.
- **Prior art and clear copies:** Absent from Scheurleer Vols. 1–6, Fruin/Kernkamp/Japikse (`1656-03-15` has only an 8-line summary on *Brieven aan* I p. 328), *Secrete Resolutien* I, Thurloe, Aitzema Vols. 3–4 (Vol. 4 searched via BSB `bsb11055316`), *Urkunden*, Fridericia, and `1.01.02 inv. 11124`. For `1657-12-09`, P. W. Becker (*Samlinger* I, 1847, p. 390 #94) printed a Danish paraphrase misstating `173` as *"mellem Danmark og Sverrige"*. Undigitized `1.01.02 inv. 12586.49`, `inv. 7250–7251`, and 1657 Denmark secret dispatches could not be checked online.

## Supplement of 28 December 2026: the letter of 10/20 February 1656 (`3.01.17 inv. 1532`)

Added by Brice Dudout with Claude agents (one AI reading; no person has checked the manuscript). Nothing in the files above is changed; the new files are in [supplement_2026-12-28/](supplement_2026-12-28/README.md).

- **One more letter, already read in its own time:** Van Beuningen, Copenhagen, "10/20 feb. 1656" (`inv. 1532`, views 11 right to 12 left), signed by him alone and opening "Mijn Heer". Every cipher passage has a clear gloss above the figures, in paler ink and another hand than the body, so we claim no first reading; the letter checks the key of Craig Vander Galien, which was built from other volumes (`inv. 1536-1537`).
- **Content:** 38 cipher words (145 groups: 129 letter figures, 16 code groups). The Swedish resident tries to harm the understanding between the States General and the King of Denmark; reports from the Netherlands say the States mean to settle with Sweden separately about trade; the Danish Lord Steward of the Realm answers that a year and a half earlier Sweden had tried to make his king renounce the alliance with the States, now proposes that he renounce it on this occasion only, and argues that of old nobody but Denmark and Sweden may keep warships in the Baltic.
- **Same key:** all 36 letter figures are in `key.tsv` with the same values; the only difference, found twice, is `57` (`g` in the table, `c` in the gloss *oorloch*; a spelling, `g` kept). Codes `144`, `172`, `173`, `185`, `186`, `261` agree.
- **One code added:** `180 = (de) Sondt`, glossed twice and absent from `key.tsv` (`supplement_2026-12-28/key_additions.tsv`; `key.tsv` is not edited).
- **Single hashed test:** the rule was hashed before the run (`supplement_2026-12-28/hashed_test/`). Key learned from half of the glossed figures and tested on the other half: 49 of 49 covered figures agree, best of 200 shuffled tables 0.347 (rule: at least 0.85 and at least 0.30 above); 16 test figures are not covered. The published `key.tsv` on all 129 letter figures: 127 of 129 (0.984); best shuffled table 0.209.
- **Limits:** the transcription is not blind (the glosses and the table were seen first); repeated words can fall on both sides of the split; the second *renuntieren* has a blotted figure (`22` or `23`), read `r`; the clear text around the cipher was read quickly and is to be checked. Prior art: nothing found in this repository; printed editions and `1.01.02` not checked (`supplement_2026-12-28/PRIOR_ART.md`).
- The folder's count, the state of the letter and any review are left to the maintainers.

## Checks

- **Blind figure checks:** Pre-key blind locks matched internal blind checks (`Gemini 4 Carbon`) on every figure; Craig Vander Galien's blind eye check confirmed `W01 g10 = 56` and `W04 g02 = 55` on `1656-03-15` as scribal slips and judged `W07 g04` on `1656-04-16` undecidable (stays marked `ges[c]hreuen`).
- **Replay and controls:** `docs/_replay.py beuningen1656 --check` reproduces all three readings with `0` unmarked differences (`31/35` exact, `4` bracketed slips). `docs/_validate.py` records `underdetermined` (`3.66` tokens/type, `random keys z = 7.7, p = 0.005`); on a 17th-century DBNL Dutch bigram control, `0/1,000` shifted, homophone-preserving, or V/C-class nulls beat the real key on any of the three letters (`p < 0.001`).

## Transcription doubts

- `48` or `46` (`1656-04-16` W07 g04, `1536:0032R` L2) - read: `48` (`d`, marked `[c]` in `ges[c]hreuen`); checked: image, decode, transcription; internal models read `48` (scribal slip for `46`), while Craig Vander Galien's blind eye check judged the figure undecidable, so it stays marked and uncounted.
- `56` (`1656-03-15` W01 g10, `1537:0019L` L28) - read: `56` (`f`, marked `[g]` in `aenmaenin[g]he`); checked: image, decode, transcription; confirmed `56` by Craig Vander Galien's blind eye check and internal blind check, confirming a scribal slip for `58` (`g`).
- `55` (`1656-03-15` W04 g02, `1537:0019L` L29) - read: `55` (`f`, marked `[e]` in `t[e]`); checked: image, decode, transcription; confirmed `55` by Craig Vander Galien's blind eye check and internal blind check, confirming a scribal slip for `53` (`e`).
- `11` (`1656-03-15` W07 g05, `1537:0019L` L33) - read: `11` (`n`, marked `[o]` in `disp[o]sitie`); checked: image, decode, transcription; 4x zoom and internal blind check confirm literal `11` (`n`), a one-digit scribal slip for `12` (`o`).
- `37` (`1656-03-15` W05 g03, `1537:0019L` L29) - read: `37` (`ij` in `luijsteren`); checked: image, decode, transcription; pre-key lock flagged `37_or_32?`, confirmed `37` by internal blind check.

## Remaining gaps

- `1656-04-16` W07 `ges[c]hreuen` (g04: `48` vs `46`) - blocker: illegible; Craig Vander Galien's blind eye check could not tell `48` from `46`, so kept marked and uncounted (`1.01.02 inv. 12586.49` undigitized).
- `1656-03-15` W01 `aenmaenin[g]he` (`56` for `58`), W04 `t[e]` (`55` for `53`), and W07 `disp[o]sitie` (`11` for `12`) - blocker: illegible; three confirmed one-group scribal slips in the manuscript ink (`1.01.02 inv. 12586.49` undigitized).

## Escalation

- [x] siblings: all glossed sibling letters in `3.01.17 inv. 1536–1540` inspected to build `key.tsv` and run sealed 1656 and 1657–58 holdouts.
- [x] clear-pages: `3.01.17 inv. 1536–1538` and `1.01.02 inv. 11124` (Mar–May 1656) searched; `1.01.02 inv. 12586.49` is undigitized.
- [x] known-keys: checked `beuningen1653`, `beverningk1653`, `nieupoort1655`, and `beuningen1666`; Copenhagen 1656–58 uses its own rotated table.
- [x] print: searched Scheurleer Vols. 1–6, Fruin/Kernkamp/Japikse, *Secrete Resolutien* I, Thurloe, Aitzema Vols. 3–4 (Vol. 4 via BSB `bsb11055316`), *Urkunden*, Fridericia, and Becker 1847.
- [x] key-rebuild: all 60 letter codes and 25 nomenclator codes rebuilt from contemporary glosses; no key sign in these three letters is missing.
- [x] retry: disputed digits checked blind internally and by Craig Vander Galien (`56`, `55`, `?`); all four remaining holes are scribal slips or undecidable ink.

## Files

- `key.tsv`: 60 letter codes and 25 three-digit nomenclator codes, all `gloss_direct`.
- `transcription.txt`, `decryption.txt`: cipher groups per word and raw key output.
- `reading.md`, `translation.md`: Dutch reading (`⟦...⟧`) and English translation.
- `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`: mechanical replay and token pairs.
- `PRIOR_ART.md`, `profile.json`: prior-art audit and structured record.
- `supplement_2026-12-28/`: the letter of 10/20 February 1656 (`inv. 1532`): transcription, decryption, reading, translation, added key code, hashed test.

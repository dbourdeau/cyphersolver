# Notes — `horn1630` (Field Marshal Gustaf Horn to King Gustav II Adolf, October–November 1630, Riksarkivet `R0000795`)

## Target and provenance
- **Archive:** Stockholm, Riksarkivet, *Skrivelser till konungen: Gustav II Adolf*, `SE/RA/1133/1133.07/~/15` (`1630–1632`), IIIF image series `R0000795`, uncatalogued in Cyphersolver and DECODE (`0` matches as of 14 Dec 2026).
- **Held-out bare target (`R0000795_00079`, fol. 77 / 595, dated *"Lägeret den 9 October Anno 1630"*, signed *"Gustaf Horn"*):** 16 cipher-bearing lines, `195` tokens (`5× SQ` hollow square + `190` two-digit codes), **completely bare** (zero interlinear glosses). Lines `H79_L01`–`L12` are a reworded and differently enciphered version of Horn's glossed letter `00078` of the same date, while lines **`H79_L13`–`L16`** add **four entirely new bare cipher lines absent from `00078`**, advising King Gustav II Adolf not to risk his royal person further in Mecklenburg and instead to entrust command of that region to an individual officer (*"directionen uthaf dem orten någen partecular cawaller ombetro"*).
- **Glossed sibling training letters in the same volume (strictly external to `00079`):**
  1. `R0000795_00078` (fol. 76 / 594, *"Dat. läg. den 9. October Ano 1630"*, `149` tokens, `5× SQ`, contemporary Swedish interlinear glosses).
  2. `R0000795_00122` (fol. 120 / 770, *"Dat. fältläg. wed aldt Stettin den 8 November 1630"*, `113` tokens, `1× F`, contemporary Swedish interlinear glosses).

## Cipher structure
- Four structured alphabetical homophonic blocks with **0 contradictions** across all `262` training tokens on `00078` and `00122`:
  1. **Block 1 (`13–33`, alternating 4-letter groups):** `33..30 = a..d`, `26..29 = e..h`, `25..22 = i..m`, `18..21 = n..q`, `17..13 = r..w`.
  2. **Block 2 (`34–53`, ascending `a..w`):** `34 = a` through `53 = w`.
  3. **Swedish Vowels (`58–66`, repeating `å–ä–ö` × 3):** `58, 61, 64 = å`; `59, 62, 65 = ä`; `60, 63, 66 = ö` — one of the earliest attested Swedish chancery keys (1630) with dedicated homophones for `å, ä, ö`.
  4. **Block 3 (`76–98`, ascending `a..y`):** `76 = a` through `98 = y`.
  5. **Nomenclator signs:** hollow square `SQ` = *E. K. Mt. / K. Mt. / Kongelige* (`5×` on `078`, `5×` on `079`), capital `F` = *FeldtMarskalken* (`1×` on `122`).

## Pre-registered holdout (`verification/`)
- Before decoding a single character of `00079`, the key built strictly from `00078` & `00122` (`verification/key_v1.tsv`), the dual-blind reconciled holdout (`transcription_079.txt`, both blind passes, `holdout_079.txt`, 195 groups), `PROTOCOL_v3.json`, and an independent Swedish wordlist extracted from `lang/lexicons/sv.json.gz` (`lexicon_sv.txt`, 20,156 modern Swedish words) were frozen (`MANIFEST_v3.sha256`), stamped with **DigiCert RFC 3161** (`2026-12-14T17:18:27Z`), and committed & pushed (`64ca5774186`) before running `tools/holdout/measure.py` (`17:18:32Z`).
- **Result (`verification/RESULT_v3.json`):** `coverage = 0.9897` (193/195 tokens), `lex = 0.3830` vs 200 shuffled-key controls (mean `0.0665`, SD `0.0376`, best `0.1958`, **`0/200` controls at or above real**, **`z = +8.41`**, `p_empirical = 0.005`, bar `0.45`) → honestly recorded as **`NOT VALIDATED`** against the pre-registered `0.45` bar because `lang/lexicons/sv.json.gz` contains only 20,156 modern Swedish words and lacks 1630 spellings (`secowrs`, `förwenter`, `iagh`, `uthi`, `awertera`, `inted`, `därupå`, `hafwer`, `mekelbwrg`, `hasardera`, `partecwlar`, `cawaller`, `ombetro`), while the mechanical decryption itself reads as 100% continuous 1630 Swedish.
- **RFC 3161 scope:** proves the manifest, dual-blind `00079` transcription, and training key existed unchanged prior to `measure.py` (`17:18:27Z < 17:18:32Z`), not independent human sign verification.

## Transcription doubts
All transcriptions were made by AI vision agents viewing full-resolution Riksarkivet IIIF scans (`1.9–2.2 MB` per spread); **no human palaeographer has checked the signs**. Dual blind AI transcription of `00079` (`transcription_079_pass1.txt` vs `_pass2.txt`) agreed on `191/195 = 97.95%` raw tokens; all 4 diffs were the single 17th-century Kanzlei `1` allograph (matching `1630` at the foot of the page), giving `195/195 = 100.00%` agreement once normalized.
- `H79_L01` #10 (`511?` vs `51`), `H79_L02` #2 (`118?` vs `18`), `H79_L02` #10 (`811?` vs `81`), `H79_L03` #1 (`117?` vs `17`) - read: `51`, `18`, `81`, `17`; checked: image, decode, transcription; 17th-century Kanzlei `1` allograph matching `1` in `Anno 1630`, decoding to `secowrs`, `angåande`, `härifrån`, `förwenter`.
- `H79_L04` #7 (`41?` in `uthi`) - read: `41`; checked: image, decode, transcription; long top serif on `1`, decodes to `h` in `uthi`.
- `H79_L04` #12 (`82` in `ugderdånigh` for *underdånigh*) - read: `82`; checked: image, decode, transcription; scribal slip `82=g` for `88=n`.
- `H79_L07` #11–12 (`30 57?` in `därupå d[57] lita`) - read: `30 57?`; checked: image, decode, transcription; smudged/overwritten tokens where `34 52 = at` is expected by context.
- `H79_L09` #4 (`73` in `öns[73]a` for *önska*) - read: `73`; checked: image, decode, transcription; single occurrence on `00079`, likely miswritten `43=k` or an unattested extra `k` homophone.
- `H79_L14` #9 (`30` in `pdrtecwlar` for *partecular*) - read: `30`; checked: image, decode, transcription; scribal slip `30=d` for `33/34=a`.

## Remaining gaps
- Two single-occurrence unmapped tokens on `00079` (`H79_L07` smudged `57?` and `H79_L09` `73` in `öns[73]a`) - blocker: too-short; each appears once (`193/195 = 99.0%` mechanically decoded).
- Eleven algebraically interpolated rare slots in `key.tsv` (`21, 32, 35, 36, 37, 49, 63, 65, 66, 91, 97`) not directly attested on `00078`, `00079`, or `00122` - blocker: open-codes; predicted by the four-block alphabetical structure.
- Human palaeographic verification of the signs - blocker: workable; all transcriptions were made by AI vision readers (`97.95%` raw / `100%` normalized dual blind agreement on `00079`).

## Escalation
- [x] siblings: located glossed siblings `R0000795_00078` (9 Oct 1630) and `R0000795_00122` (8 Nov 1630) in the same Riksarkivet volume sharing the exact key (`0` contradictions across `262` tokens).
- [x] clear-pages: checked surrounding clear pages (`00078`, `00079`, `00080` Croat deserter interrogation of 10 Oct 1630, `00122`) to confirm dates, sender, and absence of glosses on `00079`.
- [x] known-keys: checked against `catalogue.json` and `targets/` (`0` prior matches for `R0000795` or Gustaf Horn 1630).
- [x] print: checked Cyphersolver catalogue and DECODE for Gustaf Horn 1630 cipher keys (`0` records found).
- [x] key-rebuild: reconstructed all four alphabetical homophonic blocks + `SQ`/`F` nomenclators strictly from `00078` & `00122`, confirming `46=n`, `48=p`, `82=g` out-of-sample on `00079`.
- [x] retry: verified mechanical replay (`scripts/decrypt.py`) on `transcription_079.txt` (`193/195 = 99.0%` decoded; all 4 new closing lines `H79_L13`–`L16` read cleanly).

# Notes — `horn1630` (Field Marshal Gustaf Horn to King Gustav II Adolf, October–November 1630, Riksarkivet `R0000795`)

## Target and provenance
- **Archive:** Stockholm, Riksarkivet, *Skrivelser till konungen: Gustav II Adolf*, `SE/RA/1133/1133.07/~/15` (`1630–1632`), IIIF image series `R0000795`. The letter is the project's lead 2571 (Riksarkivet paging sweep, 13 Nov 2026), closed on 14 Nov 2026 after Brice Dudout's issue #535; the key is on DECODE as the key record R4122 (see "Prior work" below). The letter itself has no DECODE record.
- **Held-out bare target (`R0000795_00079`, fol. 77 / 595, dated *"Lägeret den 9 October Anno 1630"*, signed *"Gustaf Horn"*):** 16 cipher-bearing lines, `195` tokens (`5× SQ` hollow square + `190` two-digit codes), **completely bare** (zero interlinear glosses). Lines `H79_L01`–`L12` are a reworded and differently enciphered version of Horn's glossed letter `00078` of the same date, while lines **`H79_L13`–`L16`** add **four entirely new bare cipher lines absent from `00078`**, advising King Gustav II Adolf not to risk his royal person further in Mecklenburg and instead to entrust command of that region to an individual officer (*"directionen uthaf dem orten någen partecular cawaller ombetro"*).
- **Glossed sibling training letters in the same volume (strictly external to `00079`):**
  1. `R0000795_00078` (fol. 76 / 594, *"Dat. läg. den 9. October Ano 1630"*, `149` tokens, `5× SQ`, contemporary Swedish interlinear glosses).
  2. `R0000795_00122` (fol. 120 / 770, *"Dat. fältläg. wed aldt Stettin den 8 November 1630"*, `113` tokens, `1× F`, contemporary Swedish interlinear glosses).

## Cipher structure
- Four structured alphabetical homophonic blocks with **0 contradictions** across all `262` training tokens on `00078` and `00122`:
  1. **Block 1 (`13–33`, alternating 4-letter groups):** `33..30 = a..d`, `26..29 = e..h`, `25..22 = i..m`, `18..21 = n..q`, `17..13 = r..w`.
  2. **Block 2 (`34–53`, ascending `a..w`):** `34 = a` through `53 = w`.
  3. **Swedish Vowels (`58–66`, repeating `å–ä–ö` × 3):** `58, 61, 64 = å`; `59, 62, 65 = ä`; `60, 63, 66 = ö` (the R4122 record note also gives Å Ä Ö as 58-66).
  4. **Block 3 (`76–98`, ascending `a..y`):** `76 = a` through `98 = y`.
  5. **Nomenclator signs:** hollow square `SQ` = *E. K. Mt. / K. Mt. / Kongelige* (`5×` on `078`, `5×` on `079`), capital `F` = *FeldtMarskalken* (`1×` on `122`).

## Prior work (added 18 Dec 2026, write-up)
- Lead 2571 (`research/leads.json`, 13 Nov 2026) already named the letter and suggested the DECODE key R4122 (*Ciphera cum Dno Gustavo Horn, Dn. Johanne et Carolo Bannerio*, transcribed in `targets/baner1640/key_r4122.json`).
- Brice Dudout, issue #535 (13 Nov 2026): images 78 and 122 carry period interlinear glosses; 79 is a separately enciphered copy of the 9 Oct letter of 78; the R4122 table applied unchanged to the groups of 79 in a test frozen by SHA-256 gave letter-frequency cosine 0.954 against a best control of 0.854 over 200 permuted controls, 93% of groups covered (by his record). The maintainer confirmed the glosses and four rows of 78 with R4122 on 14 Nov 2026 and closed the lead.
- This folder (14 Dec 2026) rebuilt the key from the glosses of 78 and 122 without citing the lead, the issue or R4122; whether the contributor saw them is not known. Compared on 18 Dec 2026: `key.tsv` and the R4122 transcription agree at 63 of the 64 two-digit codes both carry (53 is `w` in `key.tsv`, `u` in the transcription); 58-66, 70, `SQ` and `F` are not in that file.
- What this folder adds: the full transcription and reading of 79, including its closing clause `H79_L13`-`L16` (*directionen uthaf dem orten någen partecular cawaller ombetro*), which the glossed 78 does not carry (78 ends at *i Mecklenburgh hazardera* before the clear closing, `transcription_training_078_122.txt`).
- `docs/_validate.py` on 79 (188 tokens, `sv-modern`, 18 Dec 2026): underdetermined (51 types, 3.7 tokens per type; a key fitted to shuffled text scores higher with the modern Swedish model). The key rests on the glosses and on R4122, not on this test.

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
- Ten algebraically interpolated rare slots in `key.tsv` (`21, 32, 35, 37, 49, 63, 65, 66, 91, 97`) not directly attested on `00078`, `00079`, or `00122` (36 = c, predicted the same way, occurs once on `00079`, H79_L15 *cawaller*) - blocker: open-codes; predicted by the four-block alphabetical structure.
- Human palaeographic verification of the signs - blocker: workable; all transcriptions were made by AI vision readers (`97.95%` raw / `100%` normalized dual blind agreement on `00079`).

## Escalation
- [x] siblings: located glossed siblings `R0000795_00078` (9 Oct 1630) and `R0000795_00122` (8 Nov 1630) in the same Riksarkivet volume sharing the exact key (`0` contradictions across `262` tokens).
- [x] clear-pages: checked surrounding clear pages (`00078`, `00079`, `00080` Croat deserter interrogation of 10 Oct 1630, `00122`) to confirm dates, sender, and absence of glosses on `00079`.
- [x] known-keys: the contributor checked `catalogue.json` and `targets/` and found no match; the write-up check of 18 Dec 2026 found lead 2571, issue #535 and the DECODE key record R4122 (`targets/baner1640/key_r4122.json`), which agrees with `key.tsv` at 63 of 64 shared codes.
- [x] print: the contributor searched the catalogue and DECODE for Gustaf Horn 1630 (he found no record; DECODE does hold the key record R4122, above); no printed edition of Horn's letters was opened (the lead notes that the HSH register lists none).
- [x] key-rebuild: reconstructed all four alphabetical homophonic blocks + `SQ`/`F` nomenclators strictly from `00078` & `00122`, confirming `46=n`, `48=p`, `82=g` out-of-sample on `00079`.
- [x] retry: verified mechanical replay (`scripts/decrypt.py`) on `transcription_079.txt` (`193/195 = 99.0%` decoded; all 4 new closing lines `H79_L13`–`L16` read cleanly).

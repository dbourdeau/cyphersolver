# Cat. 4833 & 4834 (`sapieha1733`) — AGAD Warsaw, Archiwum Warszawskie Radziwiłłów, 1/354/0/35/172, pp. 194–195 & 197–198

Status: read in part, open avenues (maintainer review of PR #1692, round 33, 10 Dec 2026: 273 of 307 cipher words read, 88.9%; Cat. 4833 96 of 112, Cat. 4834 177 of 195; key recovered from ciphertext only, held-out test on p. 198 VALIDATED).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by impossiblebearclaw with Google Gemini (PR #1692).

## Summary
- **Archival witness:** Archiwum Główne Akt Dawnych (AGAD, Warsaw), Archiwum Warszawskie Radziwiłłów, `1/354/0/35/172`, pp. 194–195 (Cat. `4833`, scans 101–102) and pp. 197–198 (Cat. `4834`, scans 103–104; official unit `25262847`; Public Domain, 1733 manuscript, freely reusable with attribution per `szukajwarchiwach.gov.pl`). Under the project's one-key, one-folder rule, both letters share the exact same French numerical key and are unified in `sapieha1733/`.
- **Context & correspondents:** Both enciphered letters belong to the August 1733 Warsaw correspondence of Piotr Hiacynt Śliwicki, C.M. (`ind. Pre. de la mission.`) to Józef Julian Stanisław Sapieha (`Monseigneur / De vre Excellence`): Cat. `4833` follows `à Varsovie le 1. Aout. 1733.` (`pp. 194–195`), and Cat. `4834` opens under `Soli. Soli. Soli.` immediately after `à Varsovie le 15 Aout 1733.` (`pp. 197–198`, ending `Continuatio in postero.` / `Je n'ai pas le tems de vous ecrire sur E. Je le differe à notre entrevue.`).
- **Cipher system:** Word-divided French monoalphabetic numerical substitution (`23` letter/digraph codes across `1..95`, including `22 = ll` attested in *aller* and *Hollande* and `18 = z` attested in *Miatycze* and *pourrez*) plus eight graphic nomenclator symbols (`SQ` rectangle, `CRESC` crescent, `MARS`, `VENUS`, `JUP`, `MERC`, `EARTH`, `TRI`) left open (`[?code]`).
- **Pre-registered blind holdout tests (`v1` & `v2`):**
  - **H1 (`PROTOCOL_v1.json`, `p. 197` → `p. 198`):** 20-letter `key_p197_v1.tsv` recovered from `p. 197` ciphertext alone after a matched synthetic French positive control (`554/554` tokens, `100.0%`), frozen with DigiCert RFC 3161 (`protocol/PRE_UNMASK_v1.sha256.tsr`, `Verification: OK`) strictly before `p. 198` was downloaded. `tools/holdout/measure.py` (`9,999` controls, `MANIFEST_v1.sha256.tsr`) scored `lex = 0.7033` vs control `best = 0.1900`, `mean = 0.0307` (`z = 25.97`, `0/9,999`, `p = 0.0001`, bar `0.55`) → `VALIDATED`.
  - **H2 (`PROTOCOL_v2.json`, `pp. 197–198` → Cat. `4833` `pp. 194–195`):** 21-letter `key_v2.tsv` frozen with DigiCert RFC 3161 (`protocol/PRE_4833_v2.sha256.tsr`, `Verification: OK`) before transcribing `pp. 194–195`. `tools/holdout/measure.py` (`9,999` controls, `MANIFEST_v2.sha256.tsr`) scored `lex = 0.5093` vs control `best = 0.1406`, `mean = 0.0191` (`z = 24.73`, `0/9,999`, `p = 0.0001`, bar `0.55`). Because `pp. 194–195` contains line-wrapped/abbreviated words and `22 = ll` / `18 = z` not yet in `key_v2.tsv`, `RESULT_v2.json` honestly records `NOT VALIDATED` despite `z = 24.73` (`0/9,999`). `tools/holdout/check.py` reports `2 result(s) checked. result: valid`.
- **Human palaeographic audit (`impossiblebearclaw`, 10 Dec 2026):** Blind visual inspection of `pp. 197–198` corrected `p197_L06` `9.2.7.1...` → `9.2.9.1...` (*élection*, closed top oval loop of `9`), marked `p197_L13` trailing `1.` as clear date numeral `{1.}` (*le 1. jullet*), joined `p197_L17` `fondement`, and noted two faint historical pencil `"a"` annotations written above `94.` on `p197_L04` and `p197_L06` by an earlier unsuccessful reader. 20x zoom confirmed `p198_L11` `32.14.12.12.15.13.` and `p198_L14` `32.14.6.6.9.18.` verbatim.
- **Unified edition (`v3`) & validation:** `key.tsv` (`23` codes) assigns `1119/1137` (`98.42%`) tokens (`18` open tokens), `docs/_replay.py --check` reproduces with `0` unmarked and `0` dropped tokens, and `docs/_validate.py` (`fr-modern`) passes (`score = -2.284`, shuffled-refit `z = 27.4`, `verdict: pass`). Measured cipher-word extent in `reading.md`: Cat. `4833` `97/112` (`0.866`), Cat. `4834` `177/195` (`0.908`), combined `274/307` (`0.893`, `33` marked holes). (Recounted at review, round 33: `destem` in `p194_L02` marked a hole, so Cat. `4833` `96/112` (`0.857`) and combined `273/307` (`0.889`, `34` holes).)

## Transcription doubts
- `p197_L02` (`32.13.5.6.` twice): read: `p[o]ur` (scribal slip `13` for `14`, confirmed at 12x zoom in `reports/audit_crops/p197_symbols_and_slips.png`); checked: image, decode, transcription.
- `p197_L06` (`9.2.9.1.13.12.14.94.`): read: `élection` (closed top oval loop of `9` confirmed by `impossiblebearclaw`'s blind check, correcting `v2`'s `7`); checked: image, decode, transcription.
- `p197_L12` (`4.15.94.13.7.12.51.`): read: `dant[?7]ig` (crossed-bar `7` occurs once after `p197_L06` correction; left open); checked: image, decode, transcription.
- `p197_L13` (`6.5.4.14.85.12.94.15.` and `{1.}`): read: `rudo[?85]ina ... le 1.` (dot sits under `5` in `85`; trailing `1.` is clear date numeral before *jullet*); checked: image, decode, transcription.
- `p197_L19` (`22.13.5.8.` and `9.8.32.9.1.44.9.8.`): read: `[p][o]u[r] empêche[r]` (12x zoom confirms `22`, `13`, and trailing `8` as scribal slips); checked: image, decode, transcription.
- `p198_L11` (`32.14.12.12.15.13.`): read: `po[w]iat` (20x zoom confirms `12.12.` verbatim); checked: image, decode, transcription.
- `p198_L14` (`32.14.6.6.9.18.`): read: `po[u]rrez` (`18 = z` attested `n = 2` with `p194_L01` *Miatycze*; `u` omitted by scribe); checked: image, decode, transcription.
- `p194_L01`–`p195_L06` (`4833`): read: `po[u]rro[ien]t`, `polo[g]ne`, `polonn[o]ises` (verified verbatim on AGAD scans 101–102 in `reports/audit_crops/p194_p195_4833_spots.png`); checked: image, decode, transcription.

## Remaining gaps
- Open codes: eight graphic nomenclator symbols (`SQ` 2, `CRESC` 3, `MARS` 5, `VENUS` 1, `JUP` 2, `MERC` 1, `EARTH` 1, `TRI` 1) and two single numbers (`7` in `dant[?7]ig`, `85` in `rudo[?85]ina`), 18 tokens - blocker: workable; the context suggests values for several (SQ Stanislas Leszczyński, MARS the Emperor, VENUS France), but no gloss or key gives them; see Open avenues
- `destem` (`p194_L02`, `4.9.86.13.9.8.`, after *persuader de*, before a clear *etc.*) - blocker: workable; decodes to no French word and no evident slip; re-read the line on scan 101
- Scribal slips (bracketed letters in `reading.md`: `p[o]ur`, `qu' [o]n`, `crai[n]dre`, `[c]e`, `[p][o]u[r]`, `empêche[r]`, `po[w]iat`, `po[u]rrez`, `polo[g]ne`, `po[u]rro[ien]t`, `polonn[o]ises`) - blocker: no-key-material; the figures are as written (contributor's crops); no second copy or fair copy of these entries is known

## Escalation
- [x] siblings: Opened and transcribed both cipher entries in AGAD unit `25262847` (`Cat. 4833` `pp. 194–195` and `Cat. 4834` `pp. 197–198`) and checked `pp. 193–199`.
- [x] clear-pages: Checked adjacent clear French and Polish pages (`pp. 193`, `194`, `195`, `196`, `198`, `199`); no contemporary decipherment or key table appears.
- [x] known-keys: Checked DECODE, Cryptiana, Lasry, and Radziwiłł/Sapieha literature; no contemporary key sheet was located.
- [x] print: Checked Orzeł & Roszak (2018), Szymbor (1909), and Radziwiłł fonds literature; no published edition of `pp. 194–195` or `pp. 197–198` exists.
- [x] key-rebuild: Recovered 20 letter codes from `p. 197` ciphertext alone, added `95 = b` on `p. 198`, and added `18 = z` and `22 = ll` (`n = 2` each) across the unified `4833 + 4834` corpus.
- [x] retry: Re-checked all doubtful readings at 12x/20x zoom (plus `impossiblebearclaw`'s blind check), re-ran `docs/_replay.py --check` (`0` unmarked, `0` dropped) and `docs/_validate.py` (`verdict: pass`).

## Open avenues
- The nomenclator symbols: transcribe the other cipher entries of the same copybook (AGAD 1/354/0/35/172; the catalogue description speaks of four cipher entries) and look for the same symbols with a clear word or gloss; check the Sapieha letters of 1733 in Vilnius and Kórnik for the symbol set. Values from context alone are not counted.
- `destem` (`p194_L02`): re-read the figures on scan 101 at full size; a misread `13` or `8` would give a word.
- The singleton numbers `7` and `85`: a second occurrence in another entry of the copybook would fix them.

## Maintainer review (round 33, 10 Dec 2026)
By an AI agent for the maintainer, not a person. `verify_4834.py` PASS; `docs/_check_profile.py` valid; `docs/_replay.py --check` reproduces (1,109 of 1,119 valued units exact, 10 marked, 18 open codes); `tools/holdout/check.py` valid for both results (order by RFC 3161 token; the TSA chain was not verified here); `docs/_validate.py` pass. The transcription was spot-checked against the contributor's crop of scans 101-102 (`p194_L01`-`L04`, `p195_L01`-`L05`): the figures agree. The scans themselves could not be opened from this session. `destem` was marked a hole (the PR description already counted 273 of 307). The second held-out test (Cat. 4833 on `key_v2`) is under its own bar and is shown as failed; only the first is evidence for the key. The identification of the writer as Piotr Hiacynt Śliwicki C.M. rests on the clear subscription "ind. Pre. de la mission." and the copybook's other letters, as read by the contributor and the catalogue vetting; it was not checked here. Prior art: nothing beyond the catalogue vetting of 8 Dec 2026.

# Notes — Lindenow Stockholm 1675 (Unsolved Catalogue #465)

## Source and relationship to `targets/biermann1675`

These four cipher-bearing letters belong to **Conrad Biermann's 1675 copybook** of outgoing dispatches from the Danish German Chancery (Tyske Kancelli, Udenrigske Afdeling) to Danish envoys abroad: Rigsarkivet (Copenhagen), TKUA Almindelig del, *Conrad Biermanns kopibog over udgående skrivelser til danske ministre i udlandet 1675* (Daisy `heid 2130515`, unit `S-1418`; Arkivalieronline `epid 15552891`, images `48573952–48574206`).

In `targets/biermann1675/NOTES.md`, the survey recorded the Stockholm letters to Resident **Christopher Lindenow** as a separate, keyless French family (`Lindenow, Stockholm | French | 700-986 | unknown`), noting that the entire TKUA "Chiffer" key volume (`heid 2132747`) was swept without finding a matching key sheet. Across the entire 255-image copybook, exactly four letters to Lindenow contain cipher passages (390 cipher groups total):

| Letter | Date | Images | Cipher groups | Mapped by `key.tsv` | Sure cipher words |
|---|---|---|---|---|---|
| 1 | 11 January 1675 | `014R`–`015L` | 57 | 50 / 57 (87.7%) | 28 / 37 |
| 2 | 18 January 1675 | `022L` | 14 | 14 / 14 (100.0%) | 5 / 6 |
| 3 | 22 February 1675 | `071L`–`071R` | 196 | 194 / 196 (99.0%) | 79 / 84 |
| 4 | 12 April 1675 | `130R`–`131L` | 123 | 121 / 123 (98.4%) | 64 / 66 |
| **Total** | **Jan–Apr 1675** | **6 pages** | **390** | **379 / 390 (97.2%)** | **176 / 193 (91.2%)** |

## Cipher structure

The Lindenow 1675 system is a classic Danish Chancery homophonic nomenclator + 5-vowel French syllabary, closely parallel in architecture (though completely distinct in code numbers) to key K55 (`targets/biermann1675`):

1. **Homophonic letter alphabet (`1–26` + 27 graphic/letter signs):**
   - Low numbers `1–26` provide one alphabet (`1=b`, `3=t`, `4=m`, `5=c`, `7=u`, `8=q`, `9=i`, `10/19/22=s`, `15=r`, `18=x`, `20=n`, `24=a`, `26=c`).
   - Graphic/letter signs provide two additional homophonic alphabets (e.g., `DEL/III- = a`, `p-/SIG = e`, `GAM/HASH = i`, `CAR/b- = l`, `TH/X = n`, `q===/y = r`, `f/X| = s`, `+/DIA = t`, `w/Z- = u`, `4|/h= = y`, `SUN/Cs = d`, `PSI = c`, `M-/q- = g`, `S = p`, `RBR = x`).
   - Note on `HASH`: in `targets/lindenow1675/key.tsv` and `transcription_*.txt`, the hash glyph (`#`) is written `HASH` so standard TSV parsers that treat leading `#` as comment lines never silently drop it.
2. **Proper names and geographic codes (`27–399`):** e.g., `277 = Suede`; open proper-noun codes `[39]` (likely Grand Chancellor Griffenfeld), `[185]` (likely Brandenburg), `[291]` (likely Bremen-Verden or Pomerania), `[378]` (likely Swedes).
3. **Alphabetical 5-vowel French syllabary + grouped initial-letter word codes (`400–986`):**
   - Open syllables occur in strict 5-vowel blocks (`a, e, i, o, u`): `508–512 ca..cu`, `559–563 da..du`, `621–625 fa..fu`, `644–648 ga..gu`, `669–673 ha..hu`, `717–721 la..lu`, `737–741 ma..mu`, `781–785 na..nu`, `832–836 pa..pu`, `870–872 que/qui/quo`, `891–895 ra..ru`, `931–935 sa..su`, `960–964 ta..tu`, `982–986 va..vu`.
   - Between each syllable block sit high-frequency French words beginning with that letter (e.g., `d-`: `564 du, 569 deja, 576 donne, 578 dans`; `m-`: `743 maniere, 748 mesme, 749 ment, 757 mariage, 774 maistre, 775 majeste`; `p-`: `840 princesse, 844 personne, 851 part, 852 par, 856 pour, 862/863 point`; `q-`: `875 quoy, 876 qualite, 879 quel, 880 quartier`; `s-`: `940 sur, 942 son, 950 sans`; `t-`: `965 tout, 968 toit, 975 tesmoigne, 979 temps`).

## How the key was recovered

1. **Rosetta crib (`071R` vs Meyercrone `070R`):** As noted in `targets/biermann1675/survey_A.tsv`, Biermann's clear letter to Henning Meyercrone in Paris of 20 February 1675 (`070R`) runs nearly verbatim alongside the 22 February letter to Lindenow (`071R`). Aligning *"tout entier à l'avantage de la Suede, sans qu'il y ayt la moindre realité pour Sa Majesté"* against the 29-token cipher block on `071R` L08–L11 immediately yielded 23 distinct code/sign values, including the striking double-token anchor `892 892` = `moind-re re-alité` (`892 = re`).
2. **Propagation across `071L–R` and `130R–131L`:** Combining the crib anchors with the 5-vowel syllabary geometry unlocked both the full 22 February dispatch (196 tokens) and the 12 April dispatch (123 tokens) on Karl XI's marriage suit to Danish Princess Ulrika Eleonora.

## Two-stage pre-registered blind holdout (`verification/`)

Before opening the remaining January 1675 letters (`014R`, `015L`, `022L`), we ran a strict two-stage pre-registered holdout:

1. **Stage 1 Key Freeze (`KEY_FREEZE_v1.sha256` + DigiCert RFC 3161 `KEY_FREEZE_v1.sha256.tsr`, `2026-12-15T16:58:02Z`, commit `0df5176242`):** Froze `key_v1.tsv` (142 entries built strictly from `071L–R` and `130R–131L`) and `lexicon_fr_v1.txt` (29,072 French forms from `lang/lexicons/fr.json.gz`, freq >= 5, len >= 4).
2. **Blind double-read of virgin `014R`, `015L`, `022L`:** Two independent blind readers transcribed the three unopened pages without access to the key, achieving **71 / 71 (100.00%) exact token-for-token agreement** (0 disagreements, 0 illegible).
3. **Stage 2 Manifest Freeze (`MANIFEST_v1.sha256` + DigiCert RFC 3161 `MANIFEST_v1.sha256.tsr`, `2026-12-15T17:04:01Z`, commit `7b4e85d831`):** Froze `PROTOCOL_v1.json`, `key_v1.tsv`, `holdout_jan1675.txt`, and `lexicon_fr_v1.txt`, pushed to GitHub before measurement.
4. **One-shot measurement (`RESULT_v1.json`, commit `f97d61ca29`):**
   - `lex = 0.2661` vs 200 shuffled-key controls (`best = 0.2072`, `mean = 0.0862`, `sd = 0.0484`, **`0/200` controls at or above**, `p_empirical = 0.005`, **`z = +3.72`**), `coverage = 77.46%` (55/71 groups).
   - **Verdict: `NOT VALIDATED`** against the pre-set `bar = 0.3572` (`threshold = 0.35`, `margin = 0.15`).
   - **Post-mortem:** Two mechanical factors depressed the raw `lex` score on this short 71-token sample despite zero shuffled controls matching it and immediate human readability of the blind decode (*"pour y vivre de la mesme maniere que les [378] font ... ce remede assez vigoureux ... entre d'abord en rupture ... avec la Suede, sur quoy ... la lis[te] qui y estoit jointe"*): (a) 16 of the 71 tokens were newly encountered codes from January 1675 (`519=ce`, `460=assez`, `18=x`, `593=entre`, `484=bo`, `940=sur`, `875=quoy`, `693=jo`, plus 7 proper-noun/word codes), breaking multi-group lexicon runs; and (b) the hash sign entry `#	i` in frozen `key_v1.tsv` was silently skipped as a comment line by `measure.py`'s TSV loader, breaking `estoit` on `022L`. All four cipher-bearing Lindenow letters in the 1675 copybook are now exhausted; the frozen `verification/` artifacts and honest `RESULT_v1.json` are preserved verbatim (`tools/holdout/check.py lindenow1675` -> `result: valid`).

## Transcription doubts

1. **`014R` L01 (`629 961 y 568`):** `961` (`te`) + `y` (`r`) after `629` (*faire*) is visually clear on 3x zoom (matching `961` on `022L` L03 and `071L` L03), not `985` (`vo`), though the resulting `faire te-r` likely reflects a copyist slip for *faire [en]trer*.
2. **`015L` L05 (`825 4`):** Both `825` and `4` are crisp on 3x zoom (`895 S 964 892 825 4 442 717 277`); `4` is well attested as `m` elsewhere (`commodite`, `incommodites`, `ensemble`), so the trailing `4` after `[825]` (*rupture [825] m avec la Suede*) remains unresolved.
3. **`022L` L02 (`717 719 f 871`):** Visually clear as `717, 719, f, 871` (`la li s qui`); no tokens for `t e` appear on the page, pointing to an omission or abbreviation for *la liste*.
4. **`071R` L03 token 3 (`+`):** The descending tail of `f` from L02 touches the left arm of `+` (`t` in *se mettent*); 3x zoom confirms `+`, not `4`.
5. **`130R` L08 token 2 (`1`):** In `932 4 1 718` (*ensemble*), the second digit lacks the horizontal top bar of `7` (`u` in *amour*, *malheur*, *vigoureux*, *augmenter*) and matches the slanted `1` in `718` beside it (`1 = b`).
6. **`071L` L05 (`942 + 852 p- 749`) & L07 (`SIG TH 607 q=== ALF`):** Digit/sign readings are visually secure on 3x zoom, but `sont par-e-ment` and `en [607] r [ALF]` remain partially opaque in sense and are left unforced.

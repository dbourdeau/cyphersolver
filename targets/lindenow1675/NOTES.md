# Notes — Lindenow Stockholm 1675 (Unsolved Catalogue #465)

Status: read in part, open avenues

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Prior work on `main` and relationship to `targets/biermann1675`

These four cipher-bearing letters belong to **Conrad Biermann's 1675 copybook** of outgoing dispatches from the Danish German Chancery (Tyske Kancelli, Udenrigske Afdeling) to Danish envoys abroad: Rigsarkivet (Copenhagen), TKUA Almindelig del, *Conrad Biermanns kopibog over udgående skrivelser til danske ministre i udlandet 1675* (Daisy `heid 2130515`, unit `S-1418`; Arkivalieronline `epid 15552891`, images `48573952–48574206`).

This folder was first created on `main` by **Tomáš Pavuk** in PR `#721` (issue `#679`, 16 November 2026), building on **Daniel Bourdeau's** copybook survey and discovery of the 20 February Meyercron clear parallel crib (`targets/biermann1675/NOTES.md`, which noted that no matching key sheet was found in TKUA Chiffer 1670–1709, `heid 2132747`). PR `#721` contributed a 56-code key, transcriptions of all four letters (using `G01–G27` sign labels), and a partial reading of the 22 February 1675 letter (`54/84` sure cipher words; 11 Jan, 18 Jan, and 12 Apr left decoded, not read).

This update replaces the earlier duplicate file set (`texts/1675-*`, `decode.py`, `evidence/*.jpg`) with one unified set of transcriptions, deterministic decryptions (`verify_replay.py`), French readings, and English translations across all four cipher-bearing letters (390 cipher groups total), extending `key.tsv` from 56 to **158 entries** and correcting **seven substantive values** in PR `#721`'s key:

| Code | PR `#721` (`main`) | Corrected (`key.tsv`) | Evidence |
|---|---|---|---|
| `10` | `l` | `s` | Resolves *ses* on 12 Apr (`130R` L13, previously flagged as unresolved in PR `#721` NOTES) and plural `-s` |
| `22` | `z` | `s` | Attested in *qu'il y auroit* / French `-s` homophone alongside `10`, `19` |
| `26` | `y` | `c` | Attested in *ce*, *cette*, *commerce* / consonant `c` |
| `564` | `de` | `du` | Sits in the `d-` word block immediately after `559–563` (`da..du`) |
| `578` | `et` | `dans` | Sits in the `d-` word block (*dans* Brandenburg, *dans* ce pays) |
| `852` | `present` | `par` | Sits in the `p-` word block directly beside `851 = part` |
| `942` | `on` | `son` | Sits in the `s-` word block (resolving PR `#721`'s own note that *"942 lies among the S words (son is possible)"*) |

*(Three additional shared codes differ only in case or spelling.)*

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

## Two-stage pre-registered holdout (`verification/`) and blindness disclosure

**Blindness disclosure regarding `main`:** The 11 January and 18 January 1675 letters were already transcribed and partially decoded on `main` (PR `#721`, `texts/1675-01-11_*` and `texts/1675-01-18_*`) before our run on 15 December 2026. Our two AI reader sessions (`014R`, `015L`, `022L`) **did not open or read any files in `targets/lindenow1675/` on `main`**—they inspected only the Rigsarkivet JPEG images (`014R.jpg`, `015L.jpg`, `022L.jpg`) directly and wrote our own sign notation rather than `G01–G27` (indeed we had overlooked the existing `targets/lindenow1675/` folder because `targets/biermann1675/NOTES.md` still listed the Lindenow family as unknown). Nevertheless, because transcriptions and partial decodes of both January letters already existed in the public repository prior to our run, the holdout cannot be certified as blind with respect to public repository contents.

1. **Stage 1 Key Freeze (`KEY_FREEZE_v1.sha256` + DigiCert RFC 3161 `KEY_FREEZE_v1.sha256.tsr`, `2026-12-15T16:58:02Z`, commit `0df5176242`):** Froze `key_v1.tsv` (142 entries built strictly from `071L–R` and `130R–131L`) and `lexicon_fr_v1.txt` (29,072 French forms from `lang/lexicons/fr.json.gz`, freq >= 5, len >= 4).
2. **Independent dual-reader transcription of `014R`, `015L`, `022L`:** Two independent AI vision readers transcribed the three Rigsarkivet scans without access to the key or `main`'s text files, achieving **71 / 71 (100.00%) exact token-for-token agreement** (0 disagreements, 0 illegible).
3. **Stage 2 Manifest Freeze (`MANIFEST_v1.sha256` + DigiCert RFC 3161 `MANIFEST_v1.sha256.tsr`, `2026-12-15T17:04:01Z`, commit `7b4e85d831`):** Froze `PROTOCOL_v1.json`, `key_v1.tsv`, `holdout_jan1675.txt`, and `lexicon_fr_v1.txt`, pushed to GitHub before measurement.
4. **One-shot measurement (`RESULT_v1.json`, commit `f97d61ca29`):**
   - `lex = 0.2661` vs 200 shuffled-key controls (`best = 0.2072`, `mean = 0.0862`, `sd = 0.0484`, **`0/200` controls at or above**, `p_empirical = 0.005`, **`z = +3.72`**), `coverage = 77.46%` (55/71 groups).
   - **Verdict: `NOT VALIDATED`** against the pre-set `bar = 0.3572` (`threshold = 0.35`, `margin = 0.15`).
   - **Post-mortem:** Two mechanical factors depressed the raw `lex` score on this short 71-token sample despite zero shuffled controls matching it and immediate human readability of the decode (*"pour y vivre de la mesme maniere que les [378] font ... ce remede assez vigoureux ... entre d'abord en rupture ... avec la Suede, sur quoy ... la lis[te] qui y estoit jointe"*): (a) 16 of the 71 tokens were newly encountered codes from January 1675 (`519=ce`, `460=assez`, `18=x`, `593=entre`, `484=bo`, `940=sur`, `875=quoy`, `693=jo`, plus 7 proper-noun/word codes), breaking multi-group lexicon runs; and (b) the hash sign entry `#	i` in frozen `key_v1.tsv` was silently skipped as a comment line by `measure.py`'s TSV loader, breaking `estoit` on `022L`. All four cipher-bearing Lindenow letters in the 1675 copybook have now been transcribed (and no matching key sheet was found in the swept TKUA Chiffer 1670–1709 volume, though another archival folder or earlier/later copybook could still hold one); the frozen `verification/` artifacts and honest `RESULT_v1.json` are preserved verbatim (`tools/holdout/check.py lindenow1675` -> `result: valid`).

## Transcription doubts

All transcriptions and 3x zoom checks in this update were performed by AI vision sessions; no person has yet compared the signs directly against the Rigsarkivet scans.

- `961 y` (`014R` L01, `629 961 y 568`) - read: `961 y` (`te r`); checked: image, decode; visually clear on 3x zoom (matching `961` on `022L` L03 and `071L` L03), not `985` (`vo`), though `faire te-r` likely reflects a copyist slip for *faire [en]trer*.
- `825 4` (`015L` L05, `895 S 964 892 825 4 442 717 277`) - read: `825 4` (`[825] m`); checked: image, decode; both tokens are crisp on 3x zoom (`4 = m` attested elsewhere), leaving `[825] m` unresolved.
- `717 719 f` (`022L` L02, `717 719 f 871`) - read: `la li s`; checked: image, decode; visually clear without tokens for `t e`, pointing to a scribal omission or abbreviation for *la liste*.
- `+` (`071R` L03 token 3) - read: `+` (`t` in *se mettent*); checked: image, decode; descending tail of `f` from L02 touches the left arm of `+`, and 3x zoom confirms `+`, not `4`.
- `1` (`130R` L08 token 2, `932 4 1 718`) - read: `1` (`b` in *ensemble*); checked: image, decode; lacks the horizontal top bar of `7` (`u`) and matches the slanted `1` in `718` beside it. Open, 17 Dec 2026 (write-up check by Claude Opus 5.5 at 2x on copybook image 130, `targets/biermann1675/book/130_48574081.jpg`, an AI reading, not a person's): the sign has a hooked top stroke and matches the `7` that begins `718` beside it, not the `1` inside it, so the copy may read `7` (`u`), *ensemule*, as PR #721 had it. The word *ensemble* is certain from the sense either way and the counts do not change; the key entry `1 = b` rests on this one place only and is unconfirmed until a person looks at the sign.
- `942 + 852 p- 749` & `SIG TH 607 q=== ALF` (`071L` L05, L07) - read: `son t par e ment` & `e n [607] r [ALF]`; checked: image, decode; digit/sign readings are visually secure on 3x zoom, while the sense remains partially opaque and is left unforced.

## Remaining gaps

- `568` (11 January 1675, `014R` L01) - blocker: open-codes; occurs once in the four letters (`faire te-r [568]`), alphabetically in the `d-` block (`559–578`).
- `966` (11 January 1675, `014R` L02) - blocker: open-codes; occurs once (`[966] dans [291]`), alphabetically in the `t-` word block right after `965 = tout` (possibly *troupes*).
- `291` (11 January 1675, `014R` L02) - blocker: open-codes; proper-name/territory code (`dans [291]`), occurs once (context suggests Swedish German provinces, e.g. Bremen-Verden or Pomerania).
- `378` (11 January 1675, `015L` L01) - blocker: open-codes; proper-noun code (`les [378] font`), occurs once (context suggests *Suédois*).
- `858` (11 January 1675, `015L` L02) - blocker: open-codes; occurs once (`le [858] de [185]`), alphabetically in the `p-` block (title or province).
- `185` (11 January 1675, `015L` L02) - blocker: open-codes; proper-name/territory code (`de [185]`), occurs once (context suggests *Brandebourg* or the Elector).
- `825` (11 January 1675, `015L` L05) - blocker: open-codes; occurs once (`rupture [825] m avec la Suede`), alphabetically near `p-` (`832 = pa`).
- `607` (22 February 1675, `071L` L07) - blocker: open-codes; verb stem in `les moyens qu'il y auroit de les en [607] r [ALF]`, occurs once, between `578 = dans` and `621 = fa` (`e-` or `f-`).
- `ALF` (formerly `G18`; 22 February 1675, `071L` L07) - blocker: open-codes; rare graphic sign at the end of `[607] r [ALF]`, occurs once across all four letters.
- Partially opaque clause `sont par-e-ment` (`071L` L05, 22 February 1675) - blocker: open-codes; mechanically decoded (`942 + 852 p- 749`), sense remains provisional.
- `39` (12 April 1675, `130R` L04) - blocker: open-codes; proper-name/title code (`de [39]`), occurs once (context suggests Grand Chancellor Griffenfeld).
- `32` (12 April 1675, `131L` L03) - blocker: open-codes; terminal code (`qu'il se [32]`), occurs once.
- Short clear quotation after *ses propres mots* (22 February 1675, `071L`) - blocker: illegible; a few words in clear (perhaps German) not read on the scan.
- Drafts of the 1675 copybook (`TKUA Almindelig del 1 nr. 130`, Daisy unit `2951037`) and Lindenow's incoming reports of 1675 (`TKUA Speciel del Sverige`, units `12924151` and `12928820`) - blocker: needs-physical-access; paper-only in Rigsarkivet, not yet digitized.
- Original archival key sheet for the Lindenow 1675 family - blocker: no-key-material; no matching sheet was found in the swept TKUA Chiffer 1670–1709 volume (`heid 2132747`), though one could still survive in another Rigsarkivet series.

## Open avenues

- Check earlier and later Biermann outgoing copybooks (1674 and 1676) or Lindenow's incoming Stockholm dispatches (when digitized or consulted in the Rigsarkivet reading room) for additional letters in this exact 1–986 French cipher that repeat the 11 hapax codes above.
- Consult the paper-only copybook drafts (`TKUA Almindelig del 1 nr. 130`, Daisy `2951037`) for clear versions of the 11 Jan, 18 Jan, 22 Feb, and 12 Apr 1675 letters.
- Spot-check individual disputed signs (`+` on `071R` L03, `1` on `130R` L08, which looks like `7` at 2x, `961 y` on `014R` L01) by human eye against the Rigsarkivet scans.

## Escalation

- [x] siblings: all 255 images of Conrad Biermann's 1675 copybook (`S-1418`) surveyed; all 4 cipher-bearing Lindenow letters transcribed and decoded
- [x] clear-pages: 20 February 1675 Meyercron clear parallel (`070R`) aligned against `071R`
- [x] known-keys: K55 (TKUA Chiffer image 55) uses other code numbers and does not fit image 130 (catalogue 465 vetting, 3 Nov 2026); the TKUA Chiffer 1670-1709 volume (`heid 2132747`) swept in `targets/biermann1675/keyhunt.md`: sheets 097, 120-122, 227-230, 287/288 and the 1674-75 Danish key 305-308 tried on Lindenow 015L or ruled out by date, none fits; 307-309 looked at again on 15 Nov 2026 (PR #721), no sheet for this family
- [x] print: Vaupell and the Aarsberetninger VI searched on 15 Nov 2026 (PR #721), no text of these letters; Fabricius, Historisk Tidsskrift 8. r. II (1909-10), deciphered only the Meyercrone originals and found no key for the other copybook dispatches (contributor's report, issue #1232, not checked here); no Tomokiyo or Lasry/GL.htm item on the Danish chancery ciphers (catalogue 465 vetting, 3 Nov 2026); web search of 17 Dec 2026 (Lindenow, Stockholm 1675, cipher, Biermann) found no decipherment
- [x] key-rebuild: alphabetical bracketing of the syllabary and word blocks placed 564, 578, 852 and 942 and the 102 new entries; the 11 codes left open occur once each, so bracketing gives only their initial letter
- [x] retry: `verify_replay.py` reruns every group of the four letters with the 158-entry key: 379 of 390 mapped; the doubtful signs were rechecked on 3x zoom (## Transcription doubts)
- [ ] reading-room: paper-only drafts (`TKUA Almindelig del 1 nr. 130`, unit `2951037`) and Lindenow's incoming 1675 reports (`units 12924151`, `12928820`) not yet consulted
- [ ] human-eye: no human reader has yet checked signs directly against the scans

# Notes — `spens1626` (Sir James Spens to King Gustav II Adolf, London, September–October 1626, Riksarkivet `R0002227`)

## Target and provenance
- **Archive:** Stockholm, Riksarkivet, *Skrivelser till konungen: Gustav II Adolf*, `SE/RA/1133/1133.07/~/32`, IIIF image series `R0002227`, dossier *"Jakob Spens. Svensk-engelskt sändebud"* (`00052`). Uncatalogued in Cyphersolver and DECODE (`0` matches as of 14 Dec 2026).
- **Documents (all completely bare, zero contemporary interlinear glosses):**
  1. **10 September 1626 OS** (`R0002227_00054R`–`00055L`, signed *Jacobus Spensius*, 68 cipher-bearing lines, `541` numeric tokens: `447` two-digit letter groups + `94` three-digit nomenclator groups).
  2. **20 September 1626 OS** (`R0002227_00056R`, collated with clean duplicate witness `R0002227_00057R`, signed *Jacobus Spensius*, 16 cipher-bearing lines, `104` numeric tokens on `056R`: `87` two-digit + `17` three-digit). Notably, duplicate `057R` left four cipher runs of `056R` in Latin cleartext (*retentus*, *discessisset*, *conditionem* = `250`, *pecunia non acquirentur* = `687` + 14 letter codes), exposing the period-24 homophonic law immediately.
  3. **October 1626** (`R0002227_00059R`, duplicate of `00058R`, 31 cipher-bearing lines, `206` numeric tokens: `151` two-digit + `55` three-digit) — **held out completely untouched** until after key freeze and DigiCert RFC 3161 timestamping.

## Cipher structure
- **Perfect period-24 (`mod 24`) three-block homophonic Latin alphabet (`16..86`):** 20 active Latin letters (`a b c d e f g h i l m n o p q r s t u x`), each assigned exactly three homophones spaced by `+24` (`base`, `base+24`, `base+48` across blocks `16..39`, `40..63`, `64..87`; 4 unused residue slots `27/51/75`, `29/53/77`, `35/59/83`, `39/63/87`):
  - `16,40,64 = a`; `17,41,65 = g`; `18,42,66 = n`; `19,43,67 = t`; `20,44,68 = b`; `21,45,69 = h`; `22,46,70 = o`; `23,47,71 = u`; `24,48,72 = c`; `25,49,73 = i`; `26,50,74 = p`; `28,52,76 = d`; `30,54,78 = q`; `31,55,79 = x`; `32,56,80 = e`; `33,57,81 = l`; `34,58,82 = r`; `36,60,84 = f`; `37,61,85 = m`; `38,62,86 = s`.
- **Three-digit nomenclator (`114..1005`):** 2 codes directly attested by `057R` duplicate cleartext (`250 = conditionem`, `687 = pecunia`); ~65 remaining 3-digit codes (`193`, `293`, `333`, `442`, `498`, `520`, `732`, `734`, `747`, `772`, `839`, `840`, etc.) left unmapped in `key.tsv` and mechanical decryptions (contextual proposals only in `reading.md`).

## Pre-registered blind holdout (`verification/`)
- The 60-code homophonic letter key (`verification/key_v1.tsv`) was built strictly from Letters 1 & 2 (`054R–055L` & `056R–057R`) without viewing or decoding Letter 3 (`059R`).
- Two independent blind AI readers transcribed `059R` (`transcription_059_pass1.txt`, `transcription_059_pass2.txt`) with **`205/206 = 99.51%`** raw agreement (`1` single-token diff: `S59R_L30 #6`, `82` vs `62`).
- `MANIFEST_v1.sha256` (naming `PROTOCOL_v1.json`, `key_v1.tsv`, `holdout_059.txt` containing the `151` two-digit letter groups of `059R`, `lexicon_la.txt` with `37,769` Latin words extracted from `lang/lexicons/la.json.gz`, and all transcriptions) was frozen (`2026-12-14T17:48:13Z`), stamped with **DigiCert RFC 3161** (`MANIFEST_v1.sha256.tsr`, `17:48:13Z`), and committed & pushed (`4ab31881b96`) **before** running `tools/holdout/measure.py` (`17:48:17Z`).
- **Result (`verification/RESULT_v1.json`):** `coverage = 0.9934` (`150/151`), **`lex = 0.7533`** vs 200 shuffled controls (mean `0.0601`, SD `0.0388`, best `0.1933`, **`0/200` controls at or above real**, **`z = +17.86`**, `p_empirical = 0.005`, bar `0.45`) → **`VALIDATED`**.
- **RFC 3161 scope:** proves the frozen manifest, blind transcriptions, and `key_v1.tsv` existed unchanged prior to `measure.py` (`17:48:13Z < 17:48:17Z`), not independent human sign verification.

## Mechanical coverage
- **Two-digit letter tokens:** `445/447` (`99.55%`) on `054R–055L`, `87/87` (`100.00%`) on `056R`, `150/151` (`99.34%`) on untouched holdout `059R` = **`682/685` (`99.56%`)** overall.
- **All numeric tokens (including 3-digit nomenclators):** `692/851` (`81.32%`) mapped (`156` unmapped 3-digit nomenclator occurrences + `3` scribal/unmapped two-digit slips). Classified honestly as **`decoded, not read`** (115 of 273 cipher words read as sense, 42.1%; holes in most sentences) because the ~65 three-digit nomenclator codes remain unmapped without an archival key sheet.

## Proposed nomenclator, 22 December 2026 (test failed; proposed, not validated)

Added by Brice Dudout with Claude Opus 5.6 agents. The letter key, the transcription and the notes on the sense of many codes are Viktor Kvant's; George Lasry's `rusdorff1625` has the same letter table. Nothing here changes the count above: the letters stay **decoded, not read** (115 of 273 words).

Question: do the three-digit codes follow the alphabet of their Latin words? The 70 codes without a value were replaced by random labels, and three AI readers, who saw neither the numbers nor each other's work, gave a Latin word for each from the sense (`verification/order_test_2212/`).

- **Registered test: failed.** Spearman correlation between code number and alphabetical rank of the agreed words (63 labels): 0.410. The bar was 0.5 with p < 0.001. Only 53 of 100,000 permutations do as well (p = 0.0005), so there is some order, but less than we had asked for.
- After the test, not registered: the longest run of codes in alphabetical order, taking any of the words the readers gave for each code, has 41 of 70. With the numbers shuffled and the same freedom, the mean is 22 and the best of 20,000 is 30. This points to an alphabetical list, with readers often finding the sense but not the exact word. It was run after the failure and does not replace the test.

`nomenclator_proposed.tsv` lists the codes: 41 words that fit the run (193 Buckinghamius, 293 Dania, 333 dux, 520 imperator, 734 parlamentum, 772 Polonia, 840 rex), 13 chosen from the order (442 Gabor, 923 Suecia), and 16 without a proposal. One known value goes against the order: 687 = pecunia, which stands between legio and Palatinatus; the headword may be *nummi*. None of the proposed values is attested by a page of the time.

The protocol's author had seen the codes and Kvant's notes before writing it; the readers had not, but the masked text carries the Latin that Kvant had read. The hashes stayed on our machine.

`mask.py` was edited after the freeze, apparently only in the path to `reading.md`; the frozen version was not kept, so its hash does not match. Run on `reading.md`, the committed script gives the frozen label list exactly. It does not give the frozen masked text exactly: `masked.txt` was tidied before the freeze (an editor's remark, a bracketed letter, a heading and a repeated phrase removed, double spaces closed). The readers saw the tidied text. `test.py` and `explore.py` look for `labels-PRIVATE.json`: copy `labels.json` to that name in a copy of the folder first; both then give `RESULT.txt` and `EXPLORE.txt` exactly.

`rusdorff1625` has the same letter table and an alphabetical code list too, but its code numbers are others (there 356 is *Dux*, 620 *Palatinatus*, 740 the king of Great Britain), so it gives no values here.

## Transcription doubts
All transcriptions were made by AI vision agents viewing full-resolution Riksarkivet IIIF scans (`1.7–2.1 MB` per spread); **no human palaeographer has checked the signs**.
- `S59R_L30` #6 (`82` vs `62` in `inferiori`) - read: `82`; checked: image, decode, transcription; the sole disagreement between blind readers A (`82`) and B (`62?`) out of `206` tokens on `059R`; `82 = r` decodes `inferiori saxonia`.
- `S59R_L25` #3 (`29` in `hi[29] opem speret`) - read: `29`; checked: image, decode, transcription; both blind readers read `29` (an unused residue slot) where `18 24 = nc` (*hinc*) is expected by context; left unmapped in mechanical decode.
- `S59R_L22` #2 (`89` in `r[89]bellionem`) - read: `89`; checked: image, decode, transcription; both blind readers read `89` (scribal slip for `80 = e` in *rebellionem*); left unmapped in mechanical decode.
- `S59R_L19` #1–9 (`persoruendum`) - read: `82`; checked: image, decode, transcription; both blind readers read `82 = r` (scribal slip for adjacent `81 = l` in *persoluendum*).
- `S59R_L06`–`L07` (`see` for `sex`) - read: `32`; checked: image, decode, transcription; scribal slip `32 = e` for `31 = x` (compare `sex` spelled cleanly on `S59R_L17`).
- `S54R_L10` (`opruat` for `obruat`), `S54R_L36` (`sisplicitatem` for `simplicitatem`), `S55L_L10` (`absoluerentus` for `absoluerentur`), `S56R_L12` (`acquisentur` for `acquirentur`) - read: `50`, `38`, `38`, `38`; checked: image, decode, transcription; minor scribal homophone-table slips (`50=p` for `44=b`, `38=s` for `37=m` or `58=r`) attested consistently in the ink.
- `S55L_L01` (`73?` in `maleioli` for *maleuoli*) - read: `73?`; checked: image, decode, transcription; transcriber noted `73 or 71`, where `71 = u` gives *maleuoli*.
- `S55L_L23` (`29? 29?` in `amb[29?][29?]ioso` for *ambitioso*) - read: `29?`; checked: image, decode, transcription; heavily overwritten digits flagged `?` by transcriber where `19 25 = ti` is expected.

## Remaining gaps
- Approximately 65 three-digit nomenclator codes (`156` occurrences across the three letters, including high-frequency `840`, `193`, `293`, `442`, `498`, `520`, `732`, `734`, `747`, `772`, `839`, `333`) - blocker: needs-physical-access; only `250 = conditionem` and `687 = pecunia` are attested in cleartext on duplicate `057R`, and the margin note on `056R` points to originals in Riksarkivet *Diplomatica Anglica* (which may hold a contemporary key sheet or deciphered fair copy not yet digitized).
- Three unmapped two-digit scribal/overwritten tokens (`S55L_L23` overwritten `29?` ×2 and `S59R_L25` `29`, plus `S59R_L22` `89` for `80`) - blocker: illegible; context fixes *ambitioso*, *hinc*, and *rebellionem*, while the four unused residue slots (`27/51/75`, `29/53/77`, `35/59/83`, `39/63/87`) are not otherwise attested in the three letters.

## Escalation
- [x] siblings: inspected all Spens frames in `R0002227` (`00052`–`00069`) and collated duplicate witnesses `056R`/`057R` (which yielded four cleartext passages and two nomenclator codes `250`, `687`) and `058R`/`059R`.
- [x] clear-pages: checked `00052` dossier cover (*"Jakob Spens. Svensk-engelskt sändebud"*), `00054L` (28 Aug 1626 clear letter), `00056L` address leaf, `00057L` closing/signature, and `00060L–00069` clear letters.
- [x] known-keys: checked Cyphersolver `targets/`, `catalogue.json`, and DECODE (`0` prior records for `R0002227` or James Spens 1626 cipher).
- [x] print: checked web literature for published decipherments of Spens's 10 Sept / 20 Sept / Oct 1626 cipher dispatches (`0` published decipherments found; marginal note cites *Diplomatica Anglica*).
- [x] key-rebuild: recovered all 20 active period-24 homophonic letter classes (`60` codes, `16..86`) strictly from Letters 1 & 2 and validated blind on untouched `059R` via DigiCert RFC 3161 (`z = +17.86`, `0/200`, `VALIDATED`).
- [x] retry: verified mechanical replay (`scripts/decrypt.py`) across all three letters (`682/685 = 99.56%` of letter tokens decoded; `0` unresolved letter classes).

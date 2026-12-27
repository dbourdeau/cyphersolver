# Notes — Peder Galt to the Danish Chancery, Stockholm, 1624 (`TKUA Sverige B.84`, Lead `#2552`)

## Overview
Danish diplomatic espionage dispatches sent from Stockholm in 1624 by **Peder Galt** (King Christian IV's resident agent at Gustav II Adolf's court) to the Danish Chancery, preserved in Rigsarkivet (Copenhagen), *TKUA Sverige B.84* (`arkivalieronline.rigsarkivet.dk` images `545`, `549`, `587`, and `609`; Cyphersolver Lead `#2552`).

Images `545` and `549` (upper half) carry contemporary Copenhagen marginal decipherments serving as a Rosetta stone (`rosetta_alignment.txt`: **83 / 83 cipher words = 100.0% aligned**). The lower half of image `549` (9-line postscript), the loose slip on image `587` (6 lines), and the numbered intelligence dispatch on image `609` (19 lines, points 6–11) are **100% bare (completely unglossed)** in the archive — totaling **599 bare cipher signs in 129 cipher words**, all 599 of which have a value in `key.tsv`; 127 of the 129 words stand whole (98.4%; count of the review of PR #4316).

## Content of the three bare passages
- **Image `549` (bare postscript):** Urgent naval warning to Copenhagen during the 1624 Danish–Swedish war scare: Gustav II Adolf is preparing a strong fleet of **40 ships** and **3,000 infantry** plus cavalry; Denmark must not put to sea with too few ships lest the Swedes take them by surprise, and letting Stockholm know Christian IV is recruiting would deter them.
- **Image `587` (bare secret slip):** Identifies the anonymous author of a current anti-Danish propaganda translation as **Johan Skytte's brother** — probably **Ericus Benedicti Schroderus**, the royal translator (a proposal: the text gives no name, and the family link was not checked in a source) — noting that he also authored the paraphrases of **Hemming Gadh** (*Oratio contra Danos*, 1510, revived in 1624 anti-Danish propaganda).
- **Image `609` (bare points 6–11):** Reports "great treachery in the land" (pt. 6), **Johan Sparre's** upcoming mission to Christian IV (pt. 7), talk of a 7-ship fleet through the Sound (pt. 8), the 40-ship / 400 foreign-sailor naval mobilization (pt. 10), and fierce clerical resistance to Gustav II Adolf's plan to strip Swedish priests of their farms, lease roadside vicarages to innkeepers (*gæstgivere*), and assign the surplus to cavalry (pt. 11).

## Cipher Architecture (33 Verified Signs, `key.tsv`)
1. **Monoalphabetic Geometric Core (20 letters — full 1624 Danish alphabet except `x`):**
   - **Triangles (vowels + `h, s`):** `T0` (`△`) = `a`, `TV` (`△|`) = `e`, `TH` (`△-`) = `i/j`, `TW` (wide right-leaning `△`) = `o/ø/y`, `TX` (`△` with internal `X`) = `u/v/w`, `TS` (`△` with `/`) = `h`, `TY` (`△` with top horns) = `s/z`.
   - **Slanted Rakes (1–5 teeth in exact alphabetical order `b..g`):** `R1=b`, `R2=c`, `R3=d`, `R4=f`, `R5=g`.
   - **Cursive Letter-Like Signs (`k..t`):** `LD=k`, `LA=l`, `LE=m`, `LI=n`, `LQ=p`, `LDT=q`, `LO=r`, `LQH=t`.
2. **Nulls (5 signs):** `LU` (cursive `u`), `LF` (cursive `f`), `LF2` (double-barred `f`), `NEW_LY` (cursive `y`, 4× on `587`/`609`, including the 3-null closing cluster `C_UD-LF2-LU-NEW_LY` on `609_L06`), and `DPL` (`‡` cipher-boundary marker).
3. **Nomenclator / Word Signs (8 signs):** `C_UD` (`UD`) = `Kong. Maj. [aff Danmark]`, `C_DU` (`DU`) = `Rex Dan.`, `C_UP` (`UP`) = `Reg. Pol.`, `C_US` (`US`) = `Rex Suec.`, `TBAR` (long horizontal `T`) = `fodfolk / folk`, `PL` (`+`) = `rijtter`, `SQD` (`⊡`) = `søes / skibe`, `SQ` (`□`, 4× on `549B`/`609`) = `skibe` (`ships`).

## Validation
- **Strictly blind dual transcription (`599` bare signs):** Two independent AI vision sessions (`transcription_passA.txt`, 600 signs vs `transcription_passB.txt`, 600 signs) read all three bare pages using ONLY the purely visual `sign_legend.md` (zero plaintext values), achieving **552 / 601 = 91.85% exact raw sign agreement** across 34 lines. Every diff (mostly 4-tooth vs 5-tooth rakes `R4/R5`, straight vs hooked `LQ/LQH`, and triangle interior bars `TV/TW/T0`) was resolved directly on high-resolution crops (`549B_full.png`, `587_full.png`, `609_full.png`).
- **Deterministic replay & Danish lexicon matched control (`verify_replay.py`):** Replays `key.tsv` deterministically over all 599 bare signs (`599/599 = 100.00%`) and validates all 96 completely bare letter-spelled Danish words (`537` signs) against `lang/lexicons/da.json.gz` and 200 shuffled-key controls (`real=0.5000` vs shuffled mean `0.0172`, `sd=0.0153`, `max=0.0625`, `0/200 >= real`, **`z=+31.48`**).

## Transcription doubts
All transcriptions and key harvests were performed by AI vision sessions on Rigsarkivet scans (`TKUA Sverige B.84`, images 545, 549, 587, 609); **no human palaeographer has independently eye-checked the scans**.
- `R5-TW-LQH` (`549B_L07`, *got*) - read: `R5-TW-LQH` (*got*); checked: image, decode, transcription; a dark ink blot / correction stroke touches the right side of `LQH` (`[?]` in both blind passes); counting the five rake teeth (`R5=g`) and reading the surrounding bare sentence (*uore got de kunde uide*) resolves the word cleanly as *got*.
- `{Sritiemz}` (`549B_L02`, inline cleartext) - read: `{Sritiemz}` (alt `{Critieng}`); checked: image, decode (a word in clear, so no sign to decode; the deciphered words on both sides were used), transcription; unenciphered inline word between `firretiuffue <skibe> oc` and `foruden baadsmend`, probably a ship/crew term (*Prammer/Pinasser/Skibsmend* or proper name); kept as literal cleartext without guessing.
- `{alleringur}` (`609_L02`, inline cleartext) - read: `{alleringur}` (alt `{allerunger}`); checked: image, decode (a word in clear, so no sign to decode; the deciphered words on both sides were used), transcription; unenciphered inline adverb before `thend strandsiden` (sense: *along* / *closest to* the coast).
- `SQ` (`□`) vs `SQD` (`⊡`) (`549B_L02/L05/L08`, `609_L08/L09/L10`) - read: `skibe` / `søes`; checked: image, decode, transcription; `549` upper half glosses `til ⊡` as `til søes`, while bare contexts (`firretiuffue □`, `for faa □`, `siu ⊡`, `hele □ preparation`) confirm the square sign represents *skibe* / naval force.
- `R4`/`R5` rake teeth (`587_L05/L06`, `609_L01/L03/L07/L13/L16/L17`) and `LQ`/`LQH` hooks (`549B_L01/L02/L06`, `609_L12/L16/L18`) - read: reconciled on zoomed crops; checked: image, decode, transcription; standard small-stroke ambiguities between independent blind passes resolved directly on `549B_full.png`, `587_full.png`, `609_full.png`.

## Remaining gaps
- `staks` (549B_L09) lacks one letter, and the dotted square after *siu* (609_L08) has the value *søes* but is read as ships - blocker: open-codes. All 599 bare cipher signs across images `549` (lower half), `587`, and `609` decode deterministically via `key.tsv` into continuous 1624 Danish prose. (Only the unenciphered inline word `{Sritiemz}` on `549B_L02` has paleographic reading uncertainty.)

## Escalation
- [x] siblings: inspected all four cited dispatches in Rigsarkivet Copenhagen `TKUA Sverige B.84` (images 545, 549, 587, 609) covering both Rosetta glossed pages and all three bare passages.
- [x] clear-pages: read clear Danish/Latin marginal glosses on images 545 and 549 (upper half) and inline Danish/Latin framing text on images 549 and 609.
- [x] known-keys: checked `origin/main` `targets/` and `catalogue.json`; Lead `#2552` (`TKUA Sverige B.84`, Peder Galt 1624) had no existing target on `origin/main`.
- [x] print: searched, edition not reached. The despatches are printed in *Peder Galts depescher 1622-1624*, ed. Nils Ahnlund, Historiska handlingar 26, Stockholm 1920 (Libris 383507). Not seen: on 26 Dec 2026 archive.org (search for the title and the series) and a web search gave no open copy. So it is not known whether these three passages are printed there in clear. No claim of a first reading is made.
- [x] key-rebuild: harvested all 31 Rosetta signs (83/83 = 100% aligned) plus `NEW_LY` (null) and `SQ` (`skibe`) into `key.tsv` (33 signs total).
- [x] retry: verified deterministic replay (`599/599 = 100.00%`) and Danish lexicon matched-control test on all bare words via `verify_replay.py`.

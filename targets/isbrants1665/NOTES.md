# Johan Isbrants (Stockholm) to Johan de Witt, June 1665 (Nationaal Archief 3.01.17, inv. 2029)

Status: read in part (24 June 1665 read in full, 22 of 22 cipher words; 3 June 1665 read in part, 23 of 27 cipher words; combined 45 of 49 cipher words, 91.8%; 25 December 2026).

**AI-reviewed only.** Craig Vander Galien directed the project and has not yet checked these scans or readings by eye. Figures were checked internally by Gemini 4 Carbon (blind on 19 cut-outs) and Claude Opus 5.6 (on `VC01`, `VC02`, and `2030:0015L`).

Johan Isbrants's first two private dispatches from Stockholm to Johan de Witt (`inv. 2029:0003L`, 3 June 1665; `inv. 2029:0005L`, 14/24 June 1665) stand completely bare on the manuscript (zero interlinear or marginal glosses on the 5000 px color scans). Both use Isbrants's 1665–1666 five-column cipher table (`Tables 33–37` on `1–4` and `8–31` plus a shared `200–603` nomenclator), but in June 1665 Isbrants mixed letters from all five columns as interchangeable homophones **without writing column indicators**, creating an accidental 5-way polyphonic cipher that De Witt's chancery left unglossed.

| document | shelfmark | cipher words read / all | holes | share | state |
|---|---|---:|---:|---:|---|
| `1665-06-24` (14/24 June 1665) | `3.01.17 inv. 2029:0005L` | 22/22 | 0 | 100.0% | read |
| `1665-06-03` (3 June 1665) | `3.01.17 inv. 2029:0003L` | 23/27 | 4 (`551`, `568`, `18`/`15`, `ratific[...]atie`) | 85.2% | read in part |

## The system and the key

- **Five-table cipher (`key.tsv`, 153 strictly gloss-attested entries):** Tables `33` (23 letters), `34` (21), `35` (22), `36` (21), `37` (21), plus 45 three-digit nomenclator codes (`204–603`), all extracted directly from full-size color scans of Isbrants's glossed sibling letters (`inv. 2029:0011–0031`, `inv. 2030:0006–0132`).
- **Attestation of the indicatorless mixed-column mechanism:** On Isbrants's contemporarily glossed letter of 12/22 July 1665 (`inv. 2029:0012R–0013L`), where column indicators are still omitted, 10 of 10 non-Table-33 letters hit exact glossed entries in Tables `34–37` (exact `p = 3.54e-09`), before Isbrants adopted explicit `33:`–`37:` column indicators by December 1665 (`inv. 2029:0031L–R`).
- **Sealed post-freeze held-out test:** On `3.01.17 inv. 2030:0136L` (opened once after freezing `key.tsv`), the frozen key scored `66/67` exact words (`98.51%`; `67/67` semantic, single spelling variant *hyr* vs *hier*), `343/347` characters (`98.85%`; `0/1,000` shifted keys beat real), and `1/1` nomenclator (`252 = Bremen`).
- **Polyphonic caveat:** Because each sign in `8–31` maps to 4–5 glossed letters when column indicators are omitted (`1–4` map uniquely to `a`), individual spelled readings rely on 17th-century Dutch vocabulary and context rather than a 1-to-1 bijection. On `1665-06-24`, `van elucidatie`, `advys van Amsterdam`, `als`, and `van` are uniquely forced `#1` by an unbiased DBNL 17th-century Dutch word-lattice decoder (`Terlon` is `#2`, uniquely forced by `ambassadeur ___ heeft mij van Coppenhagen geschreven`; `als het selve houden` is `#3`, uniquely forced by the parallel `wil liever oorlogh als ...` clause).
- **Clear-copy audit:** No clear copy found in Fruin/Kernkamp/Japikse, Scheurleer Vols. 1–6, Thurloe, *Urkunden* Vols. 7–8/11–12, or sampled spreads of `1.01.02 inv. 11133–11134`; `1.01.02 inv. 7177`, `inv. 12585.43`, Aitzema Vol. 5 (1665), and Japikse (1900) could not be checked online.

## Checks

- **Internal blind figure check (25 Dec 2026, Gemini 4 Carbon + Claude Opus 5.6):**
  - `1665-06-24` (`0005L`): all `74/74` figures in lines L18–L26 (including the two pre-key flagged ones `13`, `18`) and P1–P2 agreed one-for-one with the pre-key blind lock -> stays **`22/22`** (`100.0%`).
  - `1665-06-03` (`0003L`): gained `307` (`Sweden`, originally flagged `309?`), `28,10,18,21,20,30` (`willen`), and `28,27,24,15,12,19` (`weeren`); **lost** `560` (`correspondentie`), which both models confirmed is **`568`** (open `8`, unglossed, so counted unread); `551`, `18`/`15` before `om volgens`, and `ratific[BLOT]atie` remain unread -> **`23/27`** (`85.2%`).
- **Key replay (`docs/_replay.py isbrants1665 --check`):** reproduces both dispatches against `key.tsv` with `POLYPHONY` declared and 0 unmarked differences.
- **Polyphonic-aware DBNL word-lattice controls (1,000 nulls each):**
  - Control A (1,000 independent cyclic shifts of Tables `33–37`): `0/1,000` beat real on `1665-06-24` (`z = +5.64`, `p = 0.001`), `1665-06-03` (`z = +4.45`, `p = 0.001`), and combined (`z = +5.97`).
  - Control C (1,000 vowel-preserving random permutations keeping exact polyphonic set sizes and `1–4` as one vowel): `0/1,000` beat real on `1665-06-24` (`z = +5.88`), `1665-06-03` (`z = +4.42`), and combined (`z = +6.22`).
- **Standard `docs/_validate.py isbrants1665 --write`:** records `not applicable` automatically because the system is polyphonic (`>10%` of read tokens off their sign's single commonest value).

## Transcription doubts

- `13` (`1665-06-24` P3 seq 16, `2029:0005L` L19) - read: `13` (`e` in `ryxcancelaer`); checked: image, decode, transcription; pre-key lock flagged `13_or_18?`, confirmed `13` by internal blind check (Gemini 4 Carbon) on enlarged crop.
- `18` (`1665-06-24` P5 seq 28, `2029:0005L` L20) - read: `18` (`l` in `als`); checked: image, decode, transcription; pre-key lock flagged `18_or_10?`, confirmed `18` by internal blind check (Gemini 4 Carbon).
- `307` (`1665-06-03` P1 seq 12, `2029:0003L` L09) - read: `307` (`Sweden`); checked: image, decode, transcription; pre-key lock flagged `309_or_307_or_305?`, settled as `307` by internal blind check against same-hand `307` control.
- `28,10,18,21,20,30` (`1665-06-03` P7 seq 47–52, `2029:0003L` L14) - read: `28, 10, 18, 21, 20, 30` (`willen`); checked: image, decode, transcription; pre-key lock had `20, 10, 10[?], 21, 20, 30`; internal blind check confirmed Isbrants's open-top `8` in `28` and `18`.
- `28` (`1665-06-03` P9 seq 93, `2029:0003L` L19) - read: `28` (`w` in `weeren`); checked: image, decode, transcription; pre-key lock read `20`; internal blind check confirmed open-top `8` (`28`).
- `568` (`1665-06-03` P8 seq 70, `2029:0003L` L18) - read: `568` (unread hole `[...]`); checked: image, decode, transcription; pre-key lock flagged `560_or_568?`; internal blind check (Gemini 4 Carbon and Claude Opus 5.6) confirmed open `8` (`568`), distinct from the closed `0` of glossed `560 = correspondentie` on `2030:0015L`, so `568` stays unread.
- `18` or `15` (`1665-06-03` P2 seq 32, `2029:0003L` L11 before `om volgens`) - read: unread hole `[...]`; checked: image, decode, transcription; blind reader read `18`/`15` and did not confirm cursive clear `is`, so kept unread.
- `BLOT` (`1665-06-03` P9 seq 82, `2029:0003L` L18) - read: unread hole `ratific[...]atie`; checked: image, decode, transcription; physical ink blot obliterates one token between `22` (`c`) and `2` (`a`).

## Remaining gaps

- `1665-06-03` P5 `551` - blocker: open-codes; no contemporary gloss found in `3.01.17 inv. 2029–2030`.
- `1665-06-03` P8 `568` - blocker: open-codes; blind check confirmed `568` (open `8`), which has no contemporary gloss in `inv. 2029–2030` (`560 = correspondentie` has a closed `0` on `2030:0015L`).
- `1665-06-03` P2 seq 32 (`18` or `15` before `om volgens`) - blocker: illegible; internal blind reader could not confirm whether the mark is cursive `is` or a cipher figure `18`/`15`, so held open.
- `1665-06-03` P9 seq 82 (`ratific[...]atie`) - blocker: illegible; physical ink blot obliterates one token on `2029:0003L` L18.

## Escalation

- [x] siblings: all glossed sibling letters in `3.01.17 inv. 2029–2030` inspected on native 5000 px scans to build the 153-entry key and verify the mixed-column mechanism on `2029:0012R–0013L` and the sealed control `2030:0136L`.
- [x] clear-pages: checked `inv. 2029–2030` and sampled `1.01.02 inv. 11133–11134`; `1.01.02 inv. 7177` and `12585.43` are undigitized.
- [x] known-keys: checked `beuningen1653`, `nieupoort1655`, `beuningen1666`, and `ysbrandts` April 1666 sliding alphabet; Isbrants's June 1665 letters use his own 5-column table `33–37`.
- [x] print: searched Fruin/Kernkamp/Japikse, Scheurleer Vols. 1–6, Thurloe, and *Urkunden* Vols. 7–8/11–12 (Aitzema Vol. 5 and Japikse 1900 noted as unchecked offline).
- [x] key-rebuild: all 5 letter columns (`108` entries) and `45` nomenclator codes rebuilt from full-size color glosses; `551` and `568` never occur glossed in `inv. 2029–2030`.
- [x] retry: all 19 doubtful spots and controls re-checked blind by Gemini 4 Carbon and Claude Opus 5.6; remaining 4 gaps on `1665-06-03` are open codes, blot, or ambiguous stroke.

## Files

- `key.tsv`: 153 strictly gloss-attested entries across Tables `33–37` and `NOM`.
- `transcription.txt`: cipher passages for `1665-06-24` and `1665-06-03`.
- `decryption.txt`: mechanical polyphonic letter sets per token.
- `reading.md`, `translation.md`: Dutch reading (`⟦...⟧` cipher markup) and English translation.
- `replay.py`, `replay.tsv`, `replay.json`: mechanical replay with declared 5-table `POLYPHONY`.
- `validation.tsv`: token-by-token pairs file (`docs/_validate.py` marks polyphonic `not applicable`).
- `PRIOR_ART.md`, `profile.json`: prior-art audit and structured record.

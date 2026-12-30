# Ernesto Madero to José Yves Limantour, Paris Western Union Telegram of 1 October 1911 (Catalogue 10757)

Status: read (existing decipherment 19.89; Caesar +10 signature `OBXOCDY WKNOBY` = `ERNESTO MADERO` 13/13 exact).

[Spanish reading](reading.md) · [English translation](translation.md) · [Aligned key & Caesar signature](key.tsv) · [Prior art](PRIOR_ART.md)

## Catalogue Date & Sender Correction

Both the Paris postmark on `CDLIV.2a.1910.19.90.0001.jpg` (`PARIS 75 R. LAPEROUSE 1 8bre 11`) and the contemporary docket on `19.89.0001.jpg` (`Recibido, París 1º 8bre 1911`) establish the date as **1 October 1911** (the day of Francisco I. Madero's presidential election, French `8bre` = *octobre*, misread in the CEHM synopsis as April/8). Mexico's acting Finance Minister **Ernesto Madero** asks former Finance Minister **José Yves Limantour** in Paris to defer his reappointment to the Board of Directors of the *Ferrocarriles Nacionales de México* (*Ferronales*, code `8741 6683`) until the following year to prevent revolutionary factions from using it as a pretext for personal attacks.

## Remaining gaps
- Contemporary decipherment `pretensiones (?)` (C03-C04, groups 9925 07 CUSPARIOS LECADORE GUISANTE 9222 MUSLO CORCHERO, between clear HE and EL) - blocker: no-key-material; marked with `(?)` on contemporary decipherment sheet 19.89, and the commercial/private codebook is not held.
- Contemporary decipherment blank `deplorando ( ? )` (C05–C06 tape group `LLOVISENA` / `PONDA` / `DISRTIDO` span) - blocker: no-key-material; left blank on contemporary decipherment sheet 19.89, cannot be filled without the underlying codebook.

## Transcription doubts
- `DILUCOON` / `DILUCION` (C01 / C04) - read: `DILUCOON` (C01) and `DILUCION` (C04) as typed on tape 19.90; checked: image, decode.
- `GNISANTE` (C04) - read: `GNISANTE` (garbled variant of `GUISANTE` in C04); checked: image, decode.
- `MOLLETTE` (C05) - read: `MOLLETTE` (double-T variant of `MOLLETE` in C01/C04); checked: image, decode.
- `DISRTIDO` (C06) - read: `DISRTIDO` (garbled telegraph codeword on tape 19.90); checked: image, decode.
- `LLOVISENA` (C05) - read: `LLOVISENA` (telegraph codeword on tape 19.90); checked: image, decode.
- `CUDORICO` (C06) - read: `CUDORICO` (darker, re-typed codeword on tape 19.90); checked: image, decode.
- `OBXOCDY WKNOBY` (C07 signature) - read: `OBXOCDY WKNOBY` (`ERNESTO MADERO`, 13/13 exact under Caesar +10; fourth letter is `O`, not `C`); checked: image, decode.

## Escalation
- [x] siblings: checked neighbouring archival records and related Cyphersolver targets (`PRIOR_ART.md`).
- [x] clear-pages: checked all clear headers, marginalia, and contemporary print/glosses on the scans.
- [x] known-keys: checked published/sibling keys and historical reference tables.
- [x] print: checked published editions and catalogue prior art (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and statistical controls (`control.py`).
- [x] retry: re-checked ambiguous glyphs/characters against enlarged scan crops.
- [x] physical: none (read in full).

## Independent verification (29 December 2026)

Independent blind verification by Jakub Frąckiewicz (`kubafracek`) with Gemini (Antigravity) against fresh downloads of all three CEHM-Carso viewer JPEGs (`CDLIV.2a.1910.19.90.0001.jpg`, `19.90.0002.jpg`, and contemporary translation `CDLIV.2a.1910.19.89.0001.jpg`), read before opening `transcription.txt` or `reading.md`:

- **Western Union tape (`19.90.0002.jpg`) & Paris envelope (`19.90.0001.jpg`).** All 78 tokens across clauses `C01`–`C07` (including every tape spelling variant `DILUCOON`, `GNISANTE`, `LLOVISENA`, `MOLLETTE`, `DISRTIDO`, inked-over `CUDORICO`, `CONSUNO`, `PONDA`) match `transcription.txt` exactly. Zoomed crop of `C07` confirms `OBXOCDY WKNOBY +` (the fourth letter is a full oval `O`, lighter on the right stroke, clearly distinct from the adjacent open `C`), decoding 13/13 to `ERNESTO MADERO` under Caesar +10. Zoomed postmark crop confirms `PARIS 75 R. LAPÉROUSE 13.35 1 8bre 11` (1 October 1911) and address tape `LIMANTOUR 16 CLARE DES ETATS UNIS PARIS`.
- **Contemporary translation (`19.89.0001.jpg`).** Matches `reading.md` word for word, including `dirijido á Limantour`, superscript `(?)` above `pretensiones`, the blank `deplorando ( ? )`, signature `Ernesto Madero.`, and docket `Recibido, París 1º 8bre 1911`.
- **Script & control reproduction (`python -B`).** `control.py` reproduced identically (`real=13/13 vs null=0.4972±0.9279 (max=7), z=13.47, exceedances=0/5000`); `replay.py` reproduced identically (`7 tape clauses & Caesar +10 signature replayed cleanly. Checksums match.`). Existing transcription, key, and reading files are left untouched.


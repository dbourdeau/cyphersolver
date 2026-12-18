# Catalogue 11062: Giuseppe Mazzini to Giuseppe Nathan, 24 May 1870 (printed 1868 in vol. LXXXVII)

Status: **read** — 26 of 26 cipher words read with nothing supplied (`0` holes, `0` silent or marked emendations); 117 of 117 cipher numbers reproduce the reading's letter exactly (`1.000`).

## What it is and resolution of the two-printing date conflict

The *Edizione Nazionale* prints this letter twice from two independent witnesses without cross-reference or decipherment:
1. **Vol. LXXXVII (*Epistolario* LIV), letter `VMMMDCCXXXIV`, pp. 95–96** (PDF leaves `n92–n93`), from a copy held by the R. Commissione addressed `"Herr J. Nathan"`, editorially bracketed `[Londra], 24 maggio [1868]`, *a Zurigo*.
2. **Vol. LXXXIX (*Epistolario* LVI), letter `VMMMMCXCI`, pp. 194–195** (PDF leaves `n207–n208`), from the autograph in the Museo del Risorgimento di Roma (Fondo E. Nathan, without address), editorially bracketed `[Genova], 24 maggio [1870]`, *a Lugano* (omitting the postscript *"Ho ricevuto il libro e le linee materne nel giornale"*).

Deciphering all 26 cipher groups resolves the date and route ambiguity noted in `catalogue.json`:
- The cipher uses the exact 10-line Byron *Childe Harold* III.1 key active in Mazzini's April–July 1870 correspondence with Sara Nathan at Lugano (`targets/mazzini1870`).
- Mazzini warns Giuseppe ("Joe") Nathan not to accept command of the volunteer band organized by friends in Switzerland because Mazzini needs him elsewhere, suggesting **Cecchi** (*Cech.*) or **Barbieri** (*Barb.*) or another military officer (*mil.*) as commander (*capo*) instead, instructing Nathan to stand ready to depart at Mazzini's notice arriving on **the 28th** (*il ventot[to]*), and insisting that the crossing (*moss[a]*) must not take place until **after** the rising of the **internal bands** (*dop[o] moss[a] di band[e] intern[e]*), expected within days (*tra giorn[i]*).
- Historically, five days after 24 May 1870, Giuseppe Nathan led the republican band from Lugano across the frontier into Val d'Intelvi (31 May 1870) against Mazzini's warning—the exact event Mazzini laments in June 1870 (`vol. LXXXIX`, p. 221: *"alcune, come quella di Lugano, contro il mio consiglio"*). Thus **24 May 1870 (Genoa → Lugano)** is the true date.

## Page-image verification and witness collation

1. **Page-image verification of `g01` (`V.1.5.II.4.5.11.IV.2.17.`)**: DJVU OCR of vol. LXXXVII misread the internal Roman numeral `II` as Arabic `11` (`V.1.5.11.4.5.11.IV.2.17` → `bipwipno`). Direct inspection of the original page scans of **both** vol. LXXXVII p. 95 (`n92`) and vol. LXXXIX p. 195 (`n208`) confirms that both print serifed Roman **`II.4.5.11`**, yielding `bisogno` with zero edits.
2. **10-line split-hemistich layout (`X.7`)**: 19th-century Murray editions split verse 5 at the mid-line dash (`V: But with a hope.—`, `VI: Awaking with a start,`), shifting verses 6–9 to `VII`–`X` (`X.7` = `b` in *Albion's*, giving `barb.` in `g08`).
3. **Cross-group line persistence**: `g25` (`6.8.5.` → `tra`) and `g26` (`30.29.26.8.19.` → `giorn.`) inherit line `VII` from the end of `g24` (`VIII.30.23.VII.5.20.` → `acad.`).
4. **Superiority of the vol. LXXXVII numeric text**: While vol. LXXXVII pp. 95–96 decodes cleanly across all 26 groups (`117/117` numbers, noting only a missing period space in `I 11` of `g06` `II.11.10.I 11.34.7.22.13` → `guidare`), the vol. LXXXIX p. 195 typesetting introduces eight corruptions (`g06` `I.24` dropping `.11`; `g12` `12.3` for `12.13`; `g13` `1.15` for `1.18`; `g15` `III.20.18.19.20.VII.13.29.9`; `g16` `VIII.` for `VII.`; `g19` `II.21` for `II.11`; `g22` `V.1.18` for `V.1.8`; `g23` dittography `.1.3.19.6.1.3.19.6`; `g26` `del 29.26.8.19` dropping `30.`).

## Verification

- `replay.py`: 26/26 groups and 117/117 cipher numbers match `decryption.txt` character-for-character (`0` edits).
- `control.py` (independent 16th-century Italian character-bigram model, zero hardcoded answer words, 2,000 line-wise shuffles): real = `-2.4881` vs. shuffles mean `-4.0763`, max `-3.0967`, `z = +5.55`, `0/2000` shuffles `>=` real (`p < 0.00050`).

## Remaining gaps

- None (`0` holes; all 26 cipher groups and all 117 numbers read cleanly).

## Transcription doubts

- `g06`: Vol. LXXXVII p. 95 prints `I 11` with a space instead of a period (`II.11.10.I 11.34.7.22.13` → `guidare`); unambiguous in context and layout.
- `g15`: `giungev.` (Mazzini's abbreviated form of *giungervi* / *giungevi*) and `g24`: `acad.` (*accadere*, single `c`) reflect Mazzini's own orthography/abbreviations marked by `, etc.` in the printed edition.

## Escalation

- None required; the letter is read in full from both printed witnesses. Inspecting the autograph in the Museo del Risorgimento di Roma (Fondo E. Nathan) would only serve to confirm whether the 8 corruptions in vol. LXXXIX are 1940s printer errors.

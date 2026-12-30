# Jacob Egloff's calligraphic cipher alphabet and motto in München, BSB, Cgm 4200, f. 23r (c. 1519)

Status: already solved (6 of 6 Early New High German words, 30 of 30 cipher signs = 100.0% exact mechanical replay: *Rechte treu ist selzam. Iacob Egloff.*). Key alphabet is given directly above the ciphertext on folio 23r, accompanied by a later faint pencil transcription in the right margin and printed in Karin Schneider's catalogue of the Bayerische Staatsbibliothek Munich.

Open digital facsimile via Bayerische Staatsbibliothek München (MDZ): `urn:nbn:de:bvb:12-bsb00130106-1`, f. 23r (`bsb00130106_00051`).

## How the cipher works

At the foot of folio 23r, directly beneath a German surgical recipe for staunching synovia (*Das glidwasser zu verstellenn*), writing master Jacob Egloff draws a **23-glyph invented calligraphic monoalphabetic substitution alphabet** arranged in two rows (`a b c d e f g h i k l m n` on row 1, `o p q r s t u v w z` on row 2; omitting `j, x, y`) with tiny brown Latin key letters written beneath each symbol. Immediately below the chart, he writes a six-word German proverb and his own signature in the same invented glyphs (30 cipher signs across 6 words, attesting 16 of the 23 chart glyphs with zero contradictions).

Worked line (first four words, 19 signs):

```
Cipher:  R_Y E_B C_BRK H_LOOP T_H E_B / T_H R_Y E_B U_V / I_T S_BAR T_H / S_BAR E_B L_V Z_ZIG A_ARCH M_E
Plain:   R   e   c     h      t   e     t   r   e   u     i   s     t     s     e   l   z     a      m
```

Signature line (two words, 11 signs):

```
Cipher:  I_T A_ARCH C_BRK O_SQ B_C / E_B G_TAIL L_V O_SQ F_S F_S
Plain:   I   a      c     o    b     E   g      l   o    f   f
```

## Statistical evidence

In `control.py`, the 16 cipher glyphs attested in the motto and signature (`30` signs across `6` words) are tested against **2,000 random 16-letter monoalphabetic bijections** into the 23-letter chart alphabet (deterministic seed = 1519):

- **`repo lang/lm (de-1500s)`:** spaced score `-2.6623` vs random mean `-7.0762`, sd `0.7399`, **`z = +5.97, p = 0.0005`** (`0/2,000` random keys beat it); continuous score `-4.3227` vs random mean `-7.6480`, sd `0.7343`, **`z = +4.53, p = 0.0005`** (`0/2,000`).
- **Standalone disjoint German bigram fallback:** spaced `z = +2.42, p = 0.0030` (`5/2,000`); continuous `z = +2.35, p = 0.0055` (`10/2,000`).

## What was happening

München, Bayerische Staatsbibliothek, **Cgm 4200** is an early 16th-century Bavarian-Austrian *Schreiblehrbuch für Kanzleischriften* (chancery writing manual, 25 paper leaves, watermark Briquet type 3471 attested in Vienna 1519), opening on f. 1r with the title *Hie in diesem buechl werden clärlich erfunden die zug aller canntzleyschen geschriften* and containing calligraphic specimens, mirror writing, gold-ink recipes, and a styptic recipe. The enciphered signature on f. 23r identifies the compiler and scribe as **Jacob Egloff** (possibly the *Jacobus Eglof de Landsperg* matriculated at the University of Ingolstadt on 20 June 1472, as noted in the BSB catalogue), demonstrating a bespoke chancery cipher script as part of his repertoire of writing arts.

## Files

- `transcription.txt`: sign-level diplomatic transcription of the 6-word motto and signature on f. 23r (30 signs).
- `key.tsv`: full 23-glyph calligraphic cipher alphabet transcribed from the key chart on f. 23r.
- `decode.py`: standard-library decoder (`--check` regenerates `decryption.txt` and verifies `reading.md`).
- `decryption.txt`: unedited mechanical output of `key.tsv` on `transcription.txt`.
- `reading.md`: diplomatic Early New High German reading (`Rechte treu ist selzam / Iacob Egloff`).
- `translation.md`: modernized German and English translation.
- `replay.py`: adapter for `docs/_replay.py`.
- `control.py`: 2,000-random-key monoalphabetic statistical control.
- `profile.json`: machine-readable target profile.

## Transcription doubts

- `R_Y` (Word 1 pos 1) - read: `R`; checked: enlarged crop of `bsb00130106_00051`, key chart row 2 pos 4, decode. The opening glyph of *Rechte* is drawn larger with a calligraphic top-left flourish as a capital version of chart `r` (`R_Y`, matching unadorned `R_Y` in *treu* pos 2).
- `I_T` (Word 5 pos 1) - read: `I` (for *Jacob*); checked: enlarged crop of `bsb00130106_00051`, key chart row 1 pos 9, decode. Because the 23-letter chart merges `i/j` under `I_T`, *Iacob* begins with the same tall `T`-shaped glyph as *ist*.

## Remaining gaps

None; all 6 words (30 of 30 cipher signs) reproduce mechanically at 100.0%.

## Prior art

- Key alphabet written directly above the ciphertext on f. 23r by Jacob Egloff himself (c. 1519), with a later faint pencil gloss (*Rechte treu ist selzam / Jac. Egloff*) in the right margin.
- Printed in Karin Schneider's catalogue of the German manuscripts of the Bayerische Staatsbibliothek München (*Die deutschen Handschriften der Bayerischen Staatsbibliothek München*, Cgm 4001–5247; reflected in Handschriftenportal description `HSP-db568767-8fb7-36ff-b6d3-6611296222e5`): *"darunter Geheimalphabet, in dieser Schrift nachfolgend Rechte treu ist selzam. Jacob Egloff."*
- Searched upstream `targets/`, `catalogue.json`, `results.json`, and open pull requests; no earlier repository entry found. We welcome corrections or earlier citations.

## Images checked

Open BSB Munich facsimile `bsb00130106_00051` (f. 23r, `1400 x 1890 px`, `urn:nbn:de:bvb:12-bsb00130106-1`), inspected via full-page and zoomed grayscale crops of the 23-glyph alphabet chart and the 6-word cipher inscription.

## Provenance and licence

Sign-level transcription, 23-glyph key table, scripts, statistical control, reading, notes, and translation by Andrew Beling (`ajbeling`), with AI agents, released under CC BY 4.0. Source facsimile viewed via Bayerische Staatsbibliothek München (no image committed).

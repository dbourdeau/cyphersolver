# Catalogue 11051–11057: Seven cipher letters of Giuseppe Mazzini to Giovanni Zugni (1863)

## Summary
- **Method:** Key recovered ciphertext-only by searching Italian poetry corpora with per-line length bounds and trigram/crib scoring.
- **Key:** **Giovanni Berchet, *Il Rimorso* (*Romanze*, 1824), stanzas I–III (lines 1–20)**, *"Ella è sola, dinanzi le genti..."*.
- **System:** Mazzini's standard verse-index cipher (Roman numeral = line 1..20, Arabic numbers = 1-based letter positions, letters only, accents dropped, `j` = `i`). A bare Arabic start continues the active Roman line (e.g. `11057_B15` `7.11.15.6.IV.11.7.15.1` continues line `III` -> `dipe` + `rego` = `diperego`).
- **Verification (`control.py`):** 52/54 checkable cipher groups match expected Italian words/stems exactly (the two 1-letter differences are `11056_A3` `V.5.7.13.15.23.6` = `friule` vs. `11052_C5` `V.5.7.13.15.23.17` = `friulj` = `Friuli`, and `11051_G1` `I.6.2.11` = `sli` vs. `sei` before `mesi`). In `11051_G4` (`mezzi`), the printed edition sets Arabic `2.` for Roman `II.`. Across 2,000 per-line letter shuffles (seed `20261218`), max score is `3/54`, and `0/2000` reach the real key.
- **Coverage:** 53/56 total printed groups read cleanly (`94.6%`); 3 remain partially open/corrupt (`11057_B7` `I.5.7.20.1` -> `eoee`, `11053_D6` `IV.15.4.2.11` -> `gisr` after `via`, `11054_E1–E2` `III.14.3. II.9.10.4.7.11` -> `mazzamo`). Bare numbers (`2.`, `3.`, `34.`, etc.) are Mazzini's separate person/place number code and are left unread.

## Historical Note: `morte — diperego — con sentenza` & the 34-Day Trail (11057, 11051, VMMCXV)
- **26 July 1863 (`11057` / `VMMXXXIII`, vol. LXXIV p. 333):** `III.14.8.20.25.2. — 7.11.15.6.IV.11.7.15.1. — con II.1.8.6.26.13.23.9.4` decodes letter-for-letter to `morte — diperego — con sentenza` (*"death — of Perego — with a sentence"*), followed by *"come in var, sav, etc. Getto l'idea. La credete fattibile?"*.
- **10 September 1863 (`11051` / `VMMLXXXVII`, vol. LXXVI p. 64):** In the postscript, Mazzini returns to the subject in cipher: *"Malgrado le difficoltà ch'io riconosco, pensate sempre a `V.14.2.7., etc.` [= **per.** / Perego]."*
- **5 October 1863 (`VMMCXV`, vol. LXXVI pp. 104–105, clear text to Zugni, 9 days before Perego's death):** Mazzini closes in clear text: *"Non dimenticate l'affare speciale di che sapete: veder di trovare chi studii le abitudini, i luoghi, il modo."* (*"Do not forget the special matter you know of: see about finding someone to study the habits, the places, the method."*)
- **14 October 1863:** **Pietro Perego** (Milan, 11 Dec 1830 – Verona, 14 Oct 1863; *Dizionario Biografico degli Italiani*, vol. 82, 2015)—a former 1848 Mazzinian who had defected to the Austrian side as editor of the pro-Austrian *Giornale di Verona* / *Gazzetta di Verona*—was found dead in Verona amid contemporary rumors of poisoning.
- These letters alone do not establish whether Mazzini's network actually carried out Perego's death, but together they document the progression of Mazzini's proposal from July through 5 October 1863.

## Files
- `KEY_TEXTS.md`: 20-line Berchet key text (verified against Internet Archive `bub_gb_AOpQLqNFJ-oC`, pp. 57–58).
- `key.tsv`: 127 used `(line, position)` coordinates mapped to plaintext letters.
- `texts/tokens_all.txt`, `transcription.txt`, `decryption.txt`: transcribed groups and unedited key output.
- `decode.py`: standalone reproducible decoder (`python decode.py`).
- `control.py`: 2,000-shuffle statistical control test (`python control.py`).
- `reading.md`, `translation.md`: Italian passages and English translation.
- `sources.tsv`: catalogue IDs 11052–11057, dates, volumes, and archive.org PDF page links.

# Catalogue 11052–11057: Six cipher letters of Giuseppe Mazzini to Giovanni Zugni (1863)

## Summary
- **Method:** Key recovered ciphertext-only by searching Italian poetry corpora with per-line length bounds and trigram/crib scoring.
- **Key:** **Giovanni Berchet, *Il Rimorso* (*Romanze*, 1824), stanzas I–III (lines 1–20)**, *"Ella è sola, dinanzi le genti..."*.
- **System:** Mazzini's standard verse-index cipher (Roman numeral = line 1..20, Arabic numbers = 1-based letter positions, letters only, accents dropped, `j` = `i`). A bare Arabic start continues the active Roman line (e.g. `11057_B15` `7.11.15.6.IV.11.7.15.1` continues line `III` -> `dipe` + `rego` = `diperego`).
- **Verification (`control.py`):** 43/44 checkable cipher groups match expected Italian words/stems exactly (the 1-letter difference is `11056_A3` `V.5.7.13.15.23.6` = `friule` vs. `11052_C5` `V.5.7.13.15.23.17` = `friulj` = `Friuli`, where `6` vs `17` is a single-digit typo). Across 2,000 per-line letter shuffles (seed `20261218`), max score is `3/44`, and `0/2000` reach the real key.
- **Coverage:** 43/46 total printed groups read cleanly (`93.5%`); 3 remain partially open/corrupt (`11057_B7` `I.5.7.20.1` -> `eoee`, `11053_D6` `IV.15.4.2.11` -> `gisr` after `via`, `11054_E1–E2` `III.14.3. II.9.10.4.7.11` -> `mazzamo`). Bare numbers (`2.`, `3.`, `34.`, etc.) are Mazzini's separate person/place number code and are left unread.

## Historical Note: `morte — diperego — con sentenza` (11057, 26 July 1863)
- In letter `11057` (`VMMXXXIII`, 26 July 1863, vol. LXXIV p. 333), the cipher sequence `III.14.8.20.25.2. — 7.11.15.6.IV.11.7.15.1. — con II.1.8.6.26.13.23.9.4` decodes letter-for-letter to `morte — diperego — con sentenza` (*"death — of Perego — with a sentence"*), followed by *"come in var, sav, etc. Getto l'idea. La credete fattibile?"*.
- Historically, **Pietro Perego** (Milan, 11 Dec 1830 – Verona, 14 Oct 1863; *Dizionario Biografico degli Italiani*, vol. 82, 2015) was a former 1848 Mazzinian who later defected to the Austrian side in Veneto, editing the pro-Austrian *Giornale di Verona* / *Gazzetta di Verona*. He died suddenly in Verona on 14 October 1863—less than three months after this letter—amid contemporary rumors of poisoning.
- This letter alone does not establish whether Mazzini's proposal was acted upon or had any connection to Perego's death (Mazzini explicitly frames it as a tentative suggestion: *"Getto l'idea. La credete fattibile?"*), but it identifies the target and historical context of the previously unread passage.

## Files
- `KEY_TEXTS.md`: 20-line Berchet key text (verified against Internet Archive `bub_gb_AOpQLqNFJ-oC`, pp. 57–58).
- `key.tsv`: 127 used `(line, position)` coordinates mapped to plaintext letters.
- `texts/tokens_all.txt`, `transcription.txt`, `decryption.txt`: transcribed groups and unedited key output.
- `decode.py`: standalone reproducible decoder (`python decode.py`).
- `control.py`: 2,000-shuffle statistical control test (`python control.py`).
- `reading.md`, `translation.md`: Italian passages and English translation.
- `sources.tsv`: catalogue IDs 11052–11057, dates, volumes, and archive.org PDF page links.

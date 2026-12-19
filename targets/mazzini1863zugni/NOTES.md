# Catalogue 11051–11057: Seven cipher letters of Giuseppe Mazzini to Giovanni Zugni (1863)

Status: read (short-text floor: every one of the seven letters has < 40 cipher words and <= 2 holes; 40 of 47 cipher words read cleanly = 85.1%; 7 holes/marked changes; 56 printed fragments across 135 distinct key coordinates and 234 symbol positions).

## Summary
- **Method:** Read after matching with key from external sources (Italian poetry corpus trigram search over 48 initial cipher fragments, followed by 2,000-shuffle control).
- **Key:** **Giovanni Berchet, *Il Rimorso* (*Romanze*, 1824), stanzas I–III (lines 1–20)**, *"Ella è sola, dinanzi le genti..."* (verified against *Poesie di Giovanni Berchet*, Internet Archive `bub_gb_AOpQLqNFJ-oC`, pp. 57–58).
- **System:** Mazzini's standard verse-index cipher (Roman numeral `I–XX` = line 1..20; Arabic numbers = 1-based letter positions, letters only, accents dropped, `j = i`). A bare Arabic start continues the active Roman line (e.g. `11057_B15` `7.11.15.6.IV.11.7.15.1` continues line `III` -> `dipe` + `rego` = `diperego`).
- **Word-level coverage (counting words, not split fragments):**
  Joining split fragments (`cali+bro` = `calibro`, `occ+ulto` = `occulto`, `via+gisr`, `ma+zzamo` = `mazzamo`, `bolle+tari` = `bolletari`, `b+asso` = `basso`, `fire+nz` = `firenz.`, `compra+il` = `comprail`, printed as one run on vol. LXXVI p. 272, and `var+sav` = `varsav`, Varsav[ia], one word across lines XV and XVI of the poem, as read in issue #2731), the 56 printed fragments form **47 cipher words** across the seven letters:
  - `11051` (10 words, 2 holes `s[e]i` and `[mezzi]` (key `omezzi` from the printed Arabic `2.`), 8/10 = 0.800, read in part)
  - `11052` (5 words, 0 holes, 5/5 = 1.000, read in full)
  - `11053` (3 words, 2 holes `compra[re]` (key `comprail`) and `via[g]i[a]r` (key `viagisr`), both emendations from issue #2731, 1/3 = 0.333, read in part)
  - `11054` (2 words, 1 hole `mazzamo`, 1/2 = 0.500, read in part)
  - `11055` (3 words, 0 holes, 3/3 = 1.000, read in full)
  - `11056` (7 words, 1 hole `friul[i]`, 6/7 = 0.857, read in part)
  - `11057` (17 words, 1 hole `eoee`, 16/17 = 0.941, read in part)
- **Verification (`control.py`):** 51/54 checkable fragments match expected Italian words/stems exactly (the two 1-letter differences are `11056_A3` `V.5.7.13.15.23.6` = `friule` vs. `friulj`/`friuli`, and `11051_G1` `I.6.2.11` = `sli` vs. `sei` before `mesi`; the third is `11051_G4` `2.7.8.9.10.5` = `omezzi` as printed, vs. `mezzi`). Across 2,000 per-line letter shuffles (seed `20261218`), max score is `4/54`, and `0/2000` reach the real key.
- **Independent solution (issue #2731, 18 Dec 2026):** Hasan Aktürk (GitHub Marabunta159), with Claude, reached the same key, *Il rimorso* lines 1-20, by another route (cribs on line V), after PR #2661; credited as verification. Adopted, each checked on the page images: `var`+`sav` = `varsav`, Varsav[ia]; `compra[re]` and `via[g]i[a]r` (emendations, still holes); the translation of *"abbisogna ... di un fatto"* (needs a deed); *Basso — 18.* instead of our "[Veneto]" (11055, p. 274); the 26 July date of 11057. Not adopted: p. 64 `2.7.8.9.10.5` as number code, *"di Firenz"* (p. 275 prints *in*), the "read in part" status. `imol` for `eoee` is kept as an open avenue.

## Historical Note: `morte — diperego — con sentenza` (11057, 11051, VMMCXV)
- **26 July 1863 (`11057` / `VMMXXXIII`, vol. LXXIV p. 333):** `III.14.8.20.25.2. — 7.11.15.6.IV.11.7.15.1. — con II.1.8.6.26.13.23.9.4` decodes letter-for-letter to `morte — diperego — con sentenza` (*"death — of Perego — with a sentence"*), followed by *"come in varsav, etc. Getto l'idea. La credete fattibile?"* (`XV.17.9.3, XVI.13.14.22., etc.`, one "etc." for the pair: `var` + `sav` = `varsav`, Varsav[ia], Warsaw, as read in issue #2731; VMMCXV to Zugni, vol. LXXVI p. 105, names the "Comitato Nazionale di Varsavia" in clear).
- **10 September 1863 (`11051` / `VMMLXXXVII`, vol. LXXVI p. 64):** In the postscript, Mazzini writes *"Malgrado le difficoltà ch'io riconosco, pensate sempre a `V.14.2.7., etc.` [= **per.**]."* Expanding `per.` to `Per[ego]` is an editorial expansion by the contributor (the cipher itself gives only the 3-letter abbreviation `per.`).
- **5 October 1863 (`VMMCXV`, vol. LXXVI pp. 104–105, clear text to Zugni):** Mazzini closes in clear text: *"Non dimenticate l'affare speciale di che sapete: veder di trovare chi studii le abitudini, i luoghi, il modo."* (*"Do not forget the special matter you know of: see about finding someone to study the habits, the places, the method."*)
- **Biographical context:** **Pietro Perego** (Milan, 11 Dec 1830 – Verona, 14 Oct 1863), a former 1848 Mazzinian who went over to the Austrian side as director of the official *Gazzetta di Verona*, was found dead in Verona on 14 October 1863; several voices put his death down to poisoning, which the DBI reports as blamed on agents of the clerical party (Gianluca Albergoni, "Perego, Pietro", *Dizionario Biografico degli Italiani*, vol. 82, 2015, https://www.treccani.it/enciclopedia/pietro-perego_(Dizionario-Biografico)/, checked 18 Dec 2026). The DBI does not connect his death to Mazzini's proposal. Not checked: Wurzbach, *BLKÖ* 21 p. 469, and Albergoni, *Il patriota traditore* (2009), both named in issue #2731.
- **Evidentiary limit:** These letters do not establish whether Mazzini's proposal was acted upon or had any connection to Perego's death; Mazzini frames the July passage as a tentative suggestion (*"Getto l'idea. La credete fattibile?"*), and the 5 October letter does not name Perego.

## Remaining gaps
- **`11057_B7` (`I.5.7.20.1` -> `eoee`):** Unresolved group before *"hanno raccolto 2."* Open avenue (issue #2731): with `II` for `I` and `3` for the last `1` the group gives `imol` (Imol[a], etc.); two changes, not adopted. Blocker: `needs-physical-access` (autograph in Museo del Risorgimento, Reggio Emilia).
- **`11053_D6` (`IV.15.4.2.11` -> `gisr`, after `II.24.25.4` = `via`):** With `3` (`a`) for the `2` (`s`) it gives `viagiar`, *"far viagiar da 34"*, to have [them] travel from 34 (issue #2731): read as `via[g]i[a]r`, an emendation, counted as a hole. Blocker: `needs-physical-access`.
- **`11054_E1–E2` (`III.14.3. II.9.10.4.7.11` -> `mazzamo`):** Lawyer's surname in Parma (`avv. Mazzamo`?); unverified in external sources. Blocker: `needs-physical-access`.
- **`11051_G1` (`I.6.2.11` -> `sli`) and `11056_A3` (`V.5.7.13.15.23.6` -> `friule`):** Single-letter slips for `sei` and `friuli` (`friulj` in `11052_C5`). Blocker: `needs-physical-access`.
- **`11051_G4` (`2.7.8.9.10.5` -> `omezzi`):** The edition prints an Arabic `2.` where `II.` gives `mezzi`; read as `[mezzi]`, an emendation, counted as a hole. Blocker: `needs-physical-access` (the autograph would show whether Mazzini wrote `II.`).
- **`11053_D3-D4` (`III.12.13.14.15.20.3.VI.11.10` -> `comprail`):** Printed as one run on vol. LXXVI p. 272, so one cipher word; the key gives `comprail`. With `IV` for the printed `VI` (line IV letters 11, 10 = r, e) it gives `comprare`, *"da potersi comprare"*, that could be bought (issue #2731): read as `compra[re]`, an emendation, counted as a hole. Blocker: `needs-physical-access`.
- **Bare number code (`2.`, `3.`, `18.`, `34.`, etc.):** Mazzini's separate person/place/supply number code (`dizionariuccio`), outside the verse cipher. Blocker: `open-codes`.

## Transcription doubts
Checked on the archive.org page images of the edition (enlarged, no overlay) on 18 Dec 2026; the autographs in Reggio Emilia were not seen, so "image" here means the printed page, and only the autograph could show whether a printed number is Mazzini's slip or the editors' reading.
- `2.7.8.9.10.5` (11051_G4, vol. LXXVI p. 64, leaf n77) - read: [mezzi], an emendation (key: `omezzi`); checked: image, decode; the page prints "guadagnare in 2. 7. 8. 9. 10. 5." with an Arabic 2 and no Roman numeral, and it is transcribed as printed; a bare Arabic start continues line `II` and gives `omezzi`, while `II.` gives `mezzi`, which the sentence needs ("guadagnare in mezzi ciò che perdiamo in tempo"; the same page has "Preparate i mezzi" in clear). Counted as a hole. Issue #2731 reads the run as number code (p. 64 has "Cerca ... 7." just before); kept as cipher, because 7.8.9.10.5 on line II spell `mezzi`, ending out of order on the letter the word needs.
- `I.6.2.11` (11051_G1, vol. LXXVI p. 64, leaf n77) - read: s[e]i (key: `sli`); checked: image, decode; printed clearly "I. 6. 2. 11. — II. 7. 8. 1. 5."; `I.6.5.11` would give `sei`, which "— mesi" needs. Counted as a hole.
- `V.5.7.13.15.23.6` (11056_A3, vol. LXXIV p. 319, leaf n342) - read: friul[i] (key: `friule`); checked: image, decode; printed "V.5.7.13. 15.23,6, etc." with a clear 6 (line `V` letter 6 is e; letter 17 is j, as in `friulj` of 11052_C5). Counted as a hole.
- `I.5.7.20.1` (11057_B7, vol. LXXIV p. 333, leaf n356) - read: unread (key: `eoee`); checked: image, decode; printed clearly "I.5.7.20.1., etc. hanno raccolto 2." (also checked on the image by the maintainers in the second review round); tested against all 20 lines of *Il Rimorso* with no Italian reading. Open.
- `III.12.13.14.15.20.3.VI.11.10` (11053_D3-D4, vol. LXXVI p. 272, leaf n285) - read: unread, one cipher word `{comprail}` (key: `compra` + `il`); checked: image, decode; printed as one run with no dash or break after "da potersi"; "da potersi compra il" does not build a sentence; IV for VI gives comprare (issue #2731), read as compra[re], an emendation. Counted as a hole.
- `IV.15.4.2.11` (11053_D6, vol. LXXVI p. 272, leaf n285) - read: unread (key: `gisr`, after `via`); checked: image, decode; printed "II. 24. 25. 4. IV. 15. 4. 2. 11." as one run, so `viagisr` is one word; 3 for the 2 gives `viagiar` ("far viagiar da 34", issue #2731), read as via[g]i[a]r, an emendation. Counted as a hole.
- `III.14.3. II.9.10.4.7.11` (11054_E1-E2, vol. LXXVI p. 273, leaf n286) - read: mazzamo, as the key gives it, a surname not confirmed (key: `ma` + `zzamo`); checked: image, decode; printed "all'avv. III. 14. 3. II. 9. 10. 4. 7. 11. — di"; no lawyer of that name was checked in outside sources. Counted as a hole.

## Escalation
- [x] siblings: checked other 1863 letters to Giovanni Zugni in vols. LXXIV and LXXVI; `VMMXXI` (4 July 1863, vol. LXXIV p. 311) uses only the bare number code and has no Roman-and-Arabic verse groups.
- [x] clear-pages: checked clear-text letters to Zugni, including `VMMCXV` (5 October 1863, vol. LXXVI pp. 104–105, *"l'affare speciale"*).
- [x] known-keys: tested the five open groups (`eoee`, `gisr`, `mazzamo`, `sli`, `friule`) against other known Mazzini keys (Dante *Inferno* I, Byron *Childe Harold* III.1, Manzoni *Adelchi* / *Carmagnola*, Berchet *Clarina*, Petrarca *Trionfo della morte*); none improve on *Il Rimorso*.
- [x] print: checked Edizione Nazionale vols. LXXIV and LXXVI footnotes/indices, Sinagra (2015), DECODE, and web/literature searches (`PRIOR_ART.md`).
- [n/a] key-rebuild: the key is a complete published poem (Giovanni Berchet, *Il Rimorso*, stanzas I–III, lines 1–20); nothing to extend.
- [x] retry: retried every hole (`eoee`, `gisr`, `mazzamo`, `sli`, `friule`) across all 20 lines of *Il Rimorso* and with single-number substitutions; `11053_D6` (`IV.15.4.2.11` -> `gisr`) with `3` (`a`) or `13` (`o`) for `2` (`s`) gives `giar` / `gior` (fitting `via[g]giar` / `via[g]gio`), `11051_G1` (`I.6.2.11` -> `sli`) with `5` (`e`) for `2` gives `sei`, and `11056_A3` (`V.5.7.13.15.23.6` -> `friule`) with `17` (`j`) for `6` gives `friulj`; `11057_B7` (`eoee`) and `11054_E1–E2` (`mazzamo`) remain open.
- [ ] physical: consult the seven autographs at the Museo del Risorgimento di Reggio Emilia to check the printed numbers for `11057_B7`, `11053_D6`, `11054_E1–E2`, `11051_G1`, and `11056_A3`.

## Files
- `KEY_TEXTS.md`: 20-line Berchet key text (verified against Internet Archive `bub_gb_AOpQLqNFJ-oC`, pp. 57–58).
- `key.tsv`: 135 used `(line, position)` coordinates mapped to plaintext letters.
- `texts/tokens_all.txt`, `transcription.txt`, `decryption.txt`: 56 transcribed fragments (234 symbol positions) and unedited key output.
- `decode.py`: standalone reproducible decoder (`python decode.py`).
- `control.py`: 2,000-shuffle statistical control test (`python control.py`).
- `reading.md`, `translation.md`: Italian passages and English translation.
- `profile.json`: structured target metadata.
- `PRIOR_ART.md`: prior-art and literature check.
- `sources.tsv`: catalogue IDs 11051–11057, dates, volumes, and archive.org PDF page links.

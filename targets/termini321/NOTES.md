# termini321: IG XIV 321, a Greek gravestone from Termini Imerese in the numeral cipher

Status: finished (the usual Greek numeral cipher found to fit; write-up `docs/termini321.html`)

Termini Imerese (ancient Thermae Himeraeae), Sicily, Museo Civico Baldassare Romano, inv. 19. I.Sicily ISic001140, Trismegistos 492753, Brugnone 1974 no. 19. A small marble slab, 0.25 m wide and 0.55 m high in the first report,
four lines, 19 letters. Only a fragment of 16 x 13 cm is left; both prints of the 19th century were made from casts of the whole. "4th century" in I.Sicily; no reason for the date was seen.
The first report has it from the house of a Sinibaldi Oddo, a hundred metres from the town walls; Kaibel says it was found at the railway station.
Research lead 12833, found on 27 Dec 2026 in the sweep `research/sweep_2026-12-27_ancient_ciphers/`; read again from the two prints in this folder the same day.

## Result

`Α Π / ΚΛΞΚΒϘΩ / ΘΖΝΛΩ / ΕΓΕ ϘΒ`. In the numeral cipher each letter is a number, and the units, the tens and the hundreds are each written backwards (α 1 = θ 9, κ 20 = π 80, ω 800 = σ 200). All 19 letters give:

`Θ Κ / ΠΟΜΠΗΙΣ / ΑΓΝΟΣ / ΕΖ Ε ΙΗ` = **Θ(εοῖς) Κ(αταχθονίοις). Πομπῆις Ἁγνὸς ἔζ(ησεν) ἔ(τη) ιη´**, "To the gods of the underworld. Pompeis Hagnos lived 18 years."

It is an ordinary epitaph: dedication, name, age. The key was not changed and no letter was corrected.

## Checks

- **The letters.** *Notizie degli Scavi* 1879, p. 20 (from a cast sent by the inspector Ciofalo) and Kaibel, IG XIV (1890), p. 57 (from a plaster cast in the museum), print the same 19 letters, with the same sign, a koppa drawn like Ч, in lines 2 and 4.
  I.Sicily, which gives Brugnone's text, prints Υ there, both times on the surviving fragment, and describes the sign as shaped like a lower-case y. With Υ the cipher would give χ, and neither the name nor the number would form. No photograph of the letters was seen: I.Sicily shows
  only microscope images of the marble.
- **The formula at the same place.** ΘΚ opens other stones of Termini (ISic001152, 001156, 001157, from the sweep). IG XIV 326, on the same page of Kaibel, has `ΕΖ ΕΤ` for ἔζ(ησεν) ἔτ(η) with the age.
- **The name.** Family names in -ις for -ιος before a Greek second name occur in Sicily (Πεσκέννις Καλάτιχος ISic001318, Κορνήλις Ὀνήσιμος ISic000855; from the sweep). Πομπῆις for Πομπήιος itself was not found on another stone.
- **Chance.** `control.py`: 100,000 random alphabets that swap letters in pairs, lines 2 and 3 scored with the letter model `el-phonetic`: none scores as high as the numeral cipher (-0.61 a letter; median -3.84, best -0.66).
  (A first version of the script gave no penalty for the number signs ϛ ϙ ϡ and let 366 of 20,000 through; corrected.) The sweep's own test with Greek words gave 0 of 200,000; it was not run again.

## Earlier work

No earlier solution was found. **It is not excluded**, because the edition that matters most was not opened.

- *Notizie* 1879: text only. Kaibel 1890: "Litterae omnes clarae, quas tamen interpretari non queo" (all letters clear, but I cannot interpret them); he took line 3 for a bad copy of the name Θεανώ and line 4 for the number of years.
- A. Brugnone, *Kokalos* 20 (1974), no. 19, known here only through I.Sicily: the note asks whether the text was meant to recall an epitaph with the dedication "Th. K." and the age at the end, and suggests a mason's exercise or an
  apprentice's work. So the formula was suspected before; I.Sicily adds "The text itself makes no sense". Neither names a cipher in the words seen.
- Searched: I.Sicily, PHI, Kaibel, *Notizie* 1879 and 1880, Gardthausen's cipher chapter (1911), web searches of 27 Dec 2026 (sweep and this session). Nothing.
- **Not opened:** Brugnone 1974 itself and Brugnone's later notes on Termini, SEG, *Bulletin épigraphique*, Menci's studies of the numeral cipher, Bivona, Manni Piraino, Wisse, Doresse.

## Remaining gaps

- none in the text.

## Transcription doubts

- ϙ (line 2, sixth letter; line 4, fourth letter) - read: koppa, so ι; checked: image (both printed pages), decode; I.Sicily prints Υ; both 19th-century copies from casts have the same koppa in both places, and only ι completes the name and the number.
- ΕΓΕ (line 4) - read: ε γ ε, so ἔζ(ησεν) ἔ(τη); checked: image (both printed pages), decode; the division after ΕΓ is ours, the gap on the stone comes after the third letter.

## Escalation

- [x] siblings: about 90 places in IG XIV where the editor could not explain the text were looked at in the sweep; only this one fits a cipher. Nothing else in this cipher from Termini.
- [n/a] clear-pages: a stone, no clear copy.
- [x] known-keys: the usual numeral cipher fits unchanged.
- [x] print: see Earlier work.
- [n/a] key-rebuild: key complete.
- [x] retry: read again letter by letter from both printed pages on 27 Dec 2026.

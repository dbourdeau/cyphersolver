# huerta1920 — two four-row tables of May 1920 in the Obregón papers (partial)

Status: in progress (partial: two keys and a first reading of one wire, no full reading; `profile.json` added 17 Dec 2026 at the maintainer's request; replay.py, held-out test and English translations still missing; see « Remaining gaps » and « Escalation »).

Contribution status: partial. These are keys and partial readings, not a solved target.

## What this adds (facts)
1. **Table T-G-U-Z ("clave de la Huerta")**: four rows starting at signs 01, 27, 53, 79, each counting forward A-Z, starting letters T, G, U, Z. Found on Alvarado's wire of 19 May 1920 (UNM 2522 pp. 1-3: cipher on pp. 1-2, Spanish clear on p. 3; hand-written digits, some 1/7 and 3/5 ambiguities). Then **tested on a separate wire** whose clear text is on the next page: Obregón to de la Huerta, 8 May 1920 (UNM 5830 pp. 2-3, typed digits): **86 of 86 signs read as the clear text** (rows T 31 signs, G 26, U 19, Z 10, all agreeing). The key was written down before 5830 was opened, but not hashed or pushed beforehand, so this is an informal out-of-sample check, not a holdout run under your convention.
2. **Table E-C-P-? ("Clave llekens")**, from de la Huerta's wire of 10 May 1920 (UNM 5830 p. 7, typed digits, pencilled letters under the groups): three rows start at E, C, P (row 4 unused but for one sign). 180 signs; first reading in `reading_llekens_5830p7.md`: probable, with doubtful words listed there. Not measured.
3. Catalogue 5507 (Alvarado, Oct 1920) is **not** in these tables: it uses the Palermo reciprocal letter table already read by akmathes in #1893. 5520 (García Vigil, 9 Oct 1920) is a sibling table, F-G-U-P (rows 2-3 shared with T-G-U-Z, rows 1 and 4 different): Lance Skarada read it in issue #2951 (21 Dec 2026, read in part: 4 telegraph slips and 2 lost digits). The same UNM file 2768 carries on p. 4 (Mexico DF, 6 July 1920, to Obregón, about Elizondo) a contemporary interlinear decipherment that uses row 1 = F ("su intervencion"), so rows 1-3 of that table were in the file with a decipherment. The April 1920 wires 5521/5522 (UNM 5845) are also another system (T-G-U-Z gives noise).

## Credits
Method and four-row model from the zertuche1920 / villarreal1920 / pesqueira1916 folders (their authors); Palermo context from akmathes (#1893). Transcription and key search: Brice Dudout with Claude. Documents: FAPECFT, via UNM Libraries (images linked, not copied).

## Remaining gaps
- UNM 2522 pp. 1-2, hand-written digits (189 signs, one `?`): 1/7 and 3/5 ambiguities, and the doubtful places listed in the header of `transcription_alvarado_2522_pp1-2_v2.txt` (end of line 2 p. 1, 3rd sign of line 6 p. 1 as 51/57, p. 2 "20 27|28 07", p. 2 "25|28") - blocker: illegible; one scan, no typed copy; needs a second reader of the images
- UNM 2522 pp. 1-2, no reading file: the T-G-U-Z table was found on this wire but the folder holds no decryption or reading of it - blocker: not-attempted
- UNM 5830 p. 7 ("Clave llekens"), first reading is probable and not measured; doubtful words suhrema, cnn, nmnimodas, aceitas, plnme and the last row (180 signs) - blocker: workable; needs a held-out measure and a second reader of the typed digits and the pencilled letters
- E-C-P table, row 4 (signs 79 onward): its start letter is not established, only one sign (92) falls in it - blocker: no-key-material; the one wire gives a single sign
- Held-out gate on other May 1920 Sonora wires (key frozen and pushed before the wire is opened) - blocker: not-attempted; the 86/86 check on 5830 pp. 2-3 was not hashed or pushed beforehand
- English translations, replay.py and controls - blocker: not-attempted
- the April 1920 wires 5521/5522 (UNM 5845): another system, T-G-U-Z gives noise - blocker: no-key-material. (UNM 5520, García Vigil, is no longer a gap here: it is the sibling table F-G-U-P, read in part in issue #2951; its own target is [`garciavigil1920`](../garciavigil1920/NOTES.md).)

## Escalation
- [ ] siblings: 5830 pp. 2-3 and p. 7 used; 5507, 5520 and 5521/5522 checked against the tables (see What this adds, 3); the other May 1920 Sonora wires of the Obregón papers not opened
- [ ] clear-pages: the clear of 5830 p. 3 was used for the 86/86 check; the Spanish clear on 2522 p. 3 is not recorded in the folder as compared with the cipher
- [x] known-keys: the four-row tables of zertuche1920, villarreal1920 and pesqueira1916 gave the model; T-G-U-Z gives noise on 5521/5522; 5507 uses the Palermo table already read by akmathes (#1893)
- [ ] print: no search of printed editions recorded in the folder
- [ ] key-rebuild: row 4 of E-C-P and a second E-C-P wire not tried
- [ ] retry: 2522 and 5830 p. 7 not re-run with a settled transcription

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Álvaro Obregón, Mexico City, to Adolfo de la Huerta, Hermosillo, 8 May 1920](https://www.ww1ciphers.com/m/4612) (his count: 11 of 11 (deciphered)). State raised on this list: see the reading named in profile.json (words our key does not give letter for letter stay in brackets).
- [Salvador Alvarado, Hermosillo, to Álvaro Obregón, Mexico City, 19 May 1920](https://www.ww1ciphers.com/m/4476) (his count: 194 of 194 (deciphered)). The table T-G-U-Z gives a garbled text on our transcription; he restores many letters. State kept.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Salvador Alvarado, Hermosillo, to Álvaro Obregón, Mexico City, 19 May 1920](https://www.ww1ciphers.com/m/4476). 56% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.

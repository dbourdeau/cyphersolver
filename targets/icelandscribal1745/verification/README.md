# Checks (28 Dec 2026)

## Blind copies
A second agent copied the signs blind. It was given only the image crops and, for Lbs 526, a standard rune table; it saw no reading.
- Files: `blind_lbs526_copy.tsv`, `blind_ib25_copy.tsv`, `blind_js61_copy.tsv`, `blind_l2121_65r_copy.tsv`, `blind_l2121_115v_copy.tsv`, `blind_l2121_sign_inventory.md`.
- Its copies agree with `transcription.tsv` shape for shape, except for the points listed under *Transcription doubts* in NOTES.md:
  - Lbs 526 2.8 is "not in the table".
  - In ÍB 25 it read words 1 and 3 as Latin cursive.
  - In JS 61 it read "c4̶17" where we read U1.17.
  - In Lbs 2121 65r B it split M into two strokes and read sign 13 as Z.
  - In Lbs 2121 65r A it has no sign at our row 18.
  - In 115v it split K into I + C.
- Lbs 526 and the runic word of ÍB 25 were also decoded blind: "Jón Guðmund[?]son" and "Jóns".

## Independent recount
A second agent recounted every note from the frozen files and recopied JS 61, Lbs 2121 115v and ÍB 25 blind. It built none of the package.
- Its readings agree.
- Its count corrections are all applied (`scripts/recount.py`):
  - crib-only values and values recovered inside one passage are holes;
  - the image column follows every listed alternative;
  - JS 61 has 50 signs;
  - the prior readings in the handrit.is records are credited.
- The differences from its figure (177/211 with context, 126/211 image) have three causes:
  - Lbs 2121 65r A row 18 is the staff of the Л before it (fresh capture without the cursor), so 26 signs and not 27.
  - The same recapture shows 65r A sign 21 as a clear arch-foot staff (in every earlier capture the cursor covered it), so it is no longer image-doubtful: image 126 -> 127.
  - 115v 2.1 (u) counts in the proposed "sögubók" (context, not image).
- Final: 178 of 202 counted signs with context, 127 from the image alone.

These checks are by agents of the same model and are not independent verification in the repository's sense; no person has checked the readings.

## ÍB 45 4to 348r
`scripts/ib45_attempt.py` produced `ib45_attempt_output.txt`. It tried 84 tables with five reading orders.
- The only crib hit is the three letters "tyr".
- In a null of 20 random sign sets with the same alternatives, 4 give a four-letter name fragment.

# Test 5 result (held-out, Codex 531 f. 20r, 7 Jan 1696): FAILED

Plan: c531/TEST_PLAN_test5.md (pass mark 90%, written before the figures were read). Freeze: c531/FROZEN_test5.txt (key, decoder,
scorer and plan at 01:54 EST; the decode at 02:10 EST, before the interline was transcribed).

Result (scripts/heldout6.py): 259 interline letters, decode 293 letters, **188 matched = 72.6%**. Pass mark 90%: **failed**.
Control, 200 keys with the letter values permuted: mean 36.6%, best 44.0%.

What the misses show (looked at after the result; it does not change it):
- The frozen run-on decoder (scripts/decode_runon.py) divides the figures with a letter model and a penalty against code numbers.
  In two places it read "la mod mia fig[lia]" where the interline has "la Ser.ma Elet.ce mia figlia": the same figures divide
  as 34 142 87 (la Serenissima Elettrice), as the key gives them. The same happens at line 13 (101 against the interline's Imp.ce).
- The interline abbreviates (I.mp.ce, Dll, Ser.ma) and was transcribed once; the figures were transcribed once.
- So the test measures key and decoder together. It does not show a wrong key value; it shows that the automatic division
  is not good enough to stand alone. The readings of this package are divided by readers under the same rules, not by this decoder.

Limits: one blind transcription of the figures; one transcription of the interline; the transcriber of the figures could see the
interline on the page (told to ignore it).

Added 22 Dec 2026, after the independent check (output/cosimo_check_2026-12-22/LAST_LOOK.md, t5_lines.py: 187/260 line by line):
about a quarter of the misses are the automatic division; most of the rest are misreadings in the single transcription of the
interline and of the figures; none found speaks against a key value (the interline over 101 at l.13 is Imp with raised re,
Imperatore; over 44 at l.14 it is S.A.; over 158 at l.11 a q-abbreviation, as on f. 24v). The builder's first explanation
("mostly the decoder's division") was too narrow. The test stays failed.

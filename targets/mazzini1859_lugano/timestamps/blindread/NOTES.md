# NOTES: blind reading R3-019 v1.0

AI reading only (no person checked). Images only: images/page_A.jpg, images/page_B.jpg. No decipherment attempted. No web, no other folders. Not stamped.
Start UTC 2026-12-11T19:16:46Z. End UTC 2026-12-11T19:18:15Z.
Method: full-page view, then 2x line crops and 5x close-ups (page B with autocontrast) made with python3 -I and PIL in work/.

## Conventions
- One token = one Roman numeral, Arabic number, dash (—) or plain word. Each numeral keeps its printed full stop.
- Page A is set with spaces between numbers. Page B is set closed up ("I.4.8.23.8"); I split it at the full stops. Spacing is therefore not preserved for page B: see the line layout below.
- Counts (by script over READING_blind.txt): page_A 81 tokens = 14 Roman + 62 Arabic + 3 dashes + 2 words (tutti, etc.). page_B 131 tokens = 23 Roman + 86 Arabic + 14 dashes + 8 words (col., Subito, dopo, sua, ordine, da, lui, di).
- One passage per page.

## Line layout as printed
page_A (printed page 216), preceding line: "Indirizzi. se non li aveste." (the mark after Indirizzi prints as a full stop; possibly a broken comma)
1. II. 1. 16. 3. 2. 21. 15. 27. I. 22. 16. 4. 8. 1. 16.
2. V. 9. 2. 19. 18. 5. I. 6. 13. VI. 7. 22. 19. I. 12. 13.
3. 23. 2. 24. 16. 17. 25. VIII. 16. 5. 26. — V. 17. 18.
4. 19. VII. 8. 9. 10. 21. 2. V. 28. 30. 6. 7. III. 1. 2·
5. 7. 1. 1.13. — XIII. 26. 29. 17. VIII. 5. 7. 21. —
6. tutti V. 9. 2. 17. 6. etc.

page_B (printed page 192). The passage starts mid-line after "Non v'è che un rimedio ed è:". The full line above that is "da darvi. come dice Piero. la febbre."
1. [Non v'è che un rimedio ed è:] I.4.8.23.8 — I.16.1.
2. — VIII.14.1.21.3.8.V.17.VII.3.2. — III.6.7. — VII.
3. 15,16.20.18.VII.13. — I.2. — I.26.8.3.21.1,23.25.24.27.
4. — col. V.18.III.8.7.6.II.7. — V.17.19.2. — II.24.2.
5. 11.3.4.9.15.10. — II.8.4.20.21. — V.18.20.VIII.6.7.
6. 14.2.13.8. — Subito dopo III.6.9.10.11.12.25. sua
7. VII.15.10.16.17.III.4.5.20.21.25.26. ordine da lui di
8. I.4.13.24.12.16.25. — I.8.3.23.24.2. — (1)
The passage ends with a footnote call "(1)", not counted as a token. The footnote at the foot of page B was not used.

## Doubtful tokens
page_A
- L4 "VII.?": the middle stroke is broken type (only the upper half prints). Read VII; VI plus a damaged sort cannot be fully excluded.
- L4 "2.?" (line end): the dot is raised to mid-height ("2·"), not on the baseline. Read as a full stop.
- L5 "1.? 13.?": printed tight as "1.13." with no space, unlike every other pair on the page. Could be two tokens "1. 13." (as given) or a single mis-set group. The first glyph has the flag of an Arabic 1, not the flat serifs of Roman I.
- Not marked, noted only: L1 "3. 2." and L4 "7. III." have narrower gaps than their neighbours. L3 "17." has a hairline speck between 1 and 7. Roman I against Arabic 1 was judged on serifs (I: flat serifs both ends; 1: flag at top) at L1 "27. I. 22.", L2 "5. I. 6." and "19. I. 12.".

page_B (fainter, lighter impression overall)
- L1 "I.?" in "— I.16.1.": top-left of the glyph is weak. Read Roman I (flat foot serif, no flag); Arabic 1 possible.
- L1 "8" before the first dash has no full stop ("23.8 —"). Not doubtful, recorded as printed.
- L3 "15.?": the separator after 15 looks like a comma or a dropped dot ("15,16").
- L3 "I.?" in "— I.26.": top-left serif missing. Read Roman I.
- L3 "1.?" in "21.1,23": the separator after 1 looks like a comma.
- L5 "11.?" at line start: read Arabic 11 (both glyphs flagged), but it follows "II.24.2." at the end of L4 and Roman II is the alternative.
- L5 "20.?": a scratch or hair on the paper crosses the dot between 20 and VIII; the dot itself appears present.
- Not marked, noted only: L6 "III." (first stroke faint), L7 "VII." and "III." are clear on close-up.

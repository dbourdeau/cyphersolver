# Sign check for catalogue 11472: rule, written 23 December 2026 before any answer

- **Targets (8):** every sign where the two AI transcriptions of 23 December disagree (first, J or Y, W, V, S, Q, S), plus the last sign of the last cipher word, whose form differs from the other examples of its letter.
- **Controls (3):** signs in words that nobody doubts, each with a reference cut from another word.
- **Options:** four shapes cut from pages 5-6 of the same telegram, in an order fixed by a seeded shuffle. Also "none of these" and "illegible".
- **Shown to the checker:** the boxed sign in its surroundings and the options. No reading, value or place.
- **Scoring:** any control missed voids the sheet. A target answered as transcribed is confirmed. Any other answer leaves its word probable, or changes it.
- **Roles:** Claude wrote the rule, cut the images, built the sheet and scores it. The checker is Andrew Aymeloglu, who had already seen the proposed Spanish reading, but not which sign each question shows.
- `build.py` makes the sheet; `key.json` holds the transcribed answers.

# Prior Art & Anti-Collision Audit

- **Catalogue entry:** #6905 ("Soviet cipher radiogram no. 483, Berlin to Moscow, 13 November 1920", CAW-WBH I.301.8.660, part 7, PDF pp. 40-41, Toruń reception 2707, Berlin relay 110 w 121).
- **Prior key solution:** SALAMBO Key 44 (`width=25`) was broken by `houtrouw` in issue #3691 (`2026-12-24`, merged as `targets/moscow1920no521`). This folder adopts that exact sending order (`[4, 10, 17, 19, 22, 24, 18, 6, 5, 1, 9, 3, 16, 23, 7, 2, 14, 21, 8, 12, 13, 20, 0, 11, 15]`) and credits `houtrouw` (`key or decipherment used`, `2026-12-24`).
- **Message uniqueness:** No prior transcription or reading of Cat. #6905 (dispatch 483, `44500`) existed in `targets/` or GitHub PRs prior to this submission.

# Prior Art — SALAMBO radiogram 513 (Cat. 6900)

- **Catalogue entry**: #6900 (`Soviet cipher radiogram no. 513, Berlin to Moscow, 18 November 1920`, CAW-WBH NDWP Division II, `I.301.8.660` part 7, PDF pp. 29–30, Toruń reception `2814`, indicator `21356`).
- **Sibling key**: `targets/salambo1920no546/key.json` recovered the 26-column SALAMBO Family 21 order from dispatch 546 (indicator `21997`), leaving the final two columns `(6, 19)` interchangeable because both blocks were lost in 546.
- **Anti-collision check (2026-12-25)**: Cat. `#6900` / indicator `21356` is absent from `origin/main` (`targets/salambo*`, `targets/kopp*`, `targets/chicherin*`) and has 0 GitHub PRs.
- **New contribution**: Transcribes Cat. `#6900` from WBH `I.301.8.660/7` pp. 29–30, applies the frozen Family 21 order unchanged, reads the dispatch (purchase of monotype paper for the Central Committee of the Printing Industry, 100,000–250,000 marks), and independently resolves the previously interchangeable Family 21 tail pair to `send_24 = col 6` and `send_25 = col 19`.

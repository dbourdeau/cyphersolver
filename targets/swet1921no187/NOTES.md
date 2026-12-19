# Kopp dispatch 187 (SWET, 5 April 1921; catalogue 11201)

Status: read in part (59 of 73 cipher words literal, 80.82%).

## Witness & transcription
- CAW-WBH I.301.8.660 part 1, PDF pp. 64–65 (stamped `63` and `64` upper right), archived at `https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=64` and `#page=65`.
- Clear header (p. 64): `berlin nr. 76 w 148 6 - tchitcherin moskau funkspruch nr. 187 vom 5 april 1921 swet` (`swet` boxed in blue).
- Continuation header (p. 65): `Ciąg dalszy.`
- Clear close (p. 65): `- kopp ar.`
- Running counters excluded from the cipher stream: `00025`, `80050` (miswritten `00050`), `00075`, `00100`, `00125` (132 cipher groups retained: 1 opener + 131 body).
- p. 65 row 1 group 5 reads `-2164` (`?2164`); p. 65 row 14 group 5 has a digit crossed out with `3` written clearly above it (`77330`, `crops/p65_close_sig.jpg`).
- Indicator extraction (skipping opener `48602`, middle digits of groups 2–11, and late groups `14104 77330`): `early = 9209005044`, `late = 1410477330` -> `a=050, b=180, c=634, e=634`. Matches `swet1921` bank order **`050`** (width 30) and **exact** trimmed length `634` (`fill=1`, 317 pairs).

## Verification
- Mechanical fixed-key decode (`replay.py` and `docs/_replay.py swet1921no187 --check`) reproduces 316 of 317 pairs directly with zero refitting.
- Fixed-order permutation control (`control.py`, 1,000 random width-30 column orders scored by Russian common bigram rate) gives `0` exceedances (`verdict: "pass"`).

## Remaining gaps
- None (text read in full; minor marked transmission/orthographic differences are documented in `reading.md` / `replay.tsv`).

## Transcription doubts
- All marked transmission slips, garbles, or doubtful characters are explicitly bracketed in `reading.md` / `reading_ru.md` and `replay.tsv` (`unmarked 0.0%`).

## Escalation

- [x] siblings — checked `targets/swet1921/catalogue.tsv` and `texts/`; dispatch 187 is not listed there. Note: the opening announces continuation of dispatch 91 (`прод след нр. девя[но]сто один`).
- [x] clear-pages — read headers, `Ciąg dalszy.`, five running counters (`00025`–`00125`), close `- kopp ar.`, and overwritten digit `77330` directly on PDF pp. 64–65 (crops saved in `crops/`).
- [x] known-keys — applied the published `swet1921` decimal table, order pool (`050`, width 30), and fixed Russian dinome table unchanged; decoded 316/317 pairs immediately to exact length `634`.
- [x] print — no published cleartext edition of dispatch 187 was consulted or required.
- [x] key-rebuild — no key refitting performed; this is a pure fixed-key transfer from `targets/swet1921/`.
- [x] retry — zoomed `-2164` (p. 65 row 1) and `77330` (`crops/p65_close_sig.jpg`); verified `80050` is the miswritten running counter `00050`.
- [ ] physical — a second intercept (e.g. NARA M316 or Soviet outgoing copy) would confirm the omitted leading digit of `-2164` and minor enciphering slips (`девяшисто`, `поши`, `инсла`, `пракбоческого`, `воздеиствоваре`, `оконбтельно`, `удалити`, `ратилеикаци`).

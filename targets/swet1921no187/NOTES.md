# Kopp dispatch 187 (SWET, 5 April 1921; catalogue 11201)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (60 of 73 cipher words literal, 82.19%).

## Witness & transcription
- CAW-WBH I.301.8.660 part 1, PDF pp. 64–65 (stamped `63` and `64` upper right), archived at `https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=64` and `#page=65`.
- Clear header (p. 64): `berlin nr. 76 w 148 6 - tchitcherin moskau funkspruch nr. 187 vom 5 april 1921 swet` (`swet` boxed in blue).
- Continuation header (p. 65): `Ciąg dalszy.`
- Clear close (p. 65): `- kopp ar.`
- Running counters excluded from the cipher stream: `00025`, `80050` (miswritten `00050`), `00075`, `00100`, `00125` (132 cipher groups retained: 1 opener + 131 body).
- p. 65 row 1 group 5 reads `-2164` (`?2164`); p. 65 row 14 group 5 has a digit crossed out with `3` written clearly above it (`77330`, `crops/p65_close_sig.jpg`).
- Indicator extraction (skipping opener `48602`, middle digits of groups 2–11, and late groups `14104 77330`): `early = 9209005044`, `late = 1410477330` -> `a=050, b=180, c=634, e=634`. Matches `swet1921` bank order **`050`** (width 30) and **exact** trimmed length `634` (`fill=1`, 317 pairs).
- **Independent blind digit-plate verification (`bdudout`, 19 Dec 2026, PR #2799):** Four disputed groups were checked on a blind digit plate (2 controls, both right): group 25 (`99971`, yielding literal `воздействовать`), group 76 (`14292`, yielding literal `практического`), group 95 (`59649`, yielding `ратификаци[и]`), and group 42 (`70458`, keeping `домбс[ки]й` marked as a restoration from sense); group 99 (`80147`, `стечковский`) was confirmed as transcribed.
- **Which word each plate digit fixes (checked by replay at the write-up, 20 Dec 2026):** the digits of the plate stand, but the words named for groups 25 and 76 above (and in the PR thread, where group 25 was said to give `девяносто`) are not the ones they change. Changing one digit in `transcription.txt` and re-running the fixed decode shows: `99971` gives `практического` (`89971` gives `пракбоческого`); `14292` gives `воздействовать` (`14202` gives `воздеиствоваре`); `59649` gives `ратификаци` (`69649` gives `ратилеикаци`); `70458` gives `домбспеи` (`80458` would give `домбскии`, but the plate reads 7). No group of the plate touches `девяшисто`, so `девя[но]сто` stays a restoration and the count stays 60 of 73.

## Verification
- Mechanical fixed-key decode (`replay.py` and `docs/_replay.py swet1921no187 --check`) reproduces 316 of 317 pairs directly with zero refitting (`unmarked 0 (0.0%)`).
- Fixed-order permutation control (`control.py`, 1,000 random width-30 column orders scored by Russian common bigram rate) gives `0` exceedances (`verdict: "pass"`).

## Remaining gaps
- `домбс[ки]й` (group 42 `70458`, mechanical `домбспеи`) - blocker: illegible; blind digit plate confirms `7` on the paper intercept, so the surname restoration *Dąbski* rests on diplomatic context rather than a literal decode.
- `по[ст]`, `[по]сла`, `уд[алится]`, and abbreviated `польпра` (plus `девя[но]сто`, `[и]`, `француз[с]ких`, `отказыва[ется]`, `[ехать]`, `давление[м]`, `окон[ча]тельно`, `ратификаци[и]`, `ож[и]дается`) - blocker: illegible; minor radio/enciphering slips and one omitted leading digit (`?2164`) remain explicitly bracketed (`60/73 = 82.19%` literal).

## Transcription doubts
- `99971`, `14292`, `59649`, `70458`, `80147` (groups 25, 76, 95, 42, 99) - read: `практического`, `воздействовать`, `ратификаци[и]`, `домбс[ки]й`, `стечковский`; checked: image, decode, blind digit plate (`bdudout`); updated to match the blind digit-plate verification.
- `?2164` (p. 65 row 1 group 5) - read: missing leading digit in `отказыва[ется]`; checked: image, decode; the paper prints `-2164` with a dash in the first position.
- `77330` (p. 65 row 14 group 5, `crops/p65_close_sig.jpg`) - read: `77330`; checked: image, decode; crossed-out digit with `3` written clearly above it, matching indicator `c=e=634`.

## Escalation

- [x] siblings: checked `targets/swet1921/catalogue.tsv` and `texts/`; dispatch 187 is not listed there. Note: the opening announces continuation of dispatch 91 (`прод след нр. девя[но]сто один`).
- [x] clear-pages: read headers, `Ciąg dalszy.`, five running counters (`00025`–`00125`), close `- kopp ar.`, and overwritten digit `77330` directly on PDF pp. 64–65 (crops saved in `crops/`).
- [x] known-keys: applied the published `swet1921` decimal table, order pool (`050`, width 30), and fixed Russian dinome table unchanged; decoded 316/317 pairs immediately to exact length `634`.
- [x] print: no published cleartext edition of dispatch 187 was consulted or required.
- [x] key-rebuild: no key refitting performed; this is a pure fixed-key transfer from `targets/swet1921/`.
- [x] retry: incorporated Brice Dudout's blind digit-plate verification (`99971`, `14292`, `59649`, `70458`, `80147`), zoomed `-2164` and `77330` (`crops/p65_close_sig.jpg`), and verified `80050` is the miswritten running counter `00050`.
- [ ] physical: a second intercept (e.g. NARA M316 or Soviet outgoing copy) would confirm the omitted leading digit of `-2164`, group 42 (`70458` -> `домбс[ки]й`), and minor enciphering slips (`девяшисто`, `поши`, `инсла`, `оконбтельно`, `удадити`).

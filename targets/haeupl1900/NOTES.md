# Maria Häupl Ternary Digit-and-Dot Postcards, Oberperfuss & Kematen (c. 1900–1905; Catalogues 7260 & 7261)

Status: no write-up (solved by others first: Raimund Mair's readings of both cards, comment-72822 on innsbruck-erinnert.at, 29 Mar 2026; perwich1670 precedent, decided in review round 19). Reading: read (36 of 37 cipher words exact across both cards, `0.9730`: cat. 7260 Oberperfuss 25/26 = `0.9615` + cat. 7261 Kematen 11/11 = `1.0000`).

## 1. Prior work & contribution
- **Prior solution:** On 29 March 2026, **Raimund Mair** posted readings of both cards (*"Obere Karte"* and *"Untere Karte"*) in comment-72822 on `innsbruck-erinnert.at`, without linking each reading to its facsimile or providing a sign-by-sign transcription.
- **This contribution (`agp1p7`):** Sign-by-sign transcription of both private-collection facsimiles (`Klieber_1.webp` and `Klieber_3.webp`, linked in `sources.tsv` and not republished), unified ternary key table (`key.tsv`), mechanical replay, and confirmation that catalogue **7260** (*Gruss aus Oberperfuss*) is Mair's *"Obere Karte"* and catalogue **7261** (*Gruss aus Kematen*) is his *"Untere Karte"*.

## 2. Shared key (`key.tsv`)
Digits `1..8` followed by `1`, `2`, or `3` dots in alphabetical order (`4. = ch`, `7.. = v`, `7... = u`), with diaeresis dots above `5...` (`ö`) and `7...` (`ü`) on 7260, and spare slot `8...` used for `ü` on 7261.

## 3. Cards
- **`cards/7260/` (Gruss aus Oberperfuss, Klieber_1, 122 symbols, 25/26 words exact):** 9 lines across central block, lower-right corner, right vertical margin, and inverted top margin.
- **`cards/7261/` (Gruss aus Kematen, Klieber_3, 48 symbols, 11/11 words exact):** 4 lines signed *Baar* to *Midele*.

## Transcription doubts
- `cards/7260` L07/L08 single slip (1 marked word in 26) - read: bracketed in `cards/7260/reading.md`; checked: image (`Klieber_1.webp`), decode, Mair's 29 Mar 2026 reading.
- `cards/7261` all 48 tokens - read: exact (`11/11` words); checked: image (`Klieber_3.webp`), decode, Mair's 29 Mar 2026 reading.

## Escalation
- [x] siblings: grouped both Maria Häupl cards (cat. 7260 Oberperfuss and cat. 7261 Kematen) into this single target (`targets/haeupl1900/`).
- [x] clear-pages: inspected printed captions (*Gruss aus Oberperfuss* / *Gruss aus Kematen*) and publisher numbers on `Klieber_1.webp` and `Klieber_3.webp`.
- [x] known-keys: verified the shared ternary digit-and-dot key across all 170 tokens of both cards.
- [x] print: checked Raimund Mair's 29 Mar 2026 comment-72822 on `innsbruck-erinnert.at` (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py haeupl1900 --check`) across both cards.
- [x] retry: confirmed every dot count on both high-resolution scans.
- [n/a] physical: both high-resolution facsimiles are clear and leave zero illegible tokens.

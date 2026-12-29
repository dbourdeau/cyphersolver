# saba203: Jerusalem, Hagios Sabas cod. 203 (15 July 1634): the unread invented-sign surname of Laurentios of Cyprus

Status: finished (Laurentios of Cyprus's invented-sign alphabet applied unchanged to the 1634 manuscript leaf; 7/7 signs, 1/1 word, 0 holes).

Jerusalem, Library of the Greek Orthodox Patriarchate, Hagios Sabas cod. 203 (Evangelio-Apostolos, dated 15 July 1634), colophon after the end of quire `λς´` (36). Microfilmed in 1949–1950 for the Library of Congress (`https://www.loc.gov/item/00279394045-jo/`, frame `0315`, public domain). Described in Athanasios Papadopoulos-Kerameus, *Ἱεροσολυμιτικὴ Βιβλιοθήκη* II (St. Petersburg, 1894), p. 309.

## How the cipher works

Laurentios of Cyprus used an invented-sign monoalphabetic substitution in which each Greek letter is represented by a fixed geometric or dotted stroke (for instance, `<` with two dots for `κ`, an arch `∩` for `υ`, a dotted horizontal bar for `π`, a looped `б`-stroke for `ρ`, a dotted reversed-c `϶` for `ε`, a `4`-shape for `ο`, and a plain hollow reversed-c `ɔ` for `σ`). This alphabet is independently established from two sister manuscripts written by Laurentios and his pupil Gregorios Mavrothalassites in 1635–1638: Hagios Sabas cod. 587 (51 signs, P-K II pp. 602, 750) and Hagios Sabas cod. 583 (three lines, P-K II pp. 599, 750).

On the 1634 leaf (`00279394045-jo` frame `0315`), the closing cipher line has two words separated by a middle dot:
- Left word (in the separate Byzantine 9+9+9 numeral-reversal cipher, already read in print by P-K II p. 309; context only here, not part of `key.tsv`): `ο θ Η ϡ´ εν ψ ϙ λ ω` -> **`Λαβρέντιος`** (`ο=λ, θ=α, Η=β, ϡ=ρ, ε=ε, ν=ν, ψ=τ, ϙ=ι, λ=ο, ω=σ`, phonetic spelling of `Λαυρέντιος`; the manuscript shows small capital `Η` = `β` at position 3 and post-Byzantine cursive koppa `ϙ` = `ι` at position 8 where P-K printed `ν` and `η`).
- Right word (in Laurentios's invented-sign alphabet, left unread as `————` in P-K II p. 309):
  `K(<..)` -> `κ`, `N(∩́)` -> `ύ`, `D3(−̈)` -> `π`, `B(б)` -> `ρ`, `E(϶)` -> `ε`, `Q(4)` -> `ο`, `C(ɔ)` -> `ς` = **`Κύπρεος`** ("Cypriot", Laurentios's regular phonetic spelling of `Κύπριος`/`Κυπραῖος`, matching `Κυπρέου` in `taphos415` and `Κύπρεος` in Saba cod. 583).

## What was happening

In July 1634, the Cypriot monk Laurentios copied this lectionary (*Evangelio-Apostolos*) at the Monastery of the Archangel in Jerusalem at the expense of the spiritual father Damaskinos, as recorded in the clear colophons at the end of quire 36 (frame `0315`: *"Completed on 15 July 1634 through the assistance and expense of the holy spiritual father papa kyr Damaskinos; and the scribe [is]..."*) and on f. 335r (frame `0346`: *"1634, 15 July, written in Jerusalem, at the Archangel"*, signed with a clear monogram `Λ(αυρέντιος) Κύπρ(ιος)`). Laurentios frequently disguised his name and Cypriot homeland across his Jerusalem manuscripts using three different ciphers: 24-letter Greek Atbash (`taphos415`, 1625/26), Byzantine 9+9+9 numeral reversal, and his personal invented-sign alphabet (Saba cod. 203 in 1634, cod. 587 by his pupil Gregorios in 1635, and cod. 583 in 1638).

## Earlier work

Papadopoulos-Kerameus (*Hierosolymitike Bibliotheke* II, 1894, p. 309) read the first cipher word (`Λαυρέντιος`) and reproduced the following invented signs with a defective woodcut that fused signs 1–2 (`<..` + `∩́`) and 3–4 (`−̈` + `б`) into blurred ligatures, leaving the word completely unread (`Λαυρέντιος ————`). Later, in the Addenda to the same volume (p. 750), he deciphered the invented-sign colophons of Saba cod. 583 and cod. 587 and cross-referenced Saba cod. 203 (p. 309), but never returned to read the `————` blank on p. 309. No earlier reading of these seven signs was found in Papadopoulos-Kerameus, Gardthausen, DECODE, or web searches.

## Verification

- **Blind second-reader image check (29 Dec 2026, AI agent):** Given only the zoomed full-resolution LoC crop of frame `0315` and the Saba 587 sign table (`P-K II p. 602`), a separate blind AI agent identified all 7 invented signs in order (`K N D3 B E Q C`) as **`Κύπρεος`** (7/7 = 100% agreement, 0 doubts), confirmed the closing mark at right is an end-of-line flourish, and verified `οθΗϡ´ενψϙλω` = `Λαβρέντιος` on the left half. No person has checked the reading.
- **Key independence:** Every one of the 7 signs used in Saba cod. 203 is independently fixed by Saba cod. 587 (51/51 signs) and Saba cod. 583 (P-K II pp. 599, 602, 750).
- **Replay (`docs/_replay.py saba203 --check`):** 7 of 7 signs (100.0%), 1 of 1 word exact, 0 unmarked differences.
- **Control (`control.py`):** tested against 20,000 random injective 7-letter assignments scored with `lang/lm.py` (`el-phonetic`). (Exact control line recorded in `profile.json`.)
- **Measured counts:** Image-only unambiguous = **7/7 signs (100.0%)**, 1/1 word; main count = **7/7 signs (100.0%)**, 1/1 word, 0 holes.

## Remaining gaps

- No check by a person (`workable`, left for maintainer/human review). All 7 cipher signs on the manuscript leaf are read unambiguously.

## Transcription doubts

- None on the 7 invented signs (`K N D3 B E Q C`). In the preceding numeral-reversal word (context only), position 8 (`ϙ`, cursive `ч`-shaped koppa = `ι`) is graphically close to `γ` in isolation, but koppa is standard in post-Byzantine numeral reversal and is fixed by the name `Λαβρέντιος`.

## Escalation

- [x] siblings: checked Laurentios of Cyprus's sister Jerusalem manuscripts in Papadopoulos-Kerameus I–II (`taphos415` Atbash, `Saba 587` and `Saba 583` same invented-sign alphabet); `Saba 583` and `Saba 587` were already read in print by P-K II p. 750 and are not digitized on LoC.
- [x] clear-pages: checked the rest of the colophon on frame `0315` and the clear closing colophon on f. 335r (frame `0346`, signed `Λ(αυρέντιος) Κύπρ(ιος)`), which directly confirms the homeland reading `Κύπρεος`.
- [x] known-keys: Laurentios's invented-sign alphabet from Saba cod. 587 (51/51 signs) matches 7/7 signs unchanged.
- [x] print: checked Papadopoulos-Kerameus II (1894), pp. 309, 599, 602, and 750 on rendered scans; no earlier reading of the p. 309 blank found.
- [n/a] key-rebuild: 17-sign manuscript inventory transcribed directly in `key.tsv`.
- [x] retry: full-resolution LoC IIIF image (`4461x2978`) downloaded and blind-checked by a second AI reader.

# Moscow (Lev Karakhan) to Tashkent, cipher "Fatma" dispatch no. 385, 15 February 1921 (catalogue 6247)

Status: read in part. **68 of 113 words (60.2%)** stand verbatim in strict modern spelling from `key.tsv` (`45` holes). **75 of 113 (66.4%)** hold when telegraphic `и/й` and `е/э` are taken as one sign (counting six folded spellings plus the literal 2pl indicative `воздерживаетесь`), and **60 of 113** remain without the two radio-fade pairing shifts (`67` folded).
Key state: recovered (96 of 100 pairs occur; `47`, `73`, `74`, `89` do not occur).

Polish intercept, Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.653, part 2, PDF pp. [12](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=12), [13](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=13), [14](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=14), and [15](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=15) (Polish foliation 141–144 / 123–126): 288 five-digit groups on a typewritten Hughes relay copy from `Stała Stacja Lwów` (Nr 298, 22 February 1921, 16:00, Sgt. Piotuch). The scans are linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [replay](replay.py) · [output](decryption.txt) · [word table](words.tsv) · [Russian](reading.md) · [English](translation.md) · [Prior art](PRIOR_ART.md)

## What it says

Lev Karakhan (Deputy People's Commissar for Foreign Affairs in Moscow) reprimands the NKID representation in Tashkent (`tchk de msk`, headed by D. Yu. Gopner) because signature dispatch no. 372 arrived simultaneously in clear and in cipher under identical numbers and signatures, without even a note on the open copy that Comrade K. Vinogradova had enciphered it. Karakhan calls this a crime, orders those directly responsible held to strict account, and declares the cipher `«Фатьма»` (*Fatma*) completely compromised. After a brief radio-fade gap concerning the Tashkent cipher section and an inquiry involving Yakov Surits (RSFSR representative in Kabul), Karakhan rules that ciphers are established solely by the Center, rejects all keys sent from Tashkent as extremely unreliable, and announces that Marcel Rosenberg (documented in *DVP SSSR*, Vol. IV, pp. 714–715, 799–800 note 106, departing Moscow in April 1921 via Tashkent to reach Kabul on 26 May 1921 as senior secretary of the RSFSR legation) will bring new ciphers and detailed instructions for Tashkent and Surits. Three days later (18–24 February 1921), intercepted Moscow–Tashkent wires in CAW `I.301.8.653` (`#6248`, `#6249`, `#9519`, `#10612`) use a different three-digit codebook labeled `ZLATA`.

## Cipher and key

The system is an untransposed 100-pair Cyrillic homophonic substitution (`00`–`99`), naming itself `«Фатьма»` inside the plaintext, in the same structural family as the spring-1920 Moscow–Tashkent cipher (`moscow1920tchk`, `#12166`, different random table):

- **Leading single-digit offset:** the opening group `61215` starts with one indicator digit `6`, followed immediately by `12` (`п`) and `15` (`о`) opening `подписной № три семь [д]ва...`.
- **Continuous text and punctuation pairs:** no word spaces (`ё -> е`, `ъ` absent, intact words fold `й -> и` and `э -> е`), with five dedicated punctuation/symbol pairs: `.` (`37`, `58`, `82`), `"` (`51`, symmetrically framing `"фатьма"`), and `№` (`68`).
- **Double avoidance:** 96 active pairs (`IoC = 0.01376`) show zero immediate self-repeats (`0` vs `9.73` expected under i.i.d., `p ≈ 5.9e-5`), avoiding identical consecutive pairs on double letters (`нн`, `мм`, `сс`).
- **Unused pairs:** `47`, `73`, `74`, `89` do not occur in the aligned 710-pair stream.

### Pair support across the 96 active pairs

- **77 of 96 pairs** (`76` under strict modern orthography) are fixed by at least two distinct exact words (`83 of 96` when unslipped letters inside repaired words are included: `11=г`, `50=ь`, `57=г`, `84=я`, `94=о`, `99=п`).
- **5 of 96 pairs** are punctuation or symbol pairs (`37=.`, `58=.`, `82=.`, `51="`, `68=№`).
- **4 of 96 pairs rest on one exact word only:** `48=к` (`каких`, 1×), `52=ю` (`ключи`, 1×; absent from the opening training slice and set by hand), `81=с` (`существу`, 1×), `96=е` (`розенберг`, 1× exact plus 1× slip in `ее` for `же`).
- **4 of 96 pairs rest on one repair only (zero exact words):** `76=б` (`б[ы]`, 1×), `85=й` (`[раб]отой`, 1× right after radio-fade seam `d742` — doubtful as `й` because all six intact `-ой/-ий/й` words fold `й -> и`, so `85` may equally be `и` or unresolved), `93=е` (`телеграм[м]у`, 1×), and `98=г` (`телеграм[м]у`, 1×).

## How the key was recovered

Method: **key recovered from ciphertext-only**.

1. **Sheet cleanup before key search:** Removing the leading digit `6` of `61215`, the margin-wrap duplicate `12062` at p. 12 line 3 group 8 (which uniquely lacks a trailing comma and tally dot and is re-typed with both at p. 13 line 1 group 1), and two overt four-digit-prefix false-start groups (`22702` before `22703` on p. 13 line 2; `03643` before `03646` on p. 13 line 4) leaves 1,424 digits (1,422 payload + terminal `00` fill in `01100`).
2. **Held-out test (local freeze, not registered on issue #1023):** The wire was split locally before solving into training `pairs[0:560]` and frozen end `pairs[560:709]` (23 lexical words). Multi-order Russian character simulated annealing (`2+3+4+5`-gram out-of-sample *DVP SSSR* Vols. IV–VI model, calibrated on synthetic *DVP SSSR* Vol. III Russian) ran on `pairs[0:560]` only. The frozen end was scored across three sequential solver runs: unmasked 4-gram (`-1.7611`), unmasked multi-order (`-1.6890`, `4/23` exact folded words), and multi-order after detecting a frequency drop inside training `[370:465]` and masking that span inside training only. That train-only table scores **`-1.3523`** on the frozen end against **`-2.0003 ± 0.0649`** for ten frequency- and double-preserving shuffles (none of ten higher, `z = +9.99`), reading **8 of 23 whole words** (`7` strict: `все`, `ими`, `к`, `секретных`, `вам`, `и`, `привезет`, plus folded `краине`, and ten more words within 1–2 letters naming Surits and Rosenberg). Fresh random restarts on the same masked training slice reproduce `87/87` (`100%`) active training pairs identically; synthetic out-of-sample Russian plants with random 96-pair tables recover `94/94` (`100%`) clean pairs (`128/128` words) and `92/94` (`97.9%`) pairs under 5% single-digit noise.
3. **Full-wire refit and manual edits:** After the held-out check, the middle span was re-aligned at offset 1, simulated annealing was refit on all 710 pairs (`-1.1221`), and **16 values were set by hand** (`06=з`, `08=а`, `32=ц`, `37=.`, `43=ф`, `51="`, `52=ю`, `58=.`, `66=ш`, `67=у`, `68=№`, `71=и`, `76=б`, `82=.`, `96=е`, `97=ф`), including `52=ю` (absent from training). The tail count of `17/23` folded (`15/23` strict) under the final table is post-hoc after full-wire fitting and hand edits, not a blind held-out result.
4. **Two pairing shifts and swapped groups `00591 68225`:** Neither the header nor the footer gives a group count, and the scan shows regular commas and tally dots across `68344` (p. 13 line 17), `61558` (p. 14 line 4), and `00591 68225` (p. 14 line 12). Key-free pair statistics show the middle block `[d742:d924]` is misaligned at offset 0 (hits on the four unused pairs `47, 73, 74, 89` fall from `3` to `0` and pair-frequency cosine similarity with the rest of the wire rises from `0.5402` to `0.6265` at offset 1), but **the exact cut points `d742` and `d923`, and the swap `00591 <-> 68225`, were chosen because they give Russian**. `decryption.txt`, `words.tsv`, and `replay.py` leave `00591 68225` unswapped (0 exact words there); removing the two radio-fade pairing shifts as well leaves **63 of 113** strict exact words (**70** folded), with segments 1 and 3 unchanged.
5. **Whole-text statistical validation:** `ru_validate.py` runs `docs/_validate.py` on all 697 Cyrillic letter pairs (`validation.tsv`, 13 punctuation pairs and 2 fade seams marked `?`) using the `stomoniakov1921` Russian Wikipedia 4-gram model (`ru-caw`), passing both random-key and shuffled-refit nulls while its `--control` shuffled-refit fake does not pass.

## Word count

- **68 of 113 words (60.2%)** match strict modern spelling verbatim from `key.tsv` (`45` holes); excluding abbreviation `тов` and initial `к` gives `66/113` (`58.4%`), or `67/113` if counting the valid 2pl indicative verb `воздерживаетесь`.
- **75 of 113 (66.4%)** hold when `и/й` and `е/э` are taken as one sign (six telegraphic spellings: `подписнои`, `открытои`, `ето`, `строгои`, `краине`, `сведении`, plus verbatim `воздерживаетесь`).
- **60 of 113** strict (**67** folded) remain without the two radio-fade pairing shifts (and without swapping `00591 68225`).
- `docs/_replay.py fatma1921 --check` reproduces all 113 words with **72 exact, 41 marked, and 0 unmarked**.

## Transcription doubts

- 46614 (p. 13, L1 g2, pos 3: 6 vs 8) - read: 46614; checked: image, decode, transcription; closed lower bowl of 6 on full-resolution PDF scan matches blind transcription and gives `66=ш` in `зашифрованном`.
- 56220 (p. 13, L1 g5, pos 2: 6 vs 5) - read: 56220; checked: image, decode, transcription; curved upper hook of 6 without flat top bar of 5 matches blind transcription and gives `56=н` in `зашифрованном`.
- 35638 (p. 13, L5 g4, pos 5: faint 8 vs 3) - read: 35638; checked: image, decode, transcription; faint rounded top loop of 8 matches blind transcription and gives `84=я` in `имется` (`име[е]тся`).
- 31845 (p. 13, L8 g3, pos 3: 8 vs 9) - read: 31845; checked: image, decode, transcription; closed lower loop of 8 matches blind transcription and gives `18=ч` in `счицаек` (`счи[т]ае[м]`).
- 29142 (p. 13, L14 g7, pos 2: very faint 9 vs 0) - read: 29142; checked: image, decode, transcription; faint upper closed loop and right descending stem favor 9 over 0 on full-resolution scan, matching blind transcription and giving `91=а` in `зашифрована`.
- 16945 (p. 13, L16 g5, pos 3: very faint 9 vs 2) - read: 16945; checked: image, decode, transcription; faint upper loop and bottom-left dot without horizontal base bar of 2 match blind transcription and give `69=с` in `просим`.
- 59009 (p. 13, L6 g4, pos 4: dropped oval 0) - read: 59009; checked: image, decode, transcription; small oval `0` typed half a line below baseline matches blind transcription and gives `00=о` in `чло` (`ч[т]о`).
- 53955 (p. 14, L1 g4, pos 4: slightly faint 5) - read: 53955; checked: image, decode, transcription; kept as `5` matching blind transcription, leaving `55=р` slip in `считрем` (`счит[а]ем`) unemended in `transcription.txt`.
- 68044 (p. 14, L11 g1, pos 1: heavily overstruck 6 over 8/5) - read: 68044; checked: image, decode, transcription; heavier upper strike is `6`, giving `36=ы` in `присланные`.
- 77133 and 91099 (p. 14, L13 g4 pos 5 chipped 3; L13 g5 pos 4-5 very faint 99) - read: 77133 91099; checked: image, decode, transcription; match blind transcription and give `39=т` in `ведет` and `99=п` in `провалу`.

## Remaining gaps

- Radio-fade losses at `d742` (p. 13 L17 g3, `68344`: `внимательн[о] [...] [раб]отой`) and `d923` (p. 14 L4 g2–3, `61558 59131`: `пер[?...] [те]леграмма`) - blocker: illegible; missing radio digits on the sole surviving Lwów Hughes copy.
- 30 single-copy transmission slips, clerk omissions, garbled demonstrative (`оиа` `[?эта/сия]`), and swapped adjacent groups `00591 68225` (p. 14 L12) - blocker: needs-physical-access; all verified as typed on the only surviving intercept sheet, so another reception or the Moscow sending copy is needed.
- 4 unused cipher pairs (`47`, `73`, `74`, `89`) and uncertain post-fade single-use `85` (`й` vs `и`) - blocker: no-key-material; the four pairs never occur in `#6247`, and no other intercept using `«Фатьма»` has been found.

## Escalation

- [x] siblings — Checked all digitized pages of CAW-WBH `I.301.8.653` and 247 CAW Soviet intercepts for a second copy or another wire in `«Фатьма»`; none found (three days later Moscow–Tashkent intercepts switch to `ZLATA`).
- [x] clear-pages — Verified pp. 12–15 headers, clear date, and intercept footer on full-resolution PDF scans; zero contemporary Polish Cipher Bureau glosses or translations survive.
- [x] known-keys — Compared against all 53 unique 1919–1923 Cyrillic two-digit tables on `upstream/main` (including `moscow1920tchk`, `z = +0.14`) and all five CAW `I.301.8.631/1–5` solved-cipher notebooks; no match.
- [x] print — Searched *DVP SSSR* Vols. II–VI, Polish histories (Nowik, Pepłoński), DECODE, Cryptiana, `ww1ciphers.com`, Zenodo, and GitHub (see [PRIOR_ART.md](PRIOR_ART.md)); no printed text located.
- [x] key-rebuild — Masked the misaligned middle zone inside training, refit multi-order simulated annealing across all 710 pairs, verified reproducibility from fresh seeds and synthetic Russian controls, and audited every pair's word support.
- [x] retry — Performed an internal blind re-transcription of all 288 groups (1,440/1,440 exact agreement) and verified every bracket against `decryption.txt` and `docs/_replay.py`.

## Prior work

Catalogue `#6247` is open, and searches across Cyphersolver, CAW `I.301.8.631/1–5` and `653`, *DVP SSSR* Vols. II–VI, Polish and Russian histories, DECODE, Cryptiana, `ww1ciphers.com`, Zenodo, and GitHub found no earlier key or reading (see [PRIOR_ART.md](PRIOR_ART.md)). Closed Moscow archives (AVPRF/RGASPI) and unindexed physical CAW folders remain unchecked (`prior_solution.exists = "unknown"`).

## Sources, credit, and AI disclosure

Archive scans: Central Military Archive, Military Historical Bureau (CAW-WBH), Warsaw, NDWP Division II, I.301.8.653, part 2, PDF pp. [12](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=12)–[15](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=15) (public archived PDF; linked, not included). Catalogue entry `#6247`: Daniel Bourdeau. Whole-text statistical validation (`ru_validate.py`) uses the `stomoniakov1921` Russian Wikipedia corpus by `tttzqw` with Gemini 4 Carbon. Craig Vander Galien directed the work and takes responsibility for the submission.

**AI disclosure:** Solved and packaged with Google Gemini 4 Neon; internal model review by Google Gemini 4 Carbon (blind scan re-transcription of all 288 groups, fresh-seed solver and control reruns, pair-support and strict-word audits, historical check). All model checks were internal. No person has checked the full reading yet.

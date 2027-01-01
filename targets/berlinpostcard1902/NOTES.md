# Cipher postcard to H. Johannessohn, Berlin, 29 November 1902 (catalogue 5308)

Status: read in part

The writer asks about a Wannsee card, says he will meet his sweetheart that evening, and asks after the recipient's wife. The strict count is 26 of 41 cipher words.
[Source photograph](https://api.hcportal.eu/media/2769/cpc_1902-11-29_DE_Berlin_DE_Berlin__pic.jpg). Images are linked; reuse terms for republication were not verified.
The [German reading](reading.md), [English translation](translation.md), [transcription](transcription.txt)
and [literal decryption](decryption.txt) cover the message on the card.

An initial German sign key was inferred from the cipher rows and compared with a ciphertext-only annealing search. The frozen key yielded 7 of 12 exact lexicon hits
on reserved groups in a local test without a public freeze registration. Later image decisions do not
change that result. The full-text statistical test and the literal replay can be rerun independently of it.

## AI disclosure

OpenAI GPT-6.3 Astra transcribed and recovered the key. Anthropic Claude Opus 5.5 made a separate image transcription and challenged the reading. OpenAI Codex packaged and checked the files. No person has collated the signs against the original. See [prior art](PRIOR_ART.md) for the unchecked DECODE record and earlier work.

## Transcription doubts

- C and M (b/t and d/u) - read: t and d in the fixed key; checked: image, decode, transcription; the marks do not separate consistently in the available scan. The alternate readings are marked.
- Row 4 hätte and row 10 sonst? - read: written umlaut bar and question mark; checked: image, decode, transcription; the final hook has the writer's dot.
- R6 Karte and R11 Frau - read: ch sign and the same f loop as in Flamme; checked: image, decode, transcription; r and u remain repairs.

## Remaining gaps

- Opening epithet, time and last two groups - blocker: too-short. Unvalued forms occur only in these short groups. The closing is also crowded and watermarked.
- b/t curve and d/u loop - blocker: needs-physical-access. Two blind copies and a comparison of the available full-resolution crops give no consistent shape distinction. A better view of the original or a parallel card could settle it.
- [sch]on, [z]usammen and Wannseeka[r]te - blocker: illegible. The written forms do not produce the expected words. The sign in Karte is explicitly the ch sign. The intended signs have no parallel witness.

## Escalation

- [x] siblings - Public catalogue and archive screens identified no other card with the same key.
- [n/a] clear-pages - The photograph contains no parallel clear version of the cipher message.
- [n/a] known-keys - No corresponding written key surfaced in accessible public sources. DECODE requires login.
- [x] print - The catalogue, literature, repository and deposit searches are recorded in PRIOR_ART.md.
- [x] key-rebuild - A separate ciphertext-only search compared the proposed key against competing keys.
- [x] retry - The original image and blind copies were compared again for the marked forms.

## Independent verification (1 January 2027)

An independent blind visual check of the primary HCPortal scan (`cpc_1902-11-29_DE_Berlin_DE_Berlin__pic.jpg`, 3410×2265) was run for Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). All eleven lines were transcribed from cropped line strips before opening the repository transcription, key, decryption, reading or notes. No person collated the signs against the original, and no human sign check is claimed.

- **Body alignment (L1–L10 and L11 words 1–2):** 178 of 178 cipher tokens match `transcription.txt` in position and word division. Zoomed 3×–4× comparisons confirm the graphic split between curved-stem `O` (`ch`, 8/8, including L6 `Wannseeka[ch]te`) and straight double-barred `Q` (`h`, 4/4), as well as the looped `M` vs loopless `N` split on the card (all three `M`-for-`u` tokens fall in the diphthong `au`: `JBAM-`, `AMg`, `gEAM`).
- **Closing line discrepancies (L11 words 3–4):** At 4× zoom, L11 word 4 (`HDQEAJ-!` in `transcription.txt`) opens with `DH` (`+` followed by the long descending `H` of L1 `FAGABHDGGDE`, transposed in the repository copy), continues `QEA`, and ends with `+` (`D`, misread as `J`) followed by a watermarked `L`-like (`4`-shaped) sign and the final `/` word separator (transcribed as `-!`), yielding `DHQEAD[L]` (with `H = p`, `Ephraem`, matching `Alter Kanal[p]enner` in L1, though left unamended in the frozen files). In L11 word 3 (`RMIv`), a separate `E`-like `7`-hook sits between `R` and `M` (`REMIv`).
- **Additional graphic observations:** In L5 `AKG` (`[sch]on`), the first glyph carries a tall overarching left crescent rising well above both stems, distinct from all 19 other `A` tokens on the card (consistent with a hapax `sch` ligature rather than `a`). Across the 18 `C`/`c`/`s` tokens, all 6 `b` instances show a compact smooth `2`-curve without a left mid-stem notch, whereas 10 of 12 `t` instances show a taller `{`-notched stem (`heute` is smoother; the second `t` of `hätte` is the angular `c` variant; L2 `lebst`, L4 `sonst` and L10 `sonst?` share the tall bracket shape coded `s` in L5 `Nachricht`). L10 has a faint `/` before `?` (as in L3 `GKO / ? /`) and a tight `/` after `LAOC`; the clear date line ends with a period (`Berlin, d. 29. 11. 02.`).
- **Hashes, replay and validation:** All 8 entries in `SHA256SUMS.txt` match byte-for-byte. `docs/_replay.py berlinpostcard1902 --check` reproduces identically (41 words: 26 exact, 63.4%, 13 marked, 0 unmarked, 2 unread; 181 units: 163 exact, 90.1%, 18 marked, 0 unmarked). `docs/_validate.py berlinpostcard1902` reproduces identically (181 mapped tokens, 7 unread, 21 types, score `-2.362`, random keys `-6.184` z `7.3` p `0.005`, shuffled refit `-3.647` z `13.6` p `0.1429`, annealer power `-2.315`, verdict `pass`).

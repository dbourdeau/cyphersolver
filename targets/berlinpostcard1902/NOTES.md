# Cipher postcard to H. Johannessohn, Berlin, 29 November 1902 (catalogue 5308)

Status: read in part

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The writer asks whether his friend is still alive, asks after a Wannsee card, mentions a meeting with his sweetheart that evening, and signs off as Ephraem. The [German reading](reading.md) gives 35 of the 41 words directly from the key. Compare the [literal decryption](decryption.txt), [transcription](transcription.txt), [translation](translation.md) and [prior work](PRIOR_ART.md). The [original photograph](https://api.hcportal.eu/media/2769/cpc_1902-11-29_DE_Berlin_DE_Berlin__pic.jpg) is linked only.

## Two shapes within each of two earlier labels

The two curves in *lebst* give the most useful comparison. In the 3410 by 2265 image they measure 48 pixels for b and 73 for t. Both are between the same two word dividers. Across the card the six short forms span 48 to 58 pixels, the twelve tall forms 71 to 114. This reads blos, lebst, the second part of glaube, Abend, bis and Abends. The tall right end of Nachricht agrees with the long return in sonst. The other transcription also has this curve.

The looped d in du has a long right stroke reaching below the bottom of the left loop. For all five proposed d signs the right foot is level with or below the loop. In glaube, auf and Frau it is 11 to 20 pixels higher and the connector turns down. This is a second form of u. It is distinct from the ordinary open u in du. The raised foot is also present before the signature, in a word left unread.

See [landmarks.tsv](landmarks.tsv). The points are approximate hand locations in the original image from the top left. For each point inspect a square of 13 pixels on a side. Use rows with at least three pixels whose green value is below 155. For a curve, measure from the first such row of the top square to the last of the lower square. For a loop, subtract the last such row of the left square from that of the right. Look for the actual return of the pen. A large unrestricted box also catches the adjacent sign or the collection mark. This is a check on located features of the image.

The table records line, group and sign in the first transcription, counting a detached question mark as a group. Letter guesses were known when the points were selected. For each word the closest short and long examples in the other words define a midpoint. Abend and Abends are omitted together, as are the two instances of sonst. The midpoints recover every classified example. Using only the first six rows to set the midpoints also separates the remaining signs. Repeating both tests at 145, 165 and 175 leaves the classifications unchanged. These tests are retrospective.

## The closing name and the signs H and F

On row 11, the final group reads `D H Q E A D L!` (`Ephraem!`). Its second sign `H` matches the sixth sign of row 1 group 2 (`F A G A B H D G G D E`, `Kanalpenner`), and its final sign `L` matches the ordinary `m` glyph of *meine* (6.1), *komme* (7.2), *mit* (8.5), *meiner* (9.1), *Flamme* (9.2) and *macht* (10.5) underneath the gray watermark stroke across the lower right. Reading that final sign as `L` gives *Ephraem* as a second independent word for `H = p`, which in turn reads *Kanalpenner* and supplies a second exact word for `F = k` alongside *komme* (7.2). Every one of the 21 sign values in `key.json` now appears in at least two distinct word families.

## Transcription doubts

- C and M - read: C for the tall curve, b for the short one, M for the low right foot, u for the high foot. Checked: image, decode, transcription. The long marks formerly labelled c and s are now C.
- R11, closing - read: REuIv DHQEADL!. Checked: image, decode, transcription. There is a small hook after R in R11.3, which stays unread because R and v have no second witness. In R11.4, H matches R1.2 sign 6 and the final mark matches the ordinary L (m) under the gray watermark stroke.
- R4 marked a and R6 double bar - read: Ä and O. Checked: image, decode, transcription. The bar stands over a single a. The sign after the second a of the long word on R6 is ch.
- R5.2, first sign - read: A; checked: image, decode, transcription; it has a tall crescent at the left that no other A of the card has (PR #5998), so it is probably a separate sign for sch. It occurs once, so the value has no second witness and *schon* stays a hole.

## Remaining gaps

- Hour and penultimate group (R8.3 TU, R11.3 REuIv) - blocker: too-short. The two time signs have no equivalent in the ordinary date, and R and v in the word before Ephraem have no second witness.
- Hätte (R4.4) - blocker: too-short. Only one a on the card carries the overbar, so Ä remains unconfirmed by a second word.
- Schon, Wannseekarte and zusammen - blocker: illegible. The ordinary a cannot give sch under the established key. The curved double bar in Karte reads ch where the noun calls for r. The three-armed initial of zusammen is unique.

## Escalation

- [x] siblings - The public catalogue and collection checks gave no second card with this alphabet.
- [x] clear-pages - The address side identifies the recipient and shows no key. Compare the clear date on the picture.
- [x] known-keys - No corresponding public key located. DECODE needs a login.
- [x] print - See PRIOR_ART.md for limitations on the name check.
- [x] key-rebuild - Rechecked the old classes over all eleven lines. The first eight rows and the frozen reading of seven of twelve reserved words remain in fit.json and test.json.
- [x] retry - The whole-card language check and replay use the new key. Unconfirmed words are withheld even if part of one matches the table. Separating b/t and u/d adds eight words over the first edition (blos, lebst, glaube, auf, Abend, bis, Abends, Frau), reading the final sign of R11.4 as L = m adds Ephraem and Kanalpenner (supplying two word families for both H = p and F = k, keeping komme exact), and withdrawing singleton Ä leaves h[ä]tte bracketed (26 + 8 + 2 − 1 = 35 of 41 exact).

## AI disclosure

OpenAI GPT-6.3 Astra transcribed and recovered the key. Anthropic Claude Opus 5.5 made a separate transcription and challenged the reading. OpenAI Codex prepared the files and measured the b/t and d/u signs. Google Gemini 4 Neon inspected the row 11 closing crops against the other L and H signs and updated the transcription and replay. No human collation of the signs is claimed.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. The comparison was made with a copy of this folder from before 24 December 2026. The transcription has changed since: row 11 now ends REuIv DHQEADL!, as he reads it too, the b and t forms are separate signs, and the count is 35 of 41 words, not 26. The figures of the last point below (26 of 41, 163 of 181, the scores) are those of the older copy. In the review rows 5 and 11 were looked at in the same scan, not blind: both of his readings of row 11 agree with the present text, and the first sign of *schon* is a form of its own.)

An independent blind visual check of the primary HCPortal scan (`cpc_1902-11-29_DE_Berlin_DE_Berlin__pic.jpg`, 3410×2265) was run for Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). All eleven lines were transcribed from cropped line strips before opening the repository transcription, key, decryption, reading or notes. No person collated the signs against the original, and no human sign check is claimed.

- **Body alignment (L1–L10 and L11 words 1–2):** 178 of 178 cipher tokens match `transcription.txt` in position and word division. Zoomed 3×–4× comparisons confirm the graphic split between curved-stem `O` (`ch`, 8/8, including L6 `Wannseeka[ch]te`) and straight double-barred `Q` (`h`, 4/4), as well as the looped `M` vs loopless `N` split on the card (all three `M`-for-`u` tokens fall in the diphthong `au`: `JBAM-`, `AMg`, `gEAM`).
- **Closing line discrepancies (L11 words 3–4):** At 4× zoom, L11 word 4 (`HDQEAJ-!` in `transcription.txt`) opens with `DH` (`+` followed by the long descending `H` of L1 `FAGABHDGGDE`, transposed in the repository copy), continues `QEA`, and ends with `+` (`D`, misread as `J`) followed by a watermarked `L`-like (`4`-shaped) sign and the final `/` word separator (transcribed as `-!`), yielding `DHQEAD[L]` (with `H = p`, `Ephraem`, matching `Alter Kanal[p]enner` in L1, though left unamended in the frozen files). In L11 word 3 (`RMIv`), a separate `E`-like `7`-hook sits between `R` and `M` (`REMIv`).
- **Additional graphic observations:** In L5 `AKG` (`[sch]on`), the first glyph carries a tall overarching left crescent rising well above both stems, distinct from all 19 other `A` tokens on the card (consistent with a hapax `sch` ligature rather than `a`). Across the 18 `C`/`c`/`s` tokens, all 6 `b` instances show a compact smooth `2`-curve without a left mid-stem notch, whereas 10 of 12 `t` instances show a taller `{`-notched stem (`heute` is smoother; the second `t` of `hätte` is the angular `c` variant; L2 `lebst`, L4 `sonst` and L10 `sonst?` share the tall bracket shape coded `s` in L5 `Nachricht`). L10 has a faint `/` before `?` (as in L3 `GKO / ? /`) and a tight `/` after `LAOC`; the clear date line ends with a period (`Berlin, d. 29. 11. 02.`).
- **Hashes, replay and validation:** All 8 entries in `SHA256SUMS.txt` match byte-for-byte. `docs/_replay.py berlinpostcard1902 --check` reproduces identically (41 words: 26 exact, 63.4%, 13 marked, 0 unmarked, 2 unread; 181 units: 163 exact, 90.1%, 18 marked, 0 unmarked). `docs/_validate.py berlinpostcard1902` reproduces identically (181 mapped tokens, 7 unread, 21 types, score `-2.362`, random keys `-6.184` z `7.3` p `0.005`, shuffled refit `-3.647` z `13.6` p `0.1429`, annealer power `-2.315`, verdict `pass`).

# A cipher postcard to Guinevere Laubenstein, Appleton, Wisconsin, 1908 (HCPortal 1499)

Status: read. All 138 signs have a value and all 37 words are English.
Key state: recovered. 22 letters; J, Q, X and Z do not occur.

Catalogue 11654. Solved by OrjanLax345 (issue #3296).

## The message

> Dear Guin, I soppose that you were rather surprised to have me call you up. Was awfully sorry I didn't see you, but never mind, I will some time. I hope you will ans this. "Kiddo" Ged

The card was posted at Marion, Wisconsin, on 14 November 1908 at 8 p.m. *Guin* is the addressee, Guinevere. The writer signs *"Kiddo" Ged*; who that is, is not known. *Kiddo* may also belong to the sentence before it.

The picture side shows Garfield Avenue in Marion and has a message in clear, about a dance and a vacation. It does not repeat the cipher.

## How the cipher works
Each letter has one sign. A to I are the figures 1 to 9. The other letters are punctuation marks and small signs: ? is R, = is W, a semicolon is O, a dash is N and a dash with a dot under it is S. T has one cross stroke and U has two. Full list in `key.tsv`.

## How it was read
From the cipher alone. OrjanLax345 used the name on the card only to check *Guin*. The order of the steps is not stated.

In the review by the maintainers' AI agent every sign was compared with the scan on HCPortal. Two notes differ from the issue:
- E is the figure 5, with its top stroke set apart at the right. So A to I are 1 to 9 without a gap.
- L6, third sign: a dark dot stands under the dash, on the printed R of "CORRESPONDENCE". It is S, and the word is *was*. The issue read a dash (*wan*) and proposed *was*.

## Count
`decode.py --check` gives 138 signs in 40 pieces between spaces. *aw|fully* and *m|ind* have a gap inside, and *did|nt* runs over two lines, so 37 words, all read.

**Statistical test** (`docs/_validate.py`, `validation.tsv`, model en-modern): pass. The key scores -1.904 a letter; 200 random keys average -7.285, and the best key fitted to shuffled signs reaches -3.880.

## Transcription doubts
- L6 third sign of "was" - read: S; checked: image, decode; the dot lies on a printed letter.
- L2 "soppose" - read: O, as the writer put it; checked: image, decode.
- L10 "this" - read: THIS; checked: image, decode; the postmark lies over H and I.

B, C, F and K occur once each. *but*, *call*, *awfully* and *kiddo* fix them.

## Who read it before
Not solved on HCPortal. Not in the AI Decipherment Register. JOPPA5/hcsolve (hcp-1499) has a tentative transcription and no reading.

## Remaining gaps
None.

## Sources
- HCPortal, cryptogram 1499: https://crypto.hcportal.eu/dashboard/cryptograms/1499
- OrjanLax345, computational-philology-cryptanalysis, commit 025ef94, folder `stream/cat11654`.

## Provenance and licence
Transcription, key and reading: OrjanLax345, MIT License (`LICENSE`; issue #3296, which also allows use in DECODE). The image belongs to the HCPortal collection and is not included; ask before showing it on the site.

## Independent verification (31 December 2026)

(Maintainers' note: this section is the contributor's account. His own copy was not submitted. The address side also has a street line, "702. Derby St.", which the list below leaves out.)

Performed an independent blind verification (kubafracek, with Google Gemini in Antigravity) from the unresized HCPortal master JPEGs before opening any repository transcription, key, reading, or notes files:

- Scans inspected: `pc_hcp_180_pic.JPG` (1785 × 1175 RGB, 902,720 bytes; `https://api.hcportal.eu/media/4557/pc_hcp_180_pic.JPG`) and `pc_hcp_180_adr.JPG` (1785 × 1175 RGB, 956,965 bytes; `https://api.hcportal.eu/media/4558/pc_hcp_180_adr.JPG`), rotated 90° CCW for the cipher text and zoomed 4×–6× on subtle or overlapped glyphs.
- Frozen blind transcription recorded prior to comparison: 10 lines, 156 split stroke-clusters when the detached top bar/tick of figure `5` (`E`) was transcribed separately and the L5 stop and L10 quotation marks were kept; grouped into the 22-sign alphabet, every line matches the repository sign count except L10 where the `9` (`I`) in `this` was initially missed beneath the stamped `D` of the receiving cancel (L1–L9: 8, 12, 13, 15, 11, 19, 16, 17, 15; L10: 12 on card).
- Replay checks: `python -B targets/laubenstein1908/decode.py --check` (`decryption.txt reproduces`; `signs 138, pieces 40, pieces with an unread sign 0 []`) and `python -B targets/laubenstein1908/replay.py` both exited 0. Direct count confirms all 138 signs across 22 distinct types match `key.tsv` (`places` column) with zero discrepancies.
- Palaeographic notes from 4×–6× master crops:
  - **L1–L10 figure `5` (`E`, 16 places):** Confirmed consistently formed as a small loop (sometimes slightly open at top) with its top stroke detached to the upper right; this accounts for the initial blind split into two marks.
  - **L2 `soppose`:** Second sign is unambiguously `semi` (`O`, dot over curved hook), matching the writer's spelling.
  - **L2–L10 `bar1` (`T`, 8 places) vs `bar2` (`U`, 9 places):** `bar2` consistently shows two parallel cross-strokes; `bar1` has a single cross-stroke (the two `bar1` signs in L2 `that` are thickly crossed/slightly smudged; L4 `to` has a single wide flared crossbar that initially looked doubled).
  - **L5 & L8 punctuation:** L5 `*me*` is underlined with a thick horizontal bar and ends with a stop after `up`. L8 ends with `5` (`E`) plus a prominent sentence-ending period placed directly beneath the detached top stroke of `5` (resembling `dash_dot` at first glance, confirmed separate at 5×).
  - **L6 third sign (`was`):** The brown-graphite dash terminates directly over the solid black printed `R` of `CORRESPONDENCE`. The printed stem/corner masks any distinct dot underneath (with a slight dark bulge at the lower-right edge consistent with an overwritten dot); on the ink alone `dash` vs `dash_dot` is ambiguous, and `dash_dot` (`S` → `was`) is decisively confirmed by the English context.
  - **L6 `fully` (`dots3`) and `I did` (`9 / 4 9 4`):** All three dots of `dots3` (`Y`) are clearly visible at 4× across the watermark arc. The final `4 9 4` (`did`) is compressed near the right margin of the card, but the top loop and tail of `9` and the crossed strokes of both `4`s match the writer's other instances.
  - **L10 `this` (`bar1 8 9 dash_dot`) and `"kiddo"`:** At 5×, a black circular receiving postmark containing a capital `D` falls between `8` (`H`) and `dash_dot` (`S`); the warm brown-graphite tail of `9` (`I`) visibly protrudes from the lower-left edge of the stamped `D`, with brown-tinted ink running up its right bowl, confirming `9` is physically present beneath the cancel. Both opening and closing double quotation marks (`"`) genuinely frame `plus 9 4 4 semi` (`"kiddo"`), with the opening pair overlapping the right arc of the receiving postmark.
  - **Metadata & clear side:** Postmark reads `MARION / NOV 14 / 8 PM / 1908 / WIS.` on a 1¢ Franklin green stamp (Series 1902). Addressed to `Guinevere Laubenstein. / Appleton. / Wis.` Picture side shows `GARFIELD AVE. MARION WIS.` and carries the unrelated clear message mentioning a dance and vacation.
- Outcome: **Verified** — 138/138 signs confirmed (with L6 `was` dot noted as masked by the printed `R`), 22/22 key entries confirmed, 37/37 words confirmed; no edits required to `transcription.txt`, `key.tsv`, `decryption.txt`, `reading.md`, or replay files.

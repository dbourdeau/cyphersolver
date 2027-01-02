# Cipher postcard to Fritz Salmen, Dortmund, 8 February 1901 (catalogue 7176)

Status: read

The writer asks whether Fritz is coming over and adds that there is skating again. The card shows Dortmund’s Betenstraße. It gives no secure skating venue or time. The strict count is 50 of 62 cipher words (80.6%), with 12 holes (185 of 201 cipher words across all five cards, 92.0%).

**Read with known key.** On 28 January 2020 [Gerry](https://scienceblogs.de/klausis-krypto-kolumne/2020/01/28/two-encrypted-postcards-from-1900/#comment-1617633) read 6 17 9 19 25 as *Fritz* and noted that I and J share a number. On 11 February [Lisa](https://scienceblogs.de/klausis-krypto-kolumne/2020/01/28/two-encrypted-postcards-from-1900/#comment-1627481) used the same alphabet to read both Salmen cards from 1900.

For the 8 February 1901 card, [offgramercy](https://crackciphers.com/problem/134/solution/1) printed the known alphabet and gave fragments. [Eugen Antal](https://ai.hcportal.eu/register/docs/HCPortal_FritzSalmen_16_report.pdf) read the opening through R10 and parts of the lower column. Our reading extends R11–17 and adds the foot and the skating note in the left and top margins.

Removing the circular HCPortal watermark with two independent sibling-card templates (second-brightest pixel across address-side scans and upper-envelope transmittance over local paper background) exposes the pencil strokes across R10–16 without creating dark artefacts on control cards 7178 and 7179. Both blind passes confirm *kommst du heute*, *würde mich*, *freuen*, *Gleich sehen*, *uns*, and *und*, and show two clear digits `1 3` at the start of R15 (`131438` = *noch*, matching R6, rather than `[4]1438` = *[doch]*). Three words (*[wir]* `22[9]17` in R14, *[sagt]* `18171[9]` and *[mir]* `12[9]17` in R16) remain bracketed because their open-topped `9` overlaps in shape with the writer's uncrossed `4` on blind inspection. Two earlier words are lowered: R4 begins with a cursive Kurrent capital *I/J* rather than a figure `9` (*[?Ich]*), and R15 word 3 has five digits `41313` (*d[a]nn*) with `1` (*a*) omitted.

In R11 the word after *Ich* is 22.20∗.17.4.5 and the last is 12.9.3.8, so *würde mich*. Antal’s *wünsche mir* would give 22.20∗.13.18.3.8.5 and 12.9.17.

The left and top margins read “Soebe[n] habe ich gelesen, [dass] wieder Eisbahn ist.” The group 591821813 divides as 5.9.18.2.1.8.13. *Eisenbahn* would require 591851321813.

The card comes from HCPortal [record 1085](https://www.hcportal.eu/hcpreview.php?id=1085), dated 8 February 1901. The scans are [the picture side](https://api.hcportal.eu/media/3315/cpc_1901-02-08_DE_Dortmund_DE_Dortmund_fritzsalmen-16_pic.jpg) and [the address side](https://api.hcportal.eu/media/3316/cpc_1901-02-08_DE_Dortmund_DE_Dortmund_fritzsalmen-16_adr.jpg). Neither image is copied into this repository.

## Method

[key.tsv](key.tsv) lists the alphabet 1–25 with I/J = 9 and the umlauts 1∗ = ä, 14∗ = ö, 20∗ = ü. The card writes one cipher group per word without internal separators. The third column of [transcription.tsv](transcription.tsv) supplies the cuts within each group.

The strict count takes all 62 cipher words in [reading.md](reading.md). Any word carrying brackets in [transcription.tsv](transcription.tsv) or a supplied or uncertain letter in [reading.md](reading.md) counts as a hole. Punctuation, capitalization, the apostrophe in *geht’s* and spelling *9* as *j* in *ja* do not add holes. Clear printed and handwritten matter on the card is outside the count.

Run `python targets/salmen1901/replay.py` to check [decryption.txt](decryption.txt), [validation.tsv](validation.tsv) and the counts in [profile.json](profile.json). From the repository root run `python docs/_replay.py salmen1901 --check` and `python docs/_validate.py salmen1901`. The latter tests the full proposed transcription, including doubtful assignments. It measures language fit on the same text.

## Transcription doubts

- R4 ICH, GAR and NICHT - read: [?Ich] bin [gar] [nicht]; checked: image, decode, transcription; R4 opens with a Kurrent capital I/J instead of a figure 9, and heavy overwriting obscures gar and nicht. The second NICHT at R9 supplies a comparison.
- R10–16 (watermark removed) - read: kommst du heute, Ich würde mich sehr freuen, Gleich sehen [wir] uns ja noch, und d[a]nn [sagt] [mir] mein; checked: image, decode, transcription; R15 word 1 is 131438 (noch, matching R6), not [4]1438 ([doch]), and R15 word 3 is 41313 (d[a]nn) with no 1 between 4 and 13. The open-topped glyph read 9 by sense in R14 [wir] (22[9]17) and R16 [sagt] (18171[9]), [mir] (12[9]17) resembles the writer's open 4 when read blind, so all three stay bracketed.
- R17 LIEBSTE - read: Liebste[r], ob er; checked: image, decode; the expected 17 for r is absent after LIEBSTE.
- F1 - read: [KOMMS?]; checked: image, decode; the last digit looks more like 8 than the 9 that KOMMT would require.
- L1 and T1 - read: Soebe[n] and [dass], EISBAHN IST; checked: image, decode; no final 13 is visible after SOEBE, and the middle of 41[18]18 is overwritten. The last figure of IST resembles a 9.
- T2 - read: [Schon?] wohl?; checked: image, decode; the cyan halftone print obscures the middle of the first group even in the red channel. Only its outer figures and WOHL are secure.

## Remaining gaps

- R4 ([?Ich], [gar], [nicht]) - blocker: illegible. Kurrent initial and heavy overwriting obscure the digits.
- R14 [wir] and R16 [sagt], [mir] - blocker: illegible. Open-topped 9 overlaps in shape with the writer's open 4 under the stamp ring.
- R15 d[a]nn, R17 Liebste[r], and L1 Soebe[n] - blocker: too-short. No visible 1 (a), 17 (r) or 13 (n) respectively. The supplied letters remain holes.
- F1 and the end of R17 - blocker: too-short. The separate KOMMS has no secure link to the unfinished clause ob er.
- L1 [dass] and T2 [Schon?] - blocker: illegible. Overwriting and the printed halftone background prevent a secure reading of the marked digits.

## Escalation

- [x] siblings - Compared the published Salmen series, including Antal’s reports for 930, 1084 and 1087–89. None gives a parallel copy of this note.
- [n/a] clear-pages - The address and view identify the card. Neither gives a clear copy.
- [x] known-keys - Applied the shared alphabet as printed by offgramercy and compared Antal’s report through its final page.
- [x] print - See PRIOR_ART.md for publications, catalogue sweeps and searches.
- [n/a] key-rebuild - The known alphabet supplies the values. Ambiguity remains in the strokes and number boundaries.
- [x] retry - Rechecked R4 and R10–16 with two independent watermark-removal templates and blind figure readings.

## AI disclosure

OpenAI GPT-6.3 Astra transcribed the numbers and chose the word divisions with the alphabet as printed by offgramercy and Eugen Antal’s partial reading in hand. Anthropic Claude Opus 5.5 saw that proposal before checking the lower column and margins on the image and reapplying the key. OpenAI Codex prepared the files and checked the readings against the scans. On 2 January 2027 two Google Gemini models ran independent blind scan readings and watermark-removal checks on R4 and R10–16 and updated the counts. No person collated the signs for this submission. See [earlier readings and search limits](PRIOR_ART.md).

## Added sibling cards (`cards/7175`, `cards/7178`, `cards/7179`, `cards/7180`)

Four additional cards in the same Salmen–Braun 1–25 alphabet are stored under `cards/<id>/` (scans linked via HCPortal URLs, not republished):

- **`cards/7175/` (1 Jan 1902, Franziska Braun → Fritz Salmen, cat. 7175):** 40 of 41 cipher words exact (`0.9756`, 1 marked slip `Mit[t]ernacht`). Line 8 reads `4513.` (*den*): *"dir und den Deinen all!"*.
- **`cards/7178/` (5 July 1900, Franziska Braun → Fritz Salmen, HCPortal 1084, cat. 7178):** Dortmund Fredenbaum streetcar card (`fritzsalmen-05`; Eugen Antal report 05). 45 of 48 cipher words read (3 watermark-obscured holes = 93.75%, `read`); completes the multi-panel reading order.
- **`cards/7179/` (18 Oct 1901, Fritz Salmen → Franziska Braun, cat. 7179):** 29 of 29 cipher words (`1.0000`). Extends Eugen Antal's report; one guess is that `reitzend` reflects pre-1901 spelling.
- **`cards/7180/` (2 May 1902, Fritz Salmen → Franziska Braun, Dortmund Harbor, cat. 7180):** 21 of 21 cipher words (`1.0000`). Prior near-complete reading by Eugen Antal (`HCPortal_FritzSalmen_27_report.pdf`, 3 Nov 2026); confirms his tentative words and corrects two readings (including `12517 = aber` for *mehr*).

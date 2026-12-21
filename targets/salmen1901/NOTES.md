# Cipher postcard to Fritz Salmen, Dortmund, 8 February 1901 (catalogue 7176)

Status: read in part

The writer asks whether Fritz is coming over and adds that there is skating again. The card shows Dortmund’s Betenstraße. It gives no secure skating venue or time. The strict count is 41 of 62 cipher words, with 21 holes.

**Read with known key.** On 28 January 2020 [Gerry](https://scienceblogs.de/klausis-krypto-kolumne/2020/01/28/two-encrypted-postcards-from-1900/#comment-1617633) read 6 17 9 19 25 as *Fritz* and noted that I and J share a number. On 11 February [Lisa](https://scienceblogs.de/klausis-krypto-kolumne/2020/01/28/two-encrypted-postcards-from-1900/#comment-1627481) used the same alphabet to read both Salmen cards from 1900.

For the 8 February 1901 card, [offgramercy](https://crackciphers.com/problem/134/solution/1) printed the known alphabet and gave fragments. [Eugen Antal](https://ai.hcportal.eu/register/docs/HCPortal_FritzSalmen_16_report.pdf) read the opening through R10 and parts of the lower column. Our reading extends R11–17 and adds the foot and the skating note in the left and top margins.

In R11 the visible endings are 745 and 38. *Würde mich* gives 22 20∗ 17 4 5 and 12 9 3 8. Antal’s *wünsche mir* would give 22 20∗ 13 18 3 8 5 and 12 9 17. Both endings favor the correction, as does *sehr freuen* in R12. The interior strokes remain weak.

The margin reads “Soebe[n] habe ich gelesen, dass wieder Eisbahn ist.” The central group 591821813 divides as 5 9 18 2 1 8 13. *Eisenbahn* would require 591851321813. The foot gives “Viele Grüsse und Küsse. Fränz.”

[Cipher side](https://api.hcportal.eu/media/3315/cpc_1901-02-08_DE_Dortmund_DE_Dortmund_fritzsalmen-16_pic.jpg) and [other side](https://api.hcportal.eu/media/3316/cpc_1901-02-08_DE_Dortmund_DE_Dortmund_fritzsalmen-16_adr.jpg) from the Tobias Schrödel collection, Historical Cryptology Portal. The photographs are linked. Republication rights were not verified.

## How to check the text

The [transcription](transcription.tsv), [key](key.tsv) and [literal decryption](decryption.txt) follow the same row order as the [German reading](reading.md). The [English translation](translation.md) retains the gaps. The complete message is in cipher. Printed captions and postal addressing are outside the count. Brackets mark uncertain or supplied text. Each bracketed word or […] counts as one hole. Punctuation, case and word division are editorial.

Read R1–17 down the right, F1 along the foot, L1 up the left edge and T1–2 across the top. The second column preserves the number strings. Square brackets identify weak strokes and an asterisk records a mark above a figure. The last column shows the proposed cuts with dots. The key combines i and j, so IA reads ja. HEIST stands as written. The ellipsis after ER marks a broken sentence with no further visible group in that column. The final group of F1 remains unattached.

Run `python replay.py` in this folder to check the literal output, validation pairs and word count. From the repository root run `python docs/_replay.py salmen1901 --check` and `python docs/_validate.py salmen1901`. The latter tests the full proposed transcription, including doubtful assignments. It measures language fit on the same text.

## Transcription doubts

- R4 GAR and NICHT - read: [gar] ni[c]ht; checked: image, decode, transcription; the overwriting confuses 7 and 3 with other digits. The second NICHT at R9 supplies a comparison.
- R10–12 - read: komms[t] [d]u [he]ute, ich [würde] m[i]ch sehr [f]reuen; checked: image, decode, transcription; Antal supports R10. The watermark crosses the start of FREUEN and the middle of both disputed groups in R11.
- R13–15 - read: [G]leich seh[e]n w[i]r un[s] ja [d]och un[d] dann; checked: image, decode; the circular stamp hides single strokes. JA follows the shared I/J convention.
- R16–17 - read: [sagt] [mir] mein Liebste[r], ob er; checked: image, decode; R16 lies under the watermark and the expected 17 for r is absent after LIEBSTE.
- F1 - read: [KOMMS?]; checked: image, decode; the last digit looks more like 8 than the 9 that KOMMT would require.
- L1 and T1 - read: So[e]be[n] and da[s]s, EISBAHN IST; checked: image, decode; the first 5 is smudged and no final 13 is visible. The last figure of IST resembles a 9.
- T2 - read: [Schon?] wohl?; checked: image, decode; the print obscures the middle of the first group. Only its outer figures and WOHL are secure.

## Remaining gaps

- R4 and R10–16 - blocker: illegible. Overwriting and the portal watermark obscure digits. Seeing the original would test the uncertain portions of würde mich and especially sagt mir.
- LIEBSTE and SOEBE - blocker: too-short. No visible r or n respectively. The endings are grammatical supplements. No parallel copy resolves either isolated ending.
- F1 and the end of R17 - blocker: too-short. The separate KOMMS has no secure link to the unfinished clause ob er.
- L1 and T2 - blocker: illegible. A smudge and the printed background prevent a secure reading of the marked digits, especially the question above the street.

## Escalation

- [x] siblings - Compared the published Salmen series, including Antal’s reports for 930, 1084 and 1087–89. None gives a parallel copy of this note.
- [n/a] clear-pages - The address and view identify the card. Neither gives a clear copy.
- [x] known-keys - Applied the shared alphabet as printed by offgramercy and compared Antal’s report through its final page.
- [x] print - See PRIOR_ART.md for publications, catalogue sweeps and searches.
- [n/a] key-rebuild - The known alphabet supplies the values. Ambiguity remains in the strokes and number boundaries.
- [x] retry - Rechecked the endings under the watermark and the digits over the dark print. Compared alternative divisions and the longer railway spelling.

## AI disclosure

OpenAI GPT-6.3 Astra transcribed the numbers and chose the word divisions with the alphabet as printed by offgramercy and Eugen Antal’s partial reading in hand. Anthropic Claude Opus 5.5 saw that proposal before checking the lower column and margins on the image and reapplying the key. OpenAI Codex prepared the files and checked the readings against the scans. No person collated the signs for this submission. See [earlier readings and search limits](PRIOR_ART.md).

## Added sibling cards (`cards/7175`, `cards/7178`, `cards/7179`, `cards/7180`)

Four additional cards in the same Salmen–Braun 1–25 alphabet are stored under `cards/<id>/` (scans linked via HCPortal URLs, not republished):

- **`cards/7175/` (1 Jan 1902, Franziska Braun → Fritz Salmen, cat. 7175):** 40 of 41 cipher words exact (`0.9756`, 1 marked slip `Mit[t]ernacht`). Line 8 reads `4513.` (*den*): *"dir und den Deinen all!"*.
- **`cards/7178/` (5 Jul 1900, Franziska Braun → Fritz Salmen, Fredenbaum, cat. 7178):** 46 of 49 cipher words (`0.9388`, 3 open). Prior work by Lisa (Cipherbrain, 11 Feb 2020) and Eugen Antal (`HCPortal_FritzSalmen_05_report.pdf`, 3 Nov 2026, top note and body parts); this addition completes the transcription and body reading.
- **`cards/7179/` (18 Oct 1901, Fritz Salmen → Franziska Braun, cat. 7179):** 29 of 29 cipher words (`1.0000`). Extends Eugen Antal's report; one guess is that `reitzend` reflects pre-1901 spelling.
- **`cards/7180/` (2 May 1902, Fritz Salmen → Franziska Braun, Dortmund Harbor, cat. 7180):** 21 of 21 cipher words (`1.0000`). Prior near-complete reading by Eugen Antal (`HCPortal_FritzSalmen_27_report.pdf`, 3 Nov 2026); confirms his tentative words and corrects two readings (including `12517 = aber` for *mehr*).

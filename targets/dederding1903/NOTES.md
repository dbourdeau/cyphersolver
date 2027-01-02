# Cipher postcard to August Dederding, Neunkirchen, 26 March 1903 (catalogue 5311)

Status: read

The writer asks August whether he caught cold, suggests skipping one Saturday meeting, asks him to write back, and says how much she longs for him. From the unchanged 24-sign key, 140 of 178 cipher words decode without brackets, leaving 38 holes (78.7%). Gaps remain in sixteen of the twenty sentences, most of them one or two letters of a known word; the sentences connect, so the card is read (maintainers, 2 January 2027; grade B).

**Read with known key.** [JOPPA5 (Tomáš Pavuk)](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1030/NOTES.md) matched the key of [HCP 1346](https://github.com/JOPPA5/hcsolve/tree/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1346), identified the high strokes for W and Z, and deciphered B1–4 in part. On the 26 March card we extended B4 and deciphered B5–7, column A, and panels C–F with the same 24-sign table.

On 13 May 2015 [Norbert](https://scienceblogs.de/klausis-krypto-kolumne/2015/05/13/wer-loest-diese-verschluesselte-postkarte-aus-bonn/#comment-267268) explained that two upper marks indicate an umlaut on the Bonn card of 6 April 1904. The Bonn card uses 5 for U. The March card uses 9 with a low tick.

Re-checking the full-resolution scan and subtracting the portal watermark (using the address-side scan) over column A resolves eight words and withdraws one without altering `key.tsv`: *geliebter* (B1), *Liebling* (B2), *lieb* (A23) and *liebenden* (D3) each carry two vertical `1` strokes (`11,` = `eb`); B3 writes `3130,8318` (*gegangen*); A22 begins `0,9,2,4` (*auch*); and C9 has `52,4` (*ich*) and `852,48,7,` (*nichts*). In addition, A7 begins `3,18618` (*denken*), C5 writes six figures `379,"2,61` (*Glücke*), empty interlinear row A17 is removed, and A2 *wegen* is withdrawn to `[?wegen]` because `21318` has no high stroke above `2` (literal *fegen*). Both A25 and D2 write `1'98` with an unassigned high stroke on `1`, kept open as `[?von]`.

[Cipher side](https://api.hcportal.eu/media/3150/cpc_1903-03-26_DE_Neunkirchen_DE_Neunkirchen__pic.jpg) and [other side](https://api.hcportal.eu/media/3151/cpc_1903-03-26_DE_Neunkirchen_DE_Neunkirchen__adr.jpg) from the Tobias Schrödel collection, Historical Cryptology Portal. The photographs are linked. Republication rights were not verified.

## How to check the text

The [transcription](transcription.tsv), [key](key.tsv) and [literal decryption](decryption.txt) follow the same row order as the [German reading](reading.md). The [English translation](translation.md) retains the gaps. The complete message is in cipher. Printed captions and postal addressing are outside the count. Brackets mark uncertain or supplied text. Each bracketed word or `[…]` counts as one hole. The extent of the illegible groups in A16 and A23 is unknown; each `[…]` there counts as one word, the minimum supported by the spacing. The final ellipsis after C9 indicates that the sentence breaks off. Punctuation, case and word division are editorial.

The six paragraphs follow B, A, C, D, E and F in that order. Turn the picture counterclockwise to view B along the bottom and F beside the flowers. Turn it clockwise for A on the left and E above it to the right. Turn it upside down for C between the flowers and along the edge. D is at upper right in the original orientation.

In the transcription a comma marks a low tick, an apostrophe a high stroke and a double quote the paired upper marks. A trailing question mark qualifies a figure. A free question mark stands for an illegible symbol. Unassigned `1'` in A25 and D2 yields `?` in the literal decryption and remains bracketed as `[?von]`. The German text uses j for i in JA and normalizes ordinary accents in ÜBER, GLÜCKLICH and GEHÖRT. It retains GLÜCKE and WEIS.

Run `python replay.py` in this folder to verify the literal output, validation pairs and word count. From the repository root run `python docs/_replay.py dederding1903 --check` and `python docs/_validate.py dederding1903`.

## Transcription doubts

- B1–3 - read: inn[i]g, geliebter, Herzensaug[ust], [dass], Liebling, gegangen; checked: image, decode, transcription; B1 `5885?3` carries an uncertain upper mark near the second `5` (`inn[i]g`), while `317511,8,16,` (*geliebter*) and B2 `7511,7583` (*Liebling*) show two clear `1` strokes, and B3 `3130,8318` (*gegangen*) has a two-loop `3`. Both `3,0,7,` groups decode to *das* (`[dass]`), and the right margin cramps the end of `Herzensaug[ust]`.
- B4–7 - read: Umständen, [?Hast], erkältet, ausset[ze]n; checked: image, decode, transcription; B4 `1?0,7,8,` lacks the left arm of `4` (`[?Hast]`), and the upper stroke on `5'` in B7 `ausset[ze]n` remains uncertain near the lower edge.
- A1–12 - read: schre[ibst], [?wegen], [böse], [sein], [oder], denken, [hätte], [s]chreibe; checked: image, decode, transcription; A2 `21318` lacks a high stroke on `2` (`[?wegen]`), A7 `3,18618` clearly writes *denken*, while `9`/`4`/`7` ambiguity and faint ticks keep `[böse]`, `[sein]`, `[oder]`, `[hätte]` and `[s]chreibe` bracketed.
- A14–25 - read: zufri[ed]en, Ma[r]ia, Ha[st], auch, lieb, [ah?], [?von], [forbeist?]; checked: image, decode, transcription; subtracting the portal watermark (using the address-side scan) confirms A22 `0,9,2,4` (*auch*) and A23 `7511,` (*lieb?*, also visible through the stamp in the raw scan), whereas watermarked strokes in `zufri[ed]en`, `Ha[st]` and the remainder of A23, flower overlaps in A14–16 and A22, missing low tick in A20 `Ma[r]ia`, unassigned `1'98` (`[?von]`), and undivided A25 `296,1,157,8,` stay open.
- C2 and C5–9 - read: [das], süs[s]en, Glücke, [saget], ha[st], ka[nn], Habe ich […] nichts; checked: image, decode, transcription; C5 `379,"2,61` has six figures (*Glücke*), C9 `52,4` (*ich*) and `852,48,7,` (*nichts*) stand on clean paper around `08,` (`[…]`), while stem and print overlaps or trailing-tick ambiguity keep C2 `[das]`, C5 `süs[s]en` and `[saget]`, C6 `ha[st]` and C8 `ka[nn]` bracketed.
- D1–5, E3 and F2 - read: Herzlic[h]en Ku[ss] [?von], liebenden, d[e]i[n] Ma[r]i[a], all[ei]n, [Ein] [und] [Alles?]; checked: image, decode, transcription; D3 `7511,183,18` shows two `1` strokes (*liebenden*), D2 `1'98` matches A25 (`[?von]`), while retraced digits, leaf/flower print and trailing-tick ambiguity keep D1, D4–5, E3 and F2 bracketed.

## Remaining gaps

- B1, B7, A1, A5–7, A12 and C5–8 - blocker: illegible. Fine ticks merge with printed borders, adjacent rows or retraced strokes.
- A14–16, A19–23, C2, D1, D4–5, E3 and F2 - blocker: needs-physical-access. Printed flowers, the portal watermark and narrow edges obscure digits or low ticks.
- B2–4, A2, A25, C5, C9 and D1 - blocker: too-short. The card writes *das*, *fegen*, *saget*, *kus* or short undivided groups with no second copy.
- A25 `[?von]` and D2 `[?von]` - blocker: open-codes. Both words write `1'98` with a high stroke on `1`, which is unassigned in `key.tsv` without an opened image of HCP 1346.

## Escalation

- [x] siblings - HCP 1346, signed August, supports the digit key. On 6 February 2016 [Norbert](https://scienceblogs.de/klausis-krypto-kolumne/2016/02/06/wer-loest-diese-verschluesselte-weihnachtspostkarte-aus-dem-jahr-1903/#comment-658918) linked the Christmas 1903 card to the Bonn card and named August Dederding and Maria Scheck.
- [n/a] clear-pages - The postal address identifies August Dederding in Neunkirchen but gives no clear copy of the message.
- [x] known-keys - Applied JOPPA5’s unchanged 24-sign table from HCP 1030.
- [x] print - See PRIOR_ART.md for the Dederding reference and the searches for editions.
- [n/a] key-rebuild - The published digit key decodes the postcard without adding new cells.
- [x] retry - Re-checked the full-resolution scan across all six panels and subtracted the portal watermark (using the address-side scan) over column A.

## AI disclosure

Earlier transcription and reading work used OpenAI GPT-6.3 Astra, Anthropic Claude Opus 5.5 and OpenAI Codex. Two Google Gemini models re-checked the scan and reviewed the changes for this revision. No person has checked the reading. See [earlier readings and search limits](PRIOR_ART.md).

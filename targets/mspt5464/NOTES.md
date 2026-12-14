# A cross-written instruction on the postcard of 3 December 1900

**Cyphersolver 5464 · August Frieß to Grete Kottler · Stuttgart to Beuren · 13 December 2026**

**Partial result.** An instruction about the key is partly legible. The words *hebe diese* suggest a possible link between the two writing directions. Three further positions are tentative, including two disputed readings. The following test asks what would follow if all four positions belonged together. The reading route remains open.

## How to check it against the original

The [museum entry](https://onlinesammlung.museumsstiftung.de/detail/collection/5c4e1af7-95a0-4ce3-9723-ac9e2ea75614) identifies the original as Museumsstiftung Post und Telekommunikation **4.2019.871**. The [address side](https://onlinesammlung.museumsstiftung.de/iiif/iiif/2/e1321e56-1d66-46f9-bbcf-253749bea248/full/1000,/0/default.jpg) and both views below belong to that single object. The links use the museum's image service.

Open the [picture side at 270°](https://onlinesammlung.museumsstiftung.de/iiif/iiif/2/c64b0b3b-bd6c-438f-83a0-a6dd4f09737e/full/1800,/270/default.jpg). Read the lighter handwriting horizontally in the upper third, across the darker perpendicular words. The yellow flower interrupts the second line. A conservative transcription, normalizing spelling and marking uncertainty, is

> L. Gretle hebe diese Karten [?] so lange<br>
> auf bis du den [?]<br>
> Schlüssel dazu bekommst[?], dann kannst<br>
> du sie lesen.

In English, “Dear Gretle, keep these cards [?] until you get the […] key for them. Then you can read them.” The word between *den* and *Schlüssel* remains open. This instruction places a key in the prospective exchange. It gives no reason to assume that the key itself is on this card.

Now open [the same side at 180°](https://onlinesammlung.museumsstiftung.de/iiif/iiif/2/c64b0b3b-bd6c-438f-83a0-a6dd4f09737e/full/1800,/180/default.jpg). The darker handwriting forms eight approximate rows of six groups. Count from the top left. For example, 62 means row 6, column 2. A group can contain more than one word. The closing row has extra material, so the grid is a working description.

| Position | Dark group | Parallel in the 270° reading |
|---|---|---|
| 62 | hebe diese | line 1 after the address |
| 71 | Karte [?] so lange | line 1, Karten [?] so lange |
| 73 | auf [?] bis [?] | line 2, auf bis |
| 75 | du [?] den [?] | line 2, du den |

## Transcription doubts

Checked against the museum views and adjacent writing. No decipherment or independent full transcription is available for comparison.

- Noun ending (light line 1 and dark 71) - read: Karten [?] / Karte [?]; checked: image, adjacent writing. In the light layer the apparent noun is just above the flower, crossed by darker writing. Check the initial against *Karte* at 32 in the dark view. The ending is difficult in both layers. The flower also interrupts the text after *den*.

- Two words (dark 73) - read: auf [?] bis [?]; checked: image, adjacent writing. The tall stroke descending below the baseline resembles the *f* in light *auf*. Compare the end of *daß* at 11. The second word has a tall initial and a final stroke compatible with *bis*. An alternative suggested during AI review is *muß [?] bei [?]*. The first word alone cannot settle the issue.
- Two words (dark 75) - read: du [?] den [?]; checked: image, adjacent writing. Two upper loops resemble the two initial *d* strokes in light *du den*. The flower interferes with the first word. The suggested alternatives *Ich [?]* and *Ihr [?]* account less readily for both loops. Check the row carefully against the additional writing below it.
- Signature (dark 65) - read: Dein [?]; checked: image, position above 75 near the building. Only 65 and 72 enter the proposed signature. Positions 74 and 76 remain unassigned.

These comparisons were made with the adjacent wording in view. A reading based on it cannot serve as independent evidence of a match. No further words after *den* are assigned to dark cells here.

## A conditional test

Use the four dark positions above as a set. Reflect the set and sort each result into page order.

| Operation | Ordered positions | Text checked on the scan |
|---|---|---|
| Original | 62 71 73 75 | hebe diese Karte [?] so lange auf [?] bis [?] du [?] den [?] |
| Exchange top and bottom, row r becomes 9 − r | 21 23 25 32 | liebes Gretle meine Karte |
| Exchange left and right, column c becomes 7 − c | 65 72 74 76 | Dein [?] August [74] [76] |
| Both reflections | 22 24 26 35 | [22] [24] habe[?] Ihr[?] |

The possible greeting and signature would fit the named correspondents. The reflections are a hypothesis about the method. The images alone do not establish that the writer used a physical stencil.

## Why this is still open

Run `python3 verify_5464.py` with Python 3. It works offline and prints the four sequences and successive counts for an exhaustive test of a particular grille model. It uses a partial transcription and does not perform handwriting recognition.

The tested model has twelve holes, four orientations obtained by reflecting about either axis, one visit to each of the 48 cells, and ordinary page order on each pass. The 48 cells split into twelve families of four mirror-related positions. Choosing exactly one from each family is necessary and sufficient for full coverage in this model. Naming the orientation containing the four proposed positions fixes four families, leaving 4⁸ = 65,536 choices.

| Successive condition | Masks remaining |
|---|---:|
| All four positions present | 65,536 |
| The four positions form a consecutive run | 24,576 |
| The top-bottom reflection begins with 21 23 25 32 | 2,048 |
| The left-right reflection contains 65 72 consecutively | 2,048 |
| The original pass also starts with the conjectural 11 13 15 33 36 42 54 | 1 |
| That conjectural start runs straight into 62 71 73 75 | 0 |

The signature condition adds no further restriction at that stage. The conjectural start would read *daß bald etwas von dir hören kann[?]*. Its only candidate has an extra cell, 56, before the instruction. A different tempting continuation, *hören werde* at 42 and 45, is impossible in a single pass because those positions are mirrors of one another. These negative results concern the stated assumptions. They do not prove that the writer used a different cipher. The natural next check would be another word-grid card or a surviving stencil from the same correspondence.

A second test avoids the uncertain word in 54. Of the 2,048 masks above, 512 admit a pass beginning at 11 13 15 (*daß bald etwas*). None of these admits a pass ending in 82 84 (*ich hoffe*). A direct geometric proof explains the result. The opening at 21 leaves the entire first row blank in that pass and its left-right mirror. The two remaining passes must therefore split that row. Once one takes columns 1, 3 and 5, its mirror takes 2, 4 and 6. The top-bottom reflections make exactly the same split in row 8. Therefore 82 and 84 are always followed by 86. If the intended text included *ich hoffe daß bald etwas* at these positions, at least one of the model assumptions would have to change.

## Classification, coverage and prior work

The contribution is a **partial transcription and a conditional alignment**. The project method remains **not solved**. Four of the 48 hypothetical positions enter the model by assumption. Only 62 is proposed without a qualification. No key has been recovered. No percentage of fully deciphered words is claimed. The grouping is uneven and no continuous complete reading has been established. There is no sign substitution table, and no cell was assumed to be a null.

The [project entry](https://cyphersolver.com/solve/5464.html) marks this card as open. Searches in [GitHub issues and pull requests](https://github.com/dbourdeau/cyphersolver/issues?q=5464) for 5464 and 4.2019.871 returned no exact hit on 13 December 2026. A Kottler search found [PR 2092](https://github.com/dbourdeau/cyphersolver/pull/2092), concerning a different numeric card from October. The [2021 article and discussion by Klaus Schmeh and readers](https://scienceblogs.de/klausis-krypto-kolumne/2021/04/19/eine-serie-verschluesselter-postkarten-aus-dem-fruehen-20-jahrhundert/) discuss numeric cards. I did not locate a published parallel reading of this particular instruction or grid there. This is a bounded search and does not establish priority.

## Work log

- 2026-12-13 — Checked the project entry, the museum record, public discussion, and the project's issues and pull requests.
- 2026-12-13 — Inspected both sides and rotated IIIF views of the picture side. Transcribed the cross-written instruction and selected groups.
- 2026-12-13 — Tested four proposed groups and compared their mirror images with a possible salutation and signature.
- 2026-12-13 — Tested a four-orientation grille and rejected an overly neat continuation under the assumptions above. Preserved the uncertain positions.

Tools used were the museum's IIIF service, GitHub search, visual Kurrent transcription with OpenAI Codex (GPT-6) and a Python standard-library enumeration. No model-based plaintext ranking is used as evidence.

## Reading aids and limitations

- [grid.tsv](grid.tsv) inventories all 48 *hypothetical positions* in the 180° view. Square-bracketed numbers are unresolved positions, not ciphertext numerals. A following [?] marks uncertainty. A position may contain more than one word, and the final row may contain additional writing. This is a partial transcription of the picture side, not a reconstruction of every line.
- [instruction.tsv](instruction.tsv) records the legible section of the 270° layer and its English sense. The lines of the English rendering must be read together. Below that section the oblique and cross-written matter has not been resolved. [alignment.tsv](alignment.tsv) compares the four proposed positions against the adjacent wording. None of these files is a decrypted text.
- The script reads the slot inventory and preserves its uncertainty marks. It checks geometric constraints, not handwriting. Neither the signature nor the apparent salutation is set aside as a blind test. Claude Fable 5.2 and Claude Sonnet 5.5 supplied additional AI assessments. The latter raised the alternatives discussed above. This is not a human verification or an independently certified reading.

## Remaining gaps

The primary problem is the reading route. The model still permits many masks. Unresolved writing, in particular on the floral background, beside the cross-written instruction and in the final row, prevents a trustworthy full transcription. There is no identified key. Leave catalogue 5464 open.

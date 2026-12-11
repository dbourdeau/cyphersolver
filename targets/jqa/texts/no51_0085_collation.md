# Adams to the Secretary of State, 26 May 1811, dispatch No. 51

Adams reports the capture of three American ships by a French privateer from Dantzig and says their papers have gone to Paris. The dispatch ends with a coded sentence concerning negotiations. Ford printed the preceding narrative and marked this closing cipher passage as undeciphered. The project's earlier alignment recovered the skeleton of the sentence. The surviving period code sheet supplies additional words. [Frame 0085](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0085.jpg) · [Ford, vol. IV, p. 88](https://upload.wikimedia.org/wikipedia/commons/4/49/Writings_of_John_Quincy_Adams_%28IA_writingsofjohnqu08lcadam%29.pdf#page=122) · [Earlier alignment, block 0085b2](../ford_pairs_A.tsv#L723).

## Closing cipher on frame 0085

The following are the groups after the ordinary text ending “where their fate must be decided.” The edge is dark on both lines. The brackets in the transcription mark unread figures or alternative readings. The cross under 1535 is recorded as a plus sign.

| Line | Transcription | Literal lookup in the period key |
| --- | --- | --- |
| First | 1401 195 668 760 1392 221 […] | I.J. / hope / and / trust / these / proceed / […] |
| Second | 1186 1310 1451 943 569 1385 [73/78] [1310/1318] 1385 330 403 845 249 894 565 1576 1535+ 44 1190 12[…] | will / be / kn / own / to / the / [Bermuda/president] / [be/before] / the / fi / nal / dis / so / lu / tion / of / al [cross] / negociation / with / […] |

> I hope and trust these proceed[?ings …] will be known to the [?President] [?before] the final dissolution of all negotiation with [?England].

The second reader favored **78** and **1310** at the two disputed positions. The earlier transcription records **73** and **1318**. The last figure of the latter group appears to the second reader as a thick oval, and the handwriting alone leaves the choice between *be* and *before* open. Both the earlier transcription and the second reader give **1310.1451.943** in the first part of the line. The reader distinguished the short final stroke of 1451 from the capped descenders of 7 elsewhere in the passage. The existing doubling rule explains *all* from marked 1535, whose bare key value is *al*. The closing group begins with 12, which allows **1290** for *England* but does not establish it. The earlier manuscript decipherment refers to a separate negotiation with England in this dispatch, giving context for that proposal. [Decipherment, frame 0083 left](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0083.jpg) · [Doubling control in No. 88](../NOTES.md).

Run this lookup from the repository root. The original sheet numbers apply to Adams. The CSV also records Morris's reversed numbering.

```python
from csv import DictReader
from pathlib import Path

path = Path("targets/morris1813/beling/key/codebook_M97_13_transcription.csv")
with path.open(encoding="utf-8", newline="") as source:
    key = {int(row["code_number"]): row["reading"] for row in DictReader(source)}

lines = [
    [1401, 195, 668, 760, 1392, 221],
    [1186, 1310, 1451, 943, 569, 1385, 73, 78, 1310, 1318, 1385,
     330, 403, 845, 249, 894, 565, 1576, 1535, 44, 1190, 1290],
]
for groups in lines:
    print(" | ".join(f"{group}={key[group]}" for group in groups))
```

## The marked 1270 on frame 0084

A separate paper in the same film run is headed *Decyphered* on frame 0082. Its continuation on 0083 right spells the disputed place **Dutchy of Oldenburg**, where Ford prints *Duchy of Oldenburg*. The cipher on 0084 has **1385.1270.584.1576**. Two AI readers saw a single-counter 0 at the end of 1270 and a separate V-shaped mark beneath it. The project’s older contextual alignment gives *du* and *chy* for the two middle groups. The period sheet gives the unresolved punctuation sign at 1270 and *hy* at 584. It assigns *du* to 1278, which Adams uses in 1278.1023.653 for *Duchy* in No. 48. The manuscript decipherment confirms the intended place and leaves the marked group an exception. [Decipherment heading, frame 0082](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0082.jpg) · [Place in clear, frame 0083 right](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0083.jpg) · [Cipher frame 0084](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0084.jpg) · [No. 48 comparison, block 0066b2](../codes_ford_A.txt#L101).

## The paragraph about North America

The period decipherment on 0083 right reads “they would not lightly deprive themselves of” and then leaves a wide space before “North America, especially when they depend.” Ford prints *likely*. The coded line on 0085 reads **1199.360.881.897**, which the period key gives as *would-not-light-ly*. The manuscript decipherment and key therefore agree on **lightly**. [Period decipherment, frame 0083 right](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0083.jpg) · [Cipher, frame 0085](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0085.jpg) · [Ford, vol. IV, p. 88](https://upload.wikimedia.org/wikipedia/commons/4/49/Writings_of_John_Quincy_Adams_%28IA_writingsofjohnqu08lcadam%29.pdf#page=122).

Two image readers see **1576.651.1576.358.65** on the following line. The period key gives *of-X-of-north-America*. The numerical sheet assigns *north* to 358. The alphabetical half writes 458, a discrepancy already noted in the key transcription. The decipherment's space after *of* falls where the extra groups occur. No strikeout is apparent in the cipher, and the role of 651 remains open. Farther along, **1173** gives *when*, matching the period decipherment. [Numerical key, frame 1057](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M97/M97-013/M97-013-1057.jpg) · [Key transcription](../../morris1813/beling/key/codebook_M97_13_transcription.csv).

The conflicting glosses in the project's earlier alignment are real manuscript readings. On frame 0005 right, a clerk writes *none* over 358 and *would* over 1173. WE028 supplies *none* at 356 and *would* at 1199. The two passages favor the sheet assignments for 0085 and leave the anomalous glosses on 0005 attached to that witness. [Clerk's interlinear, frame 0005 right, first block](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0005.jpg).

Adams's No. 25 provides a control for the two similar numbers. Both image transcriptions read **1464.651.794** in *rix dollars* and **1349.551.205** in *both those Powers*. WE028 gives *ri-X-dollar* and *both-those-power* for the bare groups. Both halves of the sheet agree on **651 = X** and **551 = those**. The older alignment records **651 = those** from frame 0189, which remains a conflicting witness. The No. 25 examples support reading the group in No. 51 literally as *X* and leave its purpose in that sentence unresolved. [No. 25, frame 0168 left](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0168.jpg) · [First transcription, passages C and D](../beling1810/round2/codes_1810_reader1.txt#L38) · [Second transcription, passages C and D](../beling1810/round2/codes_1810_reader2.txt#L38) · [Older alignment](../pairs_jqa.txt#L325).

On **0189 left**, the clerk writes *of those Ord[ers] in Council* over the cipher sequence containing **1576.65?.911**. The candidate for *those* is centered near pixel **(1578, 2330)** on the 4496 × 3056 scan, measured from the upper left. Both readers saw **65** at the start. One read the last digit as **1**, agreeing with the older transcription, and the other read **7**. Compare the loop on the final 6 of the immediately preceding 1576 and the two straight 1 strokes in the following 911. WE028 gives *X* at 651 and *yet* at 657. The interlinear plaintext is clear, but the disagreement over the final digit makes this an uncertain example of 651 for *those*. [Frame 0189](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0189.jpg).

Frames 0188 right and 0189 left belong to the same dispatch, **No. 83, 28 April 1812**. Ford prints *as those of Russia* on p. 314 and *of those Orders in Council* on p. 315, matching the interlinear text at both spots. On 0188 right the existing transcription gives **692.551.1576.948** (*as-those-of-Russia* in WE028). A fresh image reader saw **531** as the middle group, with **551** a weaker visual alternative where the strokes overlap. The key gives *eighth* for 531, so the context and the codebook favor **551** at this earlier spot. The two occurrences establish the intended word and leave the conflicting digits on 0189 unresolved. [Dated first page and interlinear on 0188 right](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M35/M35-03/M35-03-0188.jpg) · [Cipher transcription, line 130](../codes_ford1812.txt#L130) · [Ford, vol. IV, pp. 314–315](https://archive.org/details/writingsofjohnqu08lcadam/page/314/mode/2up).

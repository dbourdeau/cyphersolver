# Reading DD in the exchange with Lesdiguières

On [207r.18.5](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f215/6160,4620,570,270/max/0/default.jpg)
and [207r.21.12](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f215/6800,5100,620,270/max/0/default.jpg)
a straight stem rises from the baseline inside the arch of a D. These
are the only occurrences labelled DD in the six pages. [Beck’s key](beck/key.tsv)
calls this sign straightD and proposes *quoy* from context. I adopt that
reading at both sites.

| Signs around DD | Passage |
|---|---|
| 4 DD W 8 15 | À quoy le dict sieur d’Esdiguières ne voulut si tost fere response |
| S X O DD a' W | Sur quoy il assigna certain jour |

In the first passage Lesdiguières defers his answer to the approach.
He tells the king of Navarre, who instructs him to find out what the
matter is. The second expression links that instruction to the next
action, fixing a day to meet. Each time *quoy* points back to an event.

## A check with both words left open

From the target directory run `python quoy.py "$folder"` on the five
[Henri IV OCR files](mais.md#reproduction). The [script](quoy.py) prints
the sign contexts from the transcription. The search assumes [15 = dict](dict_code.md).
It lowercases and removes accents, then counts every single word between
*a* and *le dict* and between *sur* and *il*. It ignores punctuation
when finding the words and records punctuation separately. The search
includes editorial matter and treats *a* and *à* alike.

| Word | a … le dict | sur … il |
|---|---:|---:|
| All candidates | 46 | 34 |
| quoy | 2 | 6 |
| laquelle | 1 | 5 |
| quoi | 0 | 1 |
| ce | 0 | 0 |
| cela | 0 | 0 |

Only *quoy* and *laquelle* occur in both frames. In the five *sur laquelle il*
passages the phrase follows a comma and refers to a feminine noun,
for example *restitution* or *conversion*. In all six *sur quoy il*
passages it follows a stronger break, twice a period, three times a
semicolon and once a colon. This punctuation belongs to the printed
comparison material. The cipher supplies the syntax independently.
Immediately before *sur* we have *qui lui manda de sçavoir que c’estoit*,
with no feminine noun for *laquelle* to resume. That favours the
event reading. The small sample cannot exclude unattested alternatives
such as *cela* or establish the spelling of a word written as a symbol.
The literal replay retains [DD].

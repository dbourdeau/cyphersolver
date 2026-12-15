# Two reports to Ottavio Piccolomini, November 1646

The writer of 24874 asks for information on the **Paesi Bassi**, the Low Countries, and discusses military and civil government. He refers back to his letter of the thirteenth. In 24876 the writer complains that the only orders from Bavaria are to fight, accompanied by letters of complaint. He then passes on a report that the duke of Bavaria wants peace. Both reports use the vowel table published by Václav Vlnas. WAINUT previously established that the table applies to these frames and recovered substantial portions of both. [Earlier reading and counts](../NOTES.md) · [Vlnas's photographs, appendix B21 and B22](https://theses.cz/id/p3p2kb/P_lohy_A_a_B.zip)

The [six-line postscript of 13 November](postscript-24873_2.md) may contain the earlier request. The proposed place name *Fiandra* depends on a blotted initial.

## Who wrote them?

On the neighboring signed letter, 24873_2, the subscription reads **Camillo Boccamaggiore**. The dateline gives the thirteenth and the scribal abbreviation for November. The independently catalogued letter from the same correspondent, 24880, supplies a comparison signature on its last frame. The long entry into the capital C, compressed *Camillo*, looped B, paired descending strokes in *maggiore* and long final flourish agree. The archive's record for 24880 names Boccamaggiore. In the original unrotated 2200 × 1650 JPEGs, compare rectangles (1940,55)–(2187,1025) in 24873_2 and (1925,1)–(2160,676) in 24880_2. The signature on the latter is fainter. The hands of the letter bodies alone do not establish personal authorship. [Archive record for 24880](https://www.portafontium.eu/cbguide/soaz/267/871?language=de)

The calendar of Thirty Years' War correspondence edited by Miroslav Toegel and colleagues identifies Boccamaggiore's letter from **Lamerdingen, 13 November 1646** (no. 920). The request for an account of Flanders and for news in cipher matches the neighboring letter. In 24874, *la mia delli tredeci* refers to the writer's own letter of the thirteenth, and the cipher again asks about the Low Countries. The common hand previously observed by WAINUT, the date reference and the shared request make Boccamaggiore a probable sender of 24874. Its photograph supplies no exact date or subscription of its own. [Published summary of no. 920 and editorial reference, n. 199](https://www.30jaehrigerkrieg.de/osterreich-leopold-wilhelm-erzherzog-von-iv/#:~:text=Boccamaggiore%20teilte%20Piccolomini%20am%2013.11.1646)

In no. 923, **Schrobenhausen, 25 November 1646**, Boccamaggiore reports to Piccolomini that Maximilian of Bavaria sends orders to fight and complaints, yet presses for peace at any price. Both statements occur in 24876 in the same order. The clear passage above the cipher also mentions a lack of bread, corresponding to the summary’s report of a shortage of provisions. No. 923 is a strong identification for 24876: the public search index of the 1981 edition also locates the inventory number on the page containing that entry. We could check the German summary and index but could not inspect the original printed page image to verify the reference directly. The correspondence was summarized in print long before the current work. [Toegel et al., *Der Kampf um den besten Frieden*, p. 295](https://www.digitalniknihovna.cz/nkp/uuid/uuid:f6dba45a-6546-4322-bcf0-6a6a641591ce) A German summary confirms the substance of the cipher. It cannot settle an Italian letterform or the missing conjunction. [Published summary of no. 923 and editorial reference, n. 203](https://www.30jaehrigerkrieg.de/osterreich-leopold-wilhelm-erzherzog-von-iv/#:~:text=aus%20Schrobenhausen%20an%20Piccolomini)

A further independent witness places Miguel de Salamanca, named in the clear ending of 24874, on the Vienna mission concerning Archduke Leopold Wilhelm's appointment to the Spanish Netherlands. Joseph Lefèvre cites Philip IV's letter to Castel-Rodrigo of 14 September 1646. The archduke's personal name is supplied by that historical identification. [Lefèvre, printed p. 135, note 2](https://academieroyale.be/academie/documents/ML8XXXVI1934LEFEVRE23014.pdf#page=141)

## Checking the calendar's public index

The Czech National Library's public search index puts both
24873 and 24876 on p. 295. It returns no page for 24874.
It returns two pages for 24880, pp. 260 and 299. The
query for *Abensberg* also matches p. 299. These page-level
co-occurrences help locate the December entry, but they
cannot tell which paragraph contains a given shelfmark.
An OCR miss is also possible for 24874. The page catalogue
for p. 295 marks the scan as private, and the printed
volume is listed at the State Regional Archive in
Litoměřice. [P. 295](https://www.digitalniknihovna.cz/nkp/uuid/uuid:f6dba45a-6546-4322-bcf0-6a6a641591ce) · [P. 299](https://www.digitalniknihovna.cz/nkp/uuid/uuid:ff70b5bf-95cb-4db5-b902-336b697bb158) · [Litoměřice holding](https://katalog.soalitomerice.cz/Record/SOA.259735)

To reproduce the index matches, run the following and
replace 24874 with each other inventory number.

```sh
curl -fsSG https://kramerius5.nkp.cz/search/api/v5.0/search \
  --data-urlencode 'q=root_pid:"uuid:d002fa10-7f50-11ec-b436-5ef3fc9bb22f" AND text:24874' \
  --data-urlencode 'fl=PID,dc.title' \
  --data-urlencode 'wt=json'
```

On p. 295, a proximity query with Solr phrase slop 150
matches **24876** with **923** and **Schrobenhausen**,
while the comparisons with **920** and **Lamerdingen**
return no match. The same window around **24873** matches
both sets, so that is a weaker proximity control. This
adds support for 24876 as no. 923 beyond sharing a page
with the entry. Phrase slop measures indexed token positions
and does not establish paragraph boundaries. The same index
returns no page for the adjacent shelfmarks 24875, 24877 or
24878, so the empty result for 24874 cannot establish
that the calendar omitted it.

To reproduce the 24876 check, use this value for `q`
in the command above. Substitute `Schrobenhausen`, `920`
or `Lamerdingen` for `923` to compare.

```text
PID:"uuid:f6dba45a-6546-4322-bcf0-6a6a641591ce" AND text:"24876 923"~150
```

For the December comparison, on p. 298 the public index
matches `text:"935 Boccamaggiore"~120`,
`text:"935 Salamanca"~120` and `text:"935 Abensberg"~120`.
On the next page it matches `text:"24880 Pressburg"~120`
and `text:"24880 Abensberg"~120`. Neither of the latter
two queries matches the other 24880 hit on p. 260.
This pattern supports the identification of 24880 with
the letter summarized in no. 935, possibly across the
page break. The public index gives only page hits, so
the placement of the shelfmark within the printed entry
and the reason for the p. 260 hit remain open. [P. 298](https://www.digitalniknihovna.cz/nkp/uuid/uuid:6490e295-2645-4153-b6c6-176b99f41508) · [P. 299](https://www.digitalniknihovna.cz/nkp/uuid/uuid:ff70b5bf-95cb-4db5-b902-336b697bb158) · [P. 260](https://www.digitalniknihovna.cz/nkp/uuid/uuid:a0c59e6b-9c17-4718-8e02-97651a451781)

## Reading the cipher

In 24874 L07–09, the last cluster on L07 is a descending *p*, a small loop, a minim, a 3 and two s/5 forms. The loop can be a null *e*. The beginning of L08 has a b/6-shaped initial and a crossed 4. Read across the break, the signs yield *paesi | bassi il*. Near the other end of L08 *dela mi|litia* introduces military administration before *governo politico*. The signed letter gives the same t in the corresponding words. [Comparison with the signed letter](24874.md#three-consonants-in-the-request-for-a-report) In L15 the 4 follows the descending *p* directly, giving *più sarano*. In L19–20 the closing adjective is written *inconpara|bile*. The two tall strokes in the last group differ: the first has a closed bowl, the second an open foot. These comparisons recover the substance of the request and its closing without a new cipher key. The [sign-by-sign table](passages.tsv) preserves uncertainties.

The [continuous reading and translation of 24876](24876.md) cover both cipher blocks. Of 47 newly divided cipher words, 43 follow the new sign copy using the frozen key and four require at least one explicit repair. The [full-frame reading of 24874](24874.md) follows the archduke’s request from acknowledgment of the letter dated the thirteenth through the closing promise of comfort. Of 110 cipher words, 103 follow the revised copy under the fixed key. Seven require explicit repairs. The earlier five-span check remains reproducible.

## How to check the reading

Download the appendix from the thesis record. Rotate its 2200 × 1650 photographs **90 degrees clockwise**. The two frames have SHA-256 hashes `4d2d44a7a6b8f8dc8690a0483f9cf8489244c2348ec5aaba7b524c83d4ed0cb4` (24874.jpg) and `3202240db2f9196c4603db0b1eb659c941f445374ef233456a3788680a154a2f` (24876.jpg). In the rotated image, 24874 L07–09 occupies approximately y670–850, L15 y1160–1220 and L19–20 y1460–1630. In 24876 the upper cipher block occupies y965–1300 and the lower y1500–1950. The project numbers only cipher lines in 24876. [Thesis record](https://theses.cz/id/p3p2kb/)

Run these commands from the target directory.

```sh
python second-reading/check.py
python scripts/check_marks.py
```

The first command decodes 15 selected spans with the frozen key and verifies every letter against the marked Italian. Nine spans require only the project's ordinary homograph choices on the new sign copy. Six need at least one explicit repair. The test checks what follows from each sign copy. A wrong copy can still pass it. The second command reproduces WAINUT's earlier whole-frame counts, whose word divisions differ. For the later 20-line edition run `python second-reading/check_frame.py`. For the ten-line edition of 24876 run `python second-reading/check_frame.py 24876`. Both preserve manuscript line breaks in their output.

OpenAI Codex (GPT-6) carried out this second reading. Separate model readers received one original photograph apiece and the vowel convention before seeing the earlier decipherment or the historical summaries. A third reader compared the signed neighbor and archive records. The first reader then rechecked the disputed Low Countries and closing groups against the filed transcription. No human palaeographic review is recorded.

The thesis identifies B21 and B22 as undeciphered. Its chapter 4.2 gives the key for 24873. No prior full Italian decipherment of either target frame has been located in this check. [Vlnas, chapter 4.2 and appendix list](https://theses.cz/id/p3p2kb/STAG89021.pdf)

### Access to the printed entry

The Czech National Library's item metadata confirms
that the linked object is **printed page 295** of
Toegel's volume VII. The item is marked private and
the OCR endpoint returns HTTP 403. The public
catalogue therefore verifies the page locator.
Direct collation of entry 923 with the manuscript
reference still requires access to the printed page.
Neubrandenburg's public library lists a reference
copy of the 1981 volume under **Pr 2277**.
[Czech National Library item metadata](https://kramerius5.nkp.cz/search/api/v5.0/item/uuid:f6dba45a-6546-4322-bcf0-6a6a641591ce)
· [Neubrandenburg holding](https://bibliothek-nb.de/Medien-suchen/Einfache-Suche?focusModule=searchmodule&id=0356163)

### Repaired words in the current full-frame editions

The replay counts a word as repaired when its marked sign-table
entry has braces. This includes suppressing an unread stroke
that may be a null. Square brackets in the continuous readings
also cover contextual choices the key permits, such as *io*
from `S7`, and clear abbreviations excluded from the cipher
totals. The two kinds of markup therefore measure different
things.

| Frame | Editorial words with explicit sign repairs |
| --- | --- |
| 24874 | L03 *Alteza*, *Serenissima*; L04 *la*; L05 *che*; L06 *essibisce*; L12 *avertimenti*; L14 *aspeta* |
| 24876 | L01 *vengono*; L02 *et*; L04 *conforme*; L07 *tutti* |

From this directory, `rg -n '\{' frame-*.tsv` shows the
underlying marks. After replaying each frame, compare its
standard output with the corresponding `decryption-*.txt`.

### Finding the archival frames

Porta fontium lists two finding aids for the Náchod
Piccolomini papers: **24**, *Korespondence Ottavia
Piccolomini*, and **28**, *Rodinný archiv Piccolomini
1431–1881, rejstřík*. The bibliography of the Czech
Academy of Sciences separately describes no. 28 as a
108-page index from 1984. These are finding-aid numbers.
For the two letters the item numbers remain **24874**
and **24876**.

Vlnas describes using a separate reading-room aid that
maps item-number ranges to microfilm reels. Chapter 3.2
explains the lookup but gives no reel number for either
frame. The item pages did not load in this check. Use
the two item numbers and the Náchod fonds when seeking
the originals or the corresponding reel. The online
guide and thesis supply no higher-resolution images of
these items.
[Porta fontium, fonds and finding aids](https://www.portafontium.eu/cbguide/soaz/267?page=3)
· [Czech Academy bibliography, no. 28](https://biblio.hiu.cas.cz/custom/pdf/bibliografie-rod_schaumburg_lippe.pdf#page=1)
· [Vlnas, chapter 3.2, printed pp. 23–24](https://theses.cz/id/p3p2kb/STAG89021.pdf#page=23)

### Replay the continuous editions

From the repository root, run
`python docs/_replay.py piccolomini1646 --check`.
The adapter applies the frozen key to both revised frame
tables and compares it with the continuous Italian. It
drops the clear initials and declares the permitted
S and G values before comparing. The result is **157**
editorially divided cipher words, with **nine marked
differences** and **zero unmarked differences**. This
word count follows the division of the continuous reading.
The profile's separate word count splits elided articles
and records the remaining brackets. A passing replay
checks consistency with the text and its annotations.

### How much depends on the lookalike signs?

Replay the two letters with each possible fixed assignment
for **S** and **G**, allowing no contextual alternatives.
The comparator gives these exact word counts.

| Value of S | Value of G | 24874 (110 words) | 24876 (47 words) |
| --- | --- | ---: | ---: |
| s | g | 62 | 19 |
| s | q | 61 | 19 |
| s | u/v | 78 | 25 |
| i | g | 62 | 27 |
| i | q | 61 | 27 |
| i | u/v | 80 | 34 |

Even the best fixed assignment fits only **114 of 157**
words exactly. Allowing the documented contextual
alternatives fits **148 of 157** without editorial
letter changes in the standard replay. The best fixed
assignment was selected after comparing all six on
these letters. The difference measures reliance on
context and gives no independent test of the reading.

Run from the repository root with
`PYTHONPATH=docs:targets/piccolomini1646 python`:

~~~python
from itertools import product

from _replay import compare
import replay

readings = replay.reading()
frames = replay.mechanical()
for s, g in product("si", "gqu"):
    values = {"S": s, "G": g}
    counts = []
    for frame, groups in frames:
        fixed = [[(sign, values.get(sign, value)) for sign, value in group]
                 for group in groups]
        counts.append(compare(frame, fixed, readings[frame], {}, replay.DIVIDED)[1]["exact"])
    print(s, g, counts)
~~~

### Which class values recur in both frames?

Use each frame's alignment to list the values assigned
to the two lookalike classes. The project replay folds
**v** into **u**.

| Frame | S as s | S as i | G as u/v | G as g | G as q |
| --- | ---: | ---: | ---: | ---: | ---: |
| 24874 | 27 | 23 | 32 | 2 | 5 |
| 24876 | 7 | 18 | 11 | 4 | 0 |

The value sets recovered with 24874 suffice for 24876.
In the reverse direction, using only values seen in
24876 leaves five unmarked disagreements in 24874:
*quela*, *queli*, *quelo*, and two occurrences of
*dunque*. Each needs **G** → **q**. The signed
13 November letter provides a separate example of
the consonant q before a cipher vowel in Vlnas's
transcription of *quanto*. These checks distinguish a
value absent from one frame from a value contradicted
by that frame. The counts come from the edited word
readings and do not establish a visual distinction
among the signs.
[Vlnas, chapter 4.2, printed p. 34](https://theses.cz/id/p3p2kb/STAG89021.pdf#page=34)

Run with the same imports and frame data as the preceding
test. For each frame, `compare(frame, groups, readings[frame],
replay.POLYPHONY, replay.DIVIDED)` returns the value
counts as its fourth result. To reproduce the reverse test,
compare 24874 with `{"S": ["i"], "G": ["u"]}` as the
permitted alternatives.

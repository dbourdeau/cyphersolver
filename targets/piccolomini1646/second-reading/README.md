# Two reports to Ottavio Piccolomini, November 1646

The writer of 24874 asks for information on the **Paesi Bassi**, the Low Countries, and discusses military and civil government. He refers back to his letter of the thirteenth. In 24876 the writer complains that the only orders from Bavaria are to fight, accompanied by letters of complaint. He then passes on a report that the duke of Bavaria wants peace. Both reports use the vowel table published by Václav Vlnas. WAINUT previously established that the table applies to these frames and recovered substantial portions of both. [Earlier reading and counts](../NOTES.md) · [Vlnas's photographs, appendix B21 and B22](https://theses.cz/id/p3p2kb/P_lohy_A_a_B.zip)

## Who wrote them?

On the neighboring signed letter, 24873_2, the subscription reads **Camillo Boccamaggiore**. The dateline gives the thirteenth and the scribal abbreviation for November. The independently catalogued letter from the same correspondent, 24880, supplies a comparison signature on its last frame. The long entry into the capital C, compressed *Camillo*, looped B, paired descending strokes in *maggiore* and long final flourish agree. The archive's record for 24880 names Boccamaggiore. In the original unrotated 2200 × 1650 JPEGs, compare rectangles (1940,55)–(2187,1025) in 24873_2 and (1925,1)–(2160,676) in 24880_2. The signature on the latter is fainter. The hands of the letter bodies alone do not establish personal authorship. [Archive record for 24880](https://www.portafontium.eu/cbguide/soaz/267/871?language=de)

The calendar of Thirty Years' War correspondence edited by Miroslav Toegel and colleagues identifies Boccamaggiore's letter from **Lamerdingen, 13 November 1646** (no. 920). The request for an account of Flanders and for news in cipher matches the neighboring letter. In 24874, *la mia delli tredeci* refers to the writer's own letter of the thirteenth, and the cipher again asks about the Low Countries. The common hand previously observed by WAINUT, the date reference and the shared request make Boccamaggiore a probable sender of 24874. Its photograph supplies no exact date or subscription of its own. [Published summary of no. 920 and editorial reference, n. 199](https://www.30jaehrigerkrieg.de/osterreich-leopold-wilhelm-erzherzog-von-iv/#:~:text=Boccamaggiore%20teilte%20Piccolomini%20am%2013.11.1646)

In no. 923, **Schrobenhausen, 25 November 1646**, Boccamaggiore reports to Piccolomini that Maximilian of Bavaria sends orders to fight and complaints, yet presses for peace at any price. Both statements occur in 24876 in the same order. The clear passage above the cipher also mentions a lack of bread, corresponding to the summary’s report of a shortage of provisions. No. 923 is a strong identification for 24876: the public search index of the 1981 edition also locates the inventory number on the page containing that entry. We could check the German summary and index but could not inspect the original printed page image to verify the reference directly. The correspondence was summarized in print long before the current work. [Toegel et al., *Der Kampf um den besten Frieden*, p. 295](https://www.digitalniknihovna.cz/nkp/uuid/uuid:f6dba45a-6546-4322-bcf0-6a6a641591ce) A German summary confirms the substance of the cipher. It cannot settle an Italian letterform or the missing conjunction. [Published summary of no. 923 and editorial reference, n. 203](https://www.30jaehrigerkrieg.de/osterreich-leopold-wilhelm-erzherzog-von-iv/#:~:text=aus%20Schrobenhausen%20an%20Piccolomini)

A further independent witness places Miguel de Salamanca, named in the clear ending of 24874, on the Vienna mission concerning Archduke Leopold Wilhelm's appointment to the Spanish Netherlands. Joseph Lefèvre cites Philip IV's letter to Castel-Rodrigo of 14 September 1646. The archduke's personal name is supplied by that historical identification. [Lefèvre, printed p. 135, note 2](https://academieroyale.be/academie/documents/ML8XXXVI1934LEFEVRE23014.pdf#page=141)

## Reading the cipher

In 24874 L07–09, the last cluster on L07 is a descending *p*, a small loop, a minim, a 3 and two s/5 forms. The loop can be a null *e*. The beginning of L08 has a b/6-shaped initial and a crossed 4. Read across the break, the signs yield *paesi | bassi il*. Near the other end of L08 *dela mi|li[t?]ia* introduces military administration before *governo poli[t?]ico*. The letters in brackets depend on t/6-shaped strokes. In L15 the 4 follows the descending *p* directly, giving *più sarano*. In L19–20 the closing adjective is written *inconpara|bile*. The two tall strokes in the last group differ: the first has a closed bowl, the second an open foot. These comparisons recover the substance of the request and its closing without a new cipher key. The [sign-by-sign table](passages.tsv) preserves uncertainties.

The [continuous reading and translation of 24876](24876.md) cover both cipher blocks. Of 47 newly divided cipher words, 37 follow the new sign copy using the frozen key and ten require at least one explicit repair. The [full-frame reading of 24874](24874.md) follows the archduke’s request from acknowledgment of the letter dated the thirteenth through the closing promise of comfort. Of 110 cipher words, 94 follow the revised copy under the fixed key. Sixteen require explicit repairs. The earlier five-span check remains reproducible.

## How to check the reading

Download the appendix from the thesis record. Rotate its 2200 × 1650 photographs **90 degrees clockwise**. The two frames have SHA-256 hashes `4d2d44a7a6b8f8dc8690a0483f9cf8489244c2348ec5aaba7b524c83d4ed0cb4` (24874.jpg) and `3202240db2f9196c4603db0b1eb659c941f445374ef233456a3788680a154a2f` (24876.jpg). In the rotated image, 24874 L07–09 occupies approximately y670–850, L15 y1160–1220 and L19–20 y1460–1630. In 24876 the upper cipher block occupies y965–1300 and the lower y1500–1950. The project numbers only cipher lines in 24876. [Thesis record](https://theses.cz/id/p3p2kb/)

Run these commands from the target directory.

```sh
python second-reading/check.py
python scripts/check_marks.py
```

The first command decodes 15 selected spans with the frozen key and verifies every letter against the marked Italian. Six spans require only the project's ordinary homograph choices on the new sign copy. Nine need at least one explicit repair. The test checks what follows from each sign copy. A wrong copy can still pass it. The second command reproduces WAINUT's earlier whole-frame counts, whose word divisions differ. For the later 20-line edition run `python second-reading/check_frame.py`. Its raw output preserves manuscript line breaks.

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

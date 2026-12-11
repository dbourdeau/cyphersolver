# The two clear witnesses

The fair copy and the corrected draft preserve the entire memorandum. The heading, the conditions in the same sequence and the concluding reference to the declaration of 13 December 1643 identify it across all three witnesses. Both clear texts belong to HStAD E 8 A Nr. 212/2. Read the fair copy in the order [3](https://digitalisate-he.arcinsys.de/hstad/e_8_a/212--2/e_8_a%23212%c2%a72~0003.jpg), [4](https://digitalisate-he.arcinsys.de/hstad/e_8_a/212--2/e_8_a%23212%c2%a72~0004.jpg), [9](https://digitalisate-he.arcinsys.de/hstad/e_8_a/212--2/e_8_a%23212%c2%a72~0009.jpg). The intervening leaves 5–8 carry the draft, docketed *Cpt.*[?]. The lab's Gemini-assisted archive search located the witnesses while paging the companion papers.

## Transcription

The [diplomatic transcription](witnesses/transcription.txt) follows each hand line by line, including the draft's corrections. Capitals, umlaut marks, doubled consonants, nasal abbreviations and the endings of princely titles are sometimes difficult to distinguish. The recurring abbreviated style is transcribed approximately as *Fr. Gn.* in the fair copy. Punctuation and word spacing are editorial where indistinct. A trailing hyphen represents the manuscript's line-division sign. Square brackets mark an expansion or a doubt. Braces record additions, marginal insertions and cancellations. “uncl.” means the deleted letters could not be read.

A second reader transcribed both manuscripts before consulting the edition's word list or the first searcher's code table. The reader knew the proposed identification and had reviewed the cipher previously. The initial readings, their SHA-256 digests, and every subsequent alteration to them are preserved. Six letter-slot credits require a rereading after comparison. Readers can exclude all six when assessing the independent first pass. [Fair](witnesses/fair.tsv) · [Draft](witnesses/draft.tsv) · [Digests](witnesses/freeze.sha256) · [Corrections](witnesses/corrections.tsv)

## Agreement with the ciphertext-only edition

| Earlier threshold | Included slots | Same spelling | Further matches allowing spelling, numeral or word division | Total matched | Matched without rereading |
|---|---:|---:|---:|---:|---:|
| Internal | 223 | 185 | 32 | **217** | 211 |
| Conservative | 176 | 148 | 24 | **172** | 166 |

The conservative group is a subset of the internal group. Each denominator counts letter-spelled slots in the published division. The 73 code occurrences and passages already in clear on the cipher manuscript are outside both denominators. “Same spelling” ignores case, punctuation and line breaks. The broader column admits such pairs as *erklärt/erclärt*, *ohn/ohne* and *drey/3*. Each part of a joined word is compared separately, with its shared fair-copy token cited in both rows. A different grammatical ending is a miss even when the word is identifiable. A disagreement can be a variant between copies. [Slot collation](witnesses/collation.tsv) · [Counts](witnesses/accuracy.json)

Five internal slots differ in grammatical form: *ihro/Ihre*, *freundbruderlichen/freundbrüderlichem*, *jenige/-jenigen*, *im/in* and *freundlichem/freundlichen*. The conservative set includes the first, third and fourth. The spelling of *geleitlich* remains too doubtful to count in either set. If identifying the same lexical material despite a grammatical difference suffices, the figures are 222/223 and 175/176. None of these rates measures letter-by-letter accuracy.

Across all 231 letter slots, 219 match as word forms, eight differ grammatically, and one is uncertain. Two further slots have the right **editorial completion**: *welch‹en›* and *nachthei‹l›*. The third completion fails: both clear texts have *gestanden* where the cipher edition printed *gewe‹s›en*. With merc2 treated as silent, the word signs give *geween*. Giving merc2 the value s would spell *gewesen* here but would still disagree with both clear witnesses. [Mechanical decryption](decryption.txt)

## Code signs

Each C-row of the collation gives the earlier proposal and the clear wording for that occurrence. “Exact” on those rows judges the stated proposal at its original granularity. For a person, polity or honorific it credits the referent or grammatical function. It does not recover the title's exact words. All 11 proposed types have support in this sense, covering 56 occurrences: 34 names, offices or pronouns and 22 connectives or negatives. The remaining 17 occurrences had been left open. [Code table](codes.tsv)

The clear copy names the archbishopric of Bremen (100), Lower Katzenelnbogen (105) and the Lower Hessians (43). Where 101 occurs, the equivalents concern Danish recruitment or the Danish undertaking. At A07 the cipher puts *expetition* after the conjunction and the clear copies put it before. At B01 *vorberürte* qualifies *werbungen*; the dividing point between K and 101 is inferred. A single fixed expansion for 101 would overstate the evidence. B corresponds to *auch*, K to *sondern* and L to *dann*. C corresponds to *aber* on 004.3. At the second occurrence the draft has *aber*; the fair copy appears to read *das* at its worn edge. Two ß slots fall between adjacent clear words. The third follows a title that 63 can represent alone. The manuscripts do not distinguish a null, a separator and a possible share of that title at the first occurrence.

## Nulls

Omitting dblbar yields the same word form in 32 of its 34 internal word slots, g in 8/9, i in 4/4 and merc2 in 3/4. For example, *intention* requires no extra letter for the hash in its span, and *beschwerung* at A14 requires none for merc2. The earlier conservative threshold excluded 47 words that the internal one admitted. The fair copy supports 45 of those 47 word forms. [Per-sign evidence, with all slot IDs](witnesses/nulls.tsv)

The rare pshort occurs inside *den*, which is spelled exactly in the fair copy. In *hochgedacht* and *bruder*, the internal l and p occur inside matching stems, but the clear endings differ. The comparison cannot prove that a sign between words had no other use. Of the 399 sign occurrences treated as nulls, 260 lie outside word spans; seven sign types occur only there. The printed null key therefore retains its original evidential grades. ß belongs to the separate set of 73 code slots.

## Which wording did the cipher follow?

| Cipher | Fair copy | Draft |
|---|---|---|
| B13–14 *im widrigen fall* | 004.14 *in widrigen fall* | 006.16–17 *im Wi-drigen fall* |
| B23–24 *Da-fern aber* in clear | 004.24 *Wofern aber* | 007.6 *Dafern aber* |
| C01 *zu freundlichem dienst* | 009.5 *zu freundlichen dienst* | 007.12–13 *zu freund-lichem dienst* |
| B22 *gewe‹s›en* | 004.22 *gestanden* | 007.4 *gestanden* |
| B27 single code 83 | 009.3–4 gives Bremen and the title *Generalissimi* | 007.10–11 adds *und Vehrd[en]* |

The unciphered *Dafern* is the strongest discriminator because it requires no key. The cipher is closer at these points to the corrected draft. The marginal *den lauffplatz* in the draft has entered both the fair copy and the cipher. Neither clear witness has the cipher's order of nouns at A07. A lost intermediate copy would fit the evidence; direct descent from the surviving draft cannot be established. The first use of 83 cannot decide between the two versions of the archbishop's title.

There are differences in the clear islands, too. B10 has *Wo ob aber*, against *Wo es aber* in both clear witnesses. At C15 the cipher manuscript itself appears to read *deßhalbs*; the pre-collation edition printed *dissfalls*. Neither passage enters the word counts. [Cipher manuscript, second image](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_013.jpg)

## Checks on the companion-file identifications

| Reported identification | Result of checking the images |
|---|---|
| Clear copies and code table | **Confirmed** for the two complete witnesses and the 11 prior semantic proposals. **Corrected** for the assertion of 100% word agreement, the eight supposedly fixed new values, the invariant form of the honorific and the claim that there are only two wording differences. Unknown codebook wording remains marked in the table. |
| E 8 A Nr. 212/2, image 33 | **Confirmed** for interlinear glosses, Gießen, 8 April 1644, and use of the same letter alphabet in sampled passages. The old key gives *zu*, *Schadt*, *Nidda* and *Aprilis* from the sign sequences. **Corrected** for the reported surname *Sigert*. The gloss and cipher agree on *Schadt*. The number 67 is written below what reads *und*. An identical complete nomenclator and attribution of this sheet to Willich personally are **unchecked**. [Image 33](https://digitalisate-he.arcinsys.de/hstad/e_8_a/212--2/e_8_a%23212%c2%a72~0033.jpg) · [Checked sequences](witnesses/gloss_033.tsv) |
| D 4 Nr. 115/4, May protocol | **Confirmed**. On the right of image 013, *Actum Vöh[r]de den 14. Maij Anno 1644* heads six numbered proposals. Johann seeks command as lieutenant general in Holstein and Jutland, with 2,000 foot. The requested 6,000 thalers of recruiting money and 2,000 for half a muster month recur as 8,000 in the reply on image 014, to be sent from Hamburg to Frankfurt when the expected funds arrive. The identity of the lieutenant colonel as Dietrich is **unchecked**; the name in the heading is difficult. [Image 013](https://digitalisate-he.arcinsys.de/hstad/d_4/115--4/hstad_d_4_nr_115--4_013.jpg) · [Image 014](https://digitalisate-he.arcinsys.de/hstad/d_4/115--4/hstad_d_4_nr_115--4_014.jpg) |
| D 4 Nr. 115/4, November letter | **Confirmed** for Friedrich's subscription, 24 November 1644 and a postponement. The king found the latest conditions *etwas schwer* and wanted *einigen Anstand*. The letter mentions the fleet and Schonen. **Corrected**: the dateline appears to read *Glücksburg*, with a final *-burg*, rather than Glückstadt. The letter refers to the envoy without naming Cobe. A final rejection on that date is **unchecked**. [Image 011, right](https://digitalisate-he.arcinsys.de/hstad/d_4/115--4/hstad_d_4_nr_115--4_011.jpg) |

The image numbers in the last two rows are the archive's filename numbers. The [source inventory](witnesses/sources.tsv) gives the image URLs and SHA-256 digests of the files examined.

# James J. Hill’s telegrams to Nichols, Farrer and Ward, 1895–96

More Hill telegrams in the same code: [hill1894](../hill1894/NOTES.md) (+200) and [hill1893b](../hill1893b/NOTES.md) (+400).

Hill tells Ward that George Stephen will not ask Jacob Schiff to give up his portion. Three weeks earlier,
Hill told Gaspard Farrer that he thought he could secure a share in a transaction.
The two wires leave open whether they concern the same property.

These four English telegrams in the Minnesota Historical Society’s [James J. Hill Papers](SOURCES.md)
use the known Slater setting +200. The result is partial. Of 90 cipher words, 84 are read without brackets
(82 directly from the [key](KEY.md) plus two phonetic names attested by independent
contemporary +200 period glosses in MNHS 5160 and 5221) and six carry editorial marks. This count includes the passages preserved in
Hill’s drafts.

| MNHS | Date | Recipient | Groups | Cipher words | Holes | Share |
|---|---|---|---:|---:|---:|---:|
| [5282](reading_5282.md) | 12 June 1896 | F. E. Ward | 6 | 6 | 0 | 1.000 |
| [5265](reading_5265.md) | 20 May 1896 | Gaspard Farrer | 27 | 27 | 1 | 0.963 |
| [5134](reading_5134.md) | 8 August 1895 | E. T. Nichols for Jacob Schiff | 60 | 54 | 5 | 0.907 |
| [5129](reading_5129.md) | 11 July 1895 | E. T. Nichols for Jacob | 3 | 3 | 0 | 1.000 |

## The messages

**5282.** “Wire Jacob. Have cable from Estevan. While greatly obliged to you he will not ask
⟦you to give up your portion⟧.” [Stephen’s cable, 5283](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00698/pdf/5283.pdf),
received at St Paul at 3 p.m. that day, says “prefer waiting on chance Daley later on”.
It supports the sense of Hill’s 5:11 p.m. message from Silvana without repeating the clause.
The proposed connection to the Hearst interest in Anaconda is an inference.

**5265.** [Hill’s pencil draft](contemporary_5265.txt) already gives the first 17 code positions
through *croft* (“country”). The ten further words start at *pendulum*. “Think can get
⟦participation⟧ with ⟦Exploration⟧ Company. Will cable anything important. While ⟦investment⟧
is ⟦excellent⟧ my object is ⟦to secure you what you want⟧.” The short copy
[5264](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00698/pdf/5264.pdf)
repeats the middle in code. Under it, Hill’s office left the last sentence in shorthand with red
code prompts. The shorthand remains unexpanded. The sentence here comes from the code.

**5134.** In the London quotation, “Coster, ⟦[?Morawetz], [Cromwell]⟧ and ⟦Beaman all⟧ agree further ⟦consideration useless delay⟧. Such ⟦procrastination⟧ deplorable and ⟦dangerous⟧.” The wire gives no stop after *useless*. The [Stephen calendar card JJHS02503](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00729/pdf/jj_hill/stephen_and_smith_calendar/JJHS02503.pdf) indexes a decoded Estevan-to-Hill cable of 8 August. The decoded copy is not online. Its identity with the quoted cable remains unverified. The [draft](contemporary_5134.txt) already gives Hill’s reply about a shareholder injunction. The full wire is included for comparison.

*Evidence for four of the five holes, 29 December 2026.* The pencil draft on pp. 3–4 covers the whole wire, not only the reply. It has four names in clear where the typed wire has code
(the two in the quotation are in [contemporary_5134_quotation.txt](contemporary_5134_quotation.txt)):

| Page | Pencil | Typed wire | Key alone |
|---|---|---|---|
| 3 | retributive barrel *Stetsons* rivalled | structure sports | State Sons |
| 3 | Coster *Morawitz* dancing worldly | myrtle wets | More Vortex |
| 3 | Barclays or *Coster* could have given | commandant | Coaster |
| 4 | provided *Stetson* and Simpson | structure sport | State Son |

Morawitz is Hill’s spelling for Victor Morawetz. *Dancing worldly* (Cromwell) is code in the pencil too. The four names stay bracketed and stay holes, because the count follows what the key gives:
49 of 54 (0.907) here and 84 of 90 in all. Counted with the draft, beside those figures, they would be 53 of 54 (0.981) and 88 of 90 (0.978).
A second AI reader, not told the names, read Stetsons and Morawitz as fairly sure and Stetson (p. 4) as moderately sure. It read the word before “could” as Caster or Carter, the same word in the same hand
as two others that the typed wire has in clear as “coster”. No person has checked these four words. Contributed by Brice Dudout, with Claude (claude-opus-5-6), on Craig Vander Galien’s reading.

**5129.** “⟦Matters⟧ have ⟦quieted⟧ down ⟦here⟧.” Hill does not specify what had quieted down.

## How to check the text

Braces in the transcripts group the code for one intended word. Each T line in the decryption
has its unedited K line below it. Double brackets in the readings enclose code, square brackets
mark anything beyond the literal output, and a question mark identifies a doubtful expansion.
Each word with a square bracket counts as a hole, even where a draft supports it. A two-part name
counts once. Clear words, transmitted aliases, addresses and signatures are outside the measure.
Literal Slater values have grade H. The unshifted *simp* has grade C from the draft.
Independent contemporary +200 period glosses confirm *Serges* = *Siemens* ([MNHS 5221, p. 2](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00698/pdf/5221.pdf), 17 March 1896, Estevan to Hill, pencil gloss *Siemans* over *Serges*) and *betide matutinal* = *Beaman* ([MNHS 5160, p. 1](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00698/pdf/5160.pdf), 28 September 1895, Hill to Nichols, red-ink gloss *Beaman* over *betide matutinal*); Morawetz remains grade M.

Run from the repository root.

```
python3 targets/hill1895/replay.py
python3 docs/_replay.py hill1895 --check
python3 docs/_validate.py hill1895
```

The first command rebuilds the rank table from the patched index, regenerates the four literal
decryptions in memory, compares the clear words in order, and recounts the readings. The second
lists editorial differences in [replay.tsv](replay.tsv). The third scores all 96 groups in
[validation.tsv](validation.tsv), including the draft passages. The test is underdetermined for
the set and for 5134 alone. Each other text is too short. The evidence comes from the known key
and contemporary parallels. No statistical confirmation is claimed.

## Transcription doubts

- Message and Crop (5129, lines 1–2) - read: message and Crop. Checked: image, decode. The enlarged type resolves the first pass “missive”. Both words are clear text.
- Serges, azure, howsoevers (5134, p. 1) - read: as typed. Checked: image, decode, transcription. The pencil copy repeats the sequence. Carrying the s gives Seamans and Hill’s.
- Structure sports, myrtle wets (5134, p. 1) - read: as typed. Checked: image, decode, transcription. The pencil has Stetsons and a spelling resembling Morawitz. More plus the sound of wets is conjectural.
- Matutinal, amuse, agree, defended (5134, p. 1) - read: as typed. Checked: image, decode, transcription. The pencil appears to have amused. The typescript has amuse, giving all, followed by clear agree. In pencil defended stands over the cancelled dangerous. Deplorable remains clear.
- Commandant, crier, gramineous, alchemical, cupidity and livid (5134, p. 1) - read: as transcribed after enlargement. Checked: image, decode, transcription. The draft helped distinguish could, given, advice, creating and liability. The first pass elemental would yield dune.
- Few, simp, regnant, raise, deluge and prudent (5134, p. 2) - read: as typed. Checked: image, decode, transcription. The draft may have four for few. The typed raise is clear, replacing a tentative verse. Regnant gives record. The draft helps identify decision and prompt. Its Such before decision differs from the typed and.
- Sightless, wideneds, falsity and widened (5265, lines 1, 2, 4 and 6) - read: as typed. Checked: image, decode, transcription. The ruling crosses three lines. The enlarged type and the red prompts confirm wideneds, with final s, and the last widened without it. The draft alone has plural shares. The shorter 5264 confirms falsity.
- Have, Veterinary and louisa (5282, lines 1 and 4) - read: have, Veterinary, louisa. Checked: image, decode. The underlying scan shows the strokes under the watermark. Veterinary and louisa give up and your.

## Remaining gaps

- 5134, myrtle wets - blocker: needs-physical-access. More plus the sound of wets suggests Morawetz. The indexed decoded cable (JJHS02503) could settle it if it contains the quotation.
- 5134, Stetson twice, Cromwell and Coster - blocker: needs-physical-access. State Son, Crumb Well and Coaster give phonetic forms. Hill's own 5134 pp. 3–4 draft has Stetsons, Coster and Stetson in clear. The London original or decoded copy would establish the quoted spellings.
- 5265, share[s] - blocker: needs-physical-access. The office copy lacks the plural ending. The draft supplies it. No receiving copy is linked to establish what reached Farrer.

## Escalation

- [x] siblings: compared the Nichols pairs 5137 and 5140–5142, *metal* in 5143, Ward 5187, the shorter Farrer copy 5264, the company phrase in 5280 and Stephen’s 5283.
- [x] clear-pages: compared 5134 pp. 3–4 with pp. 1–2 and 5265 p. 2 with p. 1. The code words on 5264 support the ending. Its shorthand still needs expansion.
- [x] known-keys: applied Bourdeau’s +200 from the dated pairs. The separate Adams example is a [key note](KEY.md). MNHS lists undated telegraph codes in 20.F.2.3 without scans.
- [x] print: searched the [histories, calendars and earlier work](PRIOR_ART.md). The [reorganization plan of 16 March 1896](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00698/pdf/5546.pdf#page=1) names Cromwell and Beaman as counsel to the committee and Stetson and Morawetz as counsel to the managers.
- [x] key-rebuild: checked the printed columns for Get, Jasmine, Jibing and Prosaic and repeated the lookup.
- [x] retry: compared the two readings of wets, the split names with the draft, and the plural endings with both copies. No other digitized copy resolved the differences.

## Credits and AI use

Minnesota Historical Society, James J. Hill Papers 00698 and calendars 00729. Hill and his office
supplied the drafts, annotations and shorthand. Daniel Bourdeau identified Slater and the settings.
Brice Dudout supplied the original [hill1893](../hill1893/NOTES.md) target and index. Andrew Beling’s
[#1938](https://github.com/dbourdeau/cyphersolver/issues/1938) examined the earlier Daly telegram.

Craig Vander Galien directed the work and searched Google Books. OpenAI Codex 6.3 Astra transcribed
the scans, applied Slater, checked the printed entries and prepared the replay. Claude Opus 5.5
compared the scans, key and prior work in an internal review. All image checks were by models.
The initial lookups used the 1888 Slater transcription from the Macdonald study and Peter Norvig’s
[word frequencies](https://norvig.com/ngrams/). The replay follows the corrected 1890 index and
Brice Dudout’s convention for suffixes.

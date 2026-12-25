# A second transcription of the seven letters (Andrew Aymeloglu, 23 December 2026)

This adds to Craig Vander Galien's reading in the folder above and changes none of its files. The first reading is Craig's.

The cipher was transcribed again without reference to the first reading. Two AI readers copied the signs from enlargements (four times, full contrast) without the key or the language, and a third settled the 95 stretches where they differed or were unsure. The result was fixed by hash, read with the same Eusum alphabet and nulls, and only then compared. The [key.tsv](key.tsv) here also gives values to four whole signs that the folder's key leaves open (below). One limit: the person directing the readers already knew the sense of 8928. The files here have new header lines; the sign rows are the hashed ones. Method, readers' rows and rules: [aaymeloglu/unsolved-ciphers](https://github.com/aaymeloglu/unsolved-ciphers/tree/main/nassau-ewsum-1593).

[comparison.tsv](comparison.tsv) lists every word on which the two differ or either is unsure. `<id>.transcription.txt` has the signs and `<id>.words.txt` the key output divided into words (`?` a hole, `^` a word that needs a doubtful sign's second reading, `_` a sign with no settled value). Three names in the transcriptions are not in the key: `RB2`, a corner with two dots that all three readers saw twice in 8926 (*syn*, *geschut*) and the key lacks; `S_OTHER`, one reader's unlisted shape; and `S_NUM_96`, one reader's figure for the sign read 98.

## Words open in words.tsv that both transcriptions spell the same way

There are 32. The second transcription also has a hole or a doubtful sign in 21 words that words.tsv counts as firm, so each letter has two bounds. The upper one accepts the 32 words. The lower one also takes out every disputed word.

| Letter | Now | Words | Lower | Upper |
|---|---:|---|---:|---:|
| 8924 | 92 of 104 | gnogsame, twe, halue, corteuwen, uan, runen, ende, ter, klenke, moders | 96 (92.3%) | 102 (98.1%) |
| 8925 | 76 of 81 | derwers, den, opt, an, besten | 77 (95.1%) | 81 (100%) |
| 8926 | 84 of 94 | op, die, by, na, an, u, twe | 87 (92.6%) | 91 (96.8%) |
| 8927 | 28 of 29 | none | 27 (93.1%) | 28 (96.6%) |
| 8928 | 20 of 24 | het, des, uiants | 23 (95.8%) | 23 (95.8%) |
| 8929 | 49 of 77 | hebben, doch | 47 (61.0%) | 51 (66.2%) |
| 8930 | 54 of 72 | deden, den, an, t, ruiter | 57 (79.2%) | 59 (81.9%) |
| **All** | **403 of 481** | | **414 (86.1%)** | **435 (90.4%)** |

Only 8928 changes class whichever bound is used. 8925 stays over the bar at the lower bound by a single word, and three of its words are open to question (*derwers*, *an*, *besten*), so it should not be marked read on this alone. 8924 and 8926 depend on the disputed signs.

In 8928 no word is disputed. The one hole left is Groningen, a whole sign.

Evidence for words that were open for want of a parallel:

- *derwers* (8925): *derwers te trecken* is printed in the *Bijdragen en mededeelingen van het Historisch Genootschap*. *Derwerts* is the usual form.
- *an besten* (8925): [Egbert Alting's Groningen diary](https://www.dbnl.org/tekst/alti011diar01_01/) has *guederen an besten verwaert*. Two outside model reviews disagreed on whether this is enough.
- *uan runen ende ter klenke* (8924): Ruinen and Ter Klencke, both in Drenthe.

## Whole signs

- Figure 8 open at the top (8929 L09): *geschut*, on KHA scan 074. It fits the sentence, which goes on to speak of the time before *het geplant is* ("it is planted").
- Barred omega (8929 L05): *Jan van der Stappen*, KHA 075 (*Jan van Stappen*) and 088 (*Jan vand' stappen*).
- Tall crossed A (8930 L07): *Emlcamp* (Emlichheim).
- Paired curls (8930 L10): 98, *die viandt* on KHA 075. One of our readers saw 98 and the other 96 or 98, so we do not count it.

## Words firm in words.tsv that the second transcription disputes

These need a person to look at the sign. In most, the sense wants the form in words.tsv and the second transcription has one dot or wall different, which may be the clerk's slip.

| Letter | words.tsv | Second transcription |
|---|---|---|
| 8924 | also, om, enich, geschieden | alse, em, enicr, gesc_hieden |
| 8925 | enige, selue, angaende, de uiandt | edige, seloe, kngaende, die uiant (one sign of *uiant* doubtful) |
| 8926 | bestelt, geschut | beslelt, ge_chuts |
| 8929 | sien, brogt, ganslyck | sien_, bregt, ganilyck |
| 8930 | uan | uakd |

The second transcription also marks one sign as doubtful in *konnen* and *tyt* (8924), *syn* twice (8926), *wy* (8927, 8929) and *diligentie* (8930). Other differences are spelling or word division (*guiden* / *luiden*, *soude* / *solde*, *an gelegen* / *angelegen*) and are in the table.

## Clear handwriting

Read again on the scans, with a second AI reader who saw neither version:

| Letter | Current text | Proposed |
|---|---|---|
| 8924 | aldaer is voorloopen | aldaer is verloepen |
| 8925 | van Ulcke [?] verstaen | van Vlcke verstaen |
| 8929 | wat middel om beter te syn | wat middel am besten syn (*am* or *an*) |
| 8929 | hoe het met den proviande staet | woe het met den prouiandtm[eeste]r staet ("how matters stand with the victualling officer") |
| 8929 | brandt gy van Drente in becommet | brandt hij van Drente in becommen |
| 8930 | als ghij g[…] dan hebt | als ghij gisteren daen hebt ("as you did yesterday"; *gisteren* likely, not certain) |

Models: the readers and this comparison are Claude (Opus 5.6). Gemini and GPT reviewed the readings from the text only.

# James J. Hill’s telegrams in Slater’s code at +200, 1893–1897

“Conflict between rival labour organizations has resulted tie up our line Montana and Washington.” Hill, president of
the Great Northern Railway, sent this to London in code, in the same message in which he tried to sell bonds there.
This folder holds seventeen telegrams from fourteen items of his papers: his private view of a railway strike, of the
fight over the Northern Pacific in 1895, and of the choice of a new president for the Atchison road.

The code book and both of Hill’s settings were identified by Daniel Bourdeau on
[7 December 2026](../../research/sweep_2026-12-07_500_mnhs_hill_1895/slater_1895_results.md). What is new here is the
readings. We claim no new key. Sibling folders in the same code: [hill1893](../hill1893/NOTES.md) (Brice Dudout),
[hill1895](../hill1895/NOTES.md) (Craig Vander Galien, the same setting) and [hill1893b](../hill1893b/NOTES.md)
(setting +400, sent with this one).

| MNHS | Date | To | Code words | Code words read | From the image and the book alone | Holes (strict, of whole words) |
|---|---|---|---:|---:|---:|---:|
| [6026](reading_6026.md) | undated, after 14 Aug. 1893 | E. T. Nichols | 19 | 19 | 14 | 2 of 16 |
| [6034](reading_6034.md) | undated, April 1894? | E. T. Nichols | 34 | 34 | 34 | 0 of 34 |
| [6037](reading_6037.md) | undated, April 1894? | George Stephen (“Estevan”) | 52 | 52 | 51 | 1 of 52 |
| [6040](reading_6040.md) | undated, 1894? | George Stephen (“Estevan”) | 10 | 10 | 10 | 0 of 10 |
| [5126](reading_5126.md) | 9 July 1895 | E. T. Nichols, for Jacob Schiff | 17 | 17 | 17 | 0 of 17 |
| [5127](reading_5127.md) | 10 July 1895 | E. T. Nichols, for Jacob Schiff | 11 | 11 | 11 | 0 of 11 |
| [5128](reading_5128.md) | 10 July 1895 | E. T. Nichols, for Jacob Schiff | 13 | 13 | 13 | 0 of 13 |
| [5130](reading_5130.md) | 12 July 1895 | E. T. Nichols, for Jacob Schiff | 14 | 14 | 14 | 0 of 14 |
| [5135a](reading_5135a.md) | 9 August 1895 | E. T. Nichols, for Jacob Schiff | 22 | 22 | 22 | 0 of 22 |
| [5135b](reading_5135b.md) | 9 August 1895 | E. T. Nichols, for Jacob Schiff | 28 | 27 | 23 | 2 of 27 |
| [5135c](reading_5135c.md) | 9 August 1895 | E. T. Nichols, for Jacob Schiff | 73 | 73 | 73 | 0 of 73 |
| [5138](reading_5138.md) | 12 August 1895 | E. T. Nichols, for Jacob Schiff | 65 | 65 | 64 | 1 of 65 |
| [5139](reading_5139.md) | 12 August 1895 | E. T. Nichols | 9 | 8 | 8 | 1 of 9 |
| [5143a](reading_5143a.md) | 14 August 1895 | E. T. Nichols, for Jacob Schiff | 18 | 18 | 18 | 0 of 18 |
| [5143b](reading_5143b.md) | 14 August 1895 | E. T. Nichols, for Jacob Schiff | 15 | 15 | 15 | 0 of 15 |
| [5149](reading_5149.md) | 28 August 1895 | E. T. Nichols, for Jacob Schiff | 13 | 13 | 13 | 0 of 13 |
| [5331](reading_5331.md) | 1 February 1897 | Hill, from F. E. Ward | 13 | 13 | 13 | 0 of 13 |
| **Total** | | | **426** | **424** | **413** | **7 of 422** |

**Code words read** is the count of the independent check described under [How to check](#how-to-check): code words with
a value that gives sense, names spelled by sound included. **From the image and the book alone** leaves out every word
that needed anything more: a name spelled by sound, a misspelled form, a doubtful sign. **Holes** is the strict count
used in [profile.json](profile.json), by whole words: the four names spelled by sound that no paper of the time
confirms, one doubtful sign and two words left open. Three texts of fewer than 40 cipher words are over 5% on that
count and rest on the floor of two holes for short texts: 6026 (2 of 16), 5135b (2 of 27) and 5139 (1 of 9).

## How the cipher works

Slater’s *Telegraphic Code* is a numbered list of 25,000 words. To encipher, take the number of the plain word, add a
secret number, and send the word that stands there. To decipher, subtract it. With Nichols, Schiff, Stephen and his
own office Hill’s number was 200.

Take the opening of Ward’s telegram of 1 February 1897 (5331), *Obviously parsley people advise*:

| Sent | Its number | Less 200 | Plain word |
|---|---:|---:|---|
| Obviously | 15396 | 15196 | Northern |
| parsley | 16006 | 15806 | Pacific |
| people, advise | | | sent in clear |

Ward’s own draft of that telegram (5331, p. 2) shows the arithmetic: 23978 + 200 = 24178, which turns *you* into *Jane*.

Four habits need knowing.

- Only the telling words are coded. Clear words stand between them, and a word such as *George* (work), *Thursday*
  (telegraphed) or *before* (banker) can look clear and be code.
- An s or es is added to the code word and carried over: *pomegranates* is *plan* + s.
- Past 25,000 the count starts again: *abdomen*, number 32, is 24832, *Berlin*.
- A name that is not in the book is spelled by sound: *azure claw sport* gives at + chit + son, *Atchison*.

[KEY.md](KEY.md) lists the book entries this folder had to add, and the glosses of the time that confirm the setting.

## What was happening

### The people

- **Edward T. Nichols** was secretary of the Great Northern at its New York office, 27–29 Pine Street
  ([letterhead of 1896, MNHS 5199](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00698/pdf/5199.pdf)).
  Messages “for Jacob” or “for Schiff” went through him to **Jacob Schiff**, the New York banker.
- **“Estevan”** is George Stephen, Lord Mount Stephen, in London, Hill’s partner since the 1870s and his seller of
  bonds ([hill1893](../hill1893/NOTES.md)).
- **“Barclays”** is Edward D. Adams, American representative of the Deutsche Bank
  ([Pyle, vol. 2, pp. 11–13](https://archive.org/details/lifeofjamesjhill02pyleuoft)). The book makes the name *Adam* + s.
  **Siemens** is Georg Siemens of that bank, who approved the London agreement (Pyle, pp. 14–16).
- **Coster** is Charles H. Coster, who wrote to Hill for J. P. Morgan
  ([MNHS inventory, 5002 and 5015](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00698_pdf.html)).
- **F. E. Ward** was secretary to the president, in St Paul (5199).
- **Colonel Clough** is William P. Clough of the Great Northern, who wrote Hill’s legal letters in the same months (5167).

### The strike of April 1894 (6034, 6037, 6040)

These three drafts carry no date. The archive has pencilled “[1893?]” on them, and “[1891?]” on the second sheet of
6037. **We place them in April 1894. That is an inference from what they say; no dated copy has been found.**

The American Railway Union struck the Great Northern in the spring of 1894. Hill wrote afterwards that the order to
strike came “on three hours’ notice” (Pyle, vol. 2, p. 79). The *Commercial & Financial Chronicle* of
[21 April 1894, p. 654](https://fraser.stlouisfed.org/files/docs/publications/cfc/cfc_18940421.pdf) reports claims that
the line was tied up from St. Paul to the Pacific, and that on the Wednesday of that week, 18 April, Judge Sanborn of
the United States court had granted an injunction against the strikers. The issue of
[28 April](https://fraser.stlouisfed.org/files/docs/publications/cfc/cfc_18940428.pdf) says trains were running again,
and that of [5 May](https://fraser.stlouisfed.org/files/docs/publications/cfc/cfc_18940505.pdf) that a committee of
business men had settled the strike after about three weeks, with bridges burned in Montana and North Dakota.

6034 says that conductors and engineers will work if protected from interference, “having injunction restraining
interference issued by United States Court”. That fits a day on or soon after 18 April 1894. 6037 speaks of “strike
action”, a line tied up in Montana and Washington, and a “conflict between rival labour organizations”, with the heads
of the old unions against the strike. That fits the same weeks. 6040 has no word about a strike. It is placed beside
them only because it offers the same Montana Central bonds to the same man, so its date is the weakest of the three.
A letter of Hill to Nichols of 23 April 1894 in the railway’s strike file, cited in the
[notes to *Railroaded*](https://web.stanford.edu/group/spatialhistory/railroaded/footnotes/section/chapter-10-strike_page=15.html),
might settle it.

### A president for the Atchison (6026)

The draft is on the back of a printed notice dated 14 August 189[3], so it is later than that. It offers “Thomas
Baring” a president for the Atchison road “in its present condition”. The Atchison, Topeka & Santa Fe went into
receivership at the end of December 1893. Baring, Magoun & Co. sat on a New York committee of its bondholders, and
E. P. Ripley was elected president on 25 November 1895
([Daggett, *Railroad Reorganization*, ch. VI](https://www.gutenberg.org/ebooks/55397)). We take *present condition* to
mean the receivership and the date to lie between those two events. Both are guesses, and so is the link between
Thomas Baring and that firm. The archive’s own date is “[1893?]”.

### The fight for the Northern Pacific, July and August 1895

The Northern Pacific was bankrupt. By the London agreement of 10 May 1895 the Great Northern was to guarantee its new
bonds and receive half its stock (text in Pyle, vol. 2, pp. 14–16). Opponents called that the consolidation of two
competing lines, which Minnesota law forbade. The telegrams follow the next seven weeks.

- 9–12 July: Hill calls the newspaper reports “rubbish” (5126, 5127), tells Schiff what Montana’s new statutes allow
  (5128), and complains that Adams professes to want the agreement while “quietly publishing communications intent of
  breaking our plan” (5130).
- 9 August: Hill passes on what Stephen says Adams has cabled to Siemens: the agreement is “now impracticable” and would
  be resisted in court and by “special legislation” (5135b). The same day he is ready to “take all the risk” if the
  charter can be read to allow the guarantee (5135c).
- 12–14 August: Hill’s answer is a lawsuit. A case “of non resident would be brought in United States Court before judge
  having jurisdiction over both properties, practically settling all question for future” (5138). His counsel think a
  federal circuit judge’s decision would be stronger than a State court’s (5143a).
- 28 August: “injunction suit being argued today” (5149).

A stockholder named Thomas W. Pearsall did sue. The federal circuit court refused him an injunction on
[14 September 1895](https://law.resource.org/pub/us/case/reporter/F/0073/0073.f1.0933.pdf), and the Supreme Court
reversed that on 30 March 1896
([161 U.S. 646](https://www.law.cornell.edu/supremecourt/text/161/646)), which ended the plan. That 5138 and 5149 speak
of this suit is our inference from the dates and the matter. The telegrams to Hill’s lawyer in New York about the
appeal are in [hill1893b](../hill1893b/NOTES.md).

In 5135c “plans were to keep possession for three or four years and wear out bond holders” is easy to misread as Hill’s
own plan. The telegram does not say whose plans. The words follow on the “old hanger on and others who are making money
out of present situation”, and we take the plans to be theirs.

### Washington State, February 1897 (5331)

Ward tells Hill in New York that the Northern Pacific people call political matters in Washington State “very serious”.
We have not found which matters. A third sheet in the file is in shorthand and begins “N P”. It is probably the clear
text and has not been transcribed.

## Transcription doubts

- gem (6037, p. 2) - read: gem. Checked: image, decode; the word starts with g and e and ends in three short strokes. Of the forms the image allows, *gem*, *genus* and *genius* are in the book and give *fully*, *furthered* and *furiousness*. Only *fully occupied* makes sense. Counted as a hole in the profile.
- resulted (6037, p. 1) - read: resulted, in clear. Checked: image, decode, transcription; a first transcription had *exulted*. As code it would give *reprehensibly*.
- tracked (6037, p. 2) - read: tracked. Checked: image, decode; it looks like *trached*, but this hand’s k resembles its h, and only *tracked* is in the book. It gives *think*.
- nurseds (5126, line 1) - read: nurseds. Checked: image, decode, transcription; the independent transcription had *purseds*, which is not in the book. *Nursed* + s gives *newspapers*.
- newly (5127, line 2) - read: newly. Checked: image, decode, transcription; a first transcription had *nearly*. The gap is one letter wide. *Newly* gives *my*.
- descend (5135c, p. 2) - read: descend. Checked: image, decode, transcription; the independent transcription had *ascend*. There are seven letter spaces. *Descend* gives *delegation*.
- marlstone (5138, line 4) - read: marlstone. Checked: image, decode, transcription; *rl* is visible, and *millstone* is not in the book. It gives *made*.
- large (5139, last line) - read: large. Checked: image, decode, transcription; as code it gives *kneeling*, and as a clear word it makes no sense. *Liable*, one word away in look, would give *law*, but the sheet has *large*. Left as a hole.
- betide (5135b, line 4) - read: betide. Checked: image, decode, transcription; it gives *bee*, before the clear word *ten*. Left as a hole.
- latitude (5135a, line 2) - read: latitude. Checked: image, decode; it gives *knowledge* where the sentence needs *known*, the next entry in the book. Probably the clerk’s slip.

## Remaining gaps

- 5135b, *betide ten* and *Cromwell* - blocker: needs-physical-access. The passage quotes a cable from Adams to Siemens. The cable itself, or the decoded copy of Stephen’s message that the [MNHS calendar card JJHS02503](https://storage.googleapis.com/mnhs-finding-aids-public/library/findaids/00729/pdf/jj_hill/stephen_and_smith_calendar/JJHS02503.pdf) may index, would give the names. Neither is online.
- 5139, *large* - blocker: needs-physical-access. The telegram as received by Nichols would show whether the office copy has a slip.
- 6026, *Atchison* and *Clough*; 5138, *Coster* - blocker: needs-physical-access. The syllables are certain and the names all but certain. A decoded copy in New York would confirm them.
- 6037, *gem* - blocker: illegible. The pencil is unclear at this word. The cable as received in London would show it.

Open questions that are not gaps in the text: the dates of 6026, 6034, 6037 and 6040, and the shorthand sheet of 5331.

## Escalation

- [x] siblings: values compared with hill1893 and hill1895, and with the glosses of the time on 5146, 5155 and 5158.
- [x] clear-pages: every sheet of the fourteen files looked at. Only 5331 has a second version, in shorthand.
- [x] known-keys: Slater at +200, and all 25,000 settings tried on each text ([setting_scan.tsv](setting_scan.tsv)).
- [x] print: see [PRIOR_ART.md](PRIOR_ART.md).
- [x] key-rebuild: every value the index lacked looked up on the printed page ([KEY.md](KEY.md)).
- [x] retry: the doubtful words above taken again from the enlarged images after decoding.

## How to check

```
python3 targets/hill1894/replay.py
python3 docs/_replay.py hill1894 --check
python3 targets/hill1894/setting_scan.py hill1894 hill1893b
```

The first rebuilds the key table from the book index, decodes every text, compares every clear word of the readings with
the transcriptions and recounts. The third tries every setting on each telegram.

**What the setting rests on.** 6026, 6034, 6037, 6040 and 5331 were first tried with no published setting: a scan of all
25,000 put 200 first for each. The agent that read the 1895 telegrams already knew the setting. In the scan given here
200 comes first for every text but 5127, where it is a close second. 5128 and 5149
do no better than the best of their random controls. The setting of 5127 and 5128 therefore rests on the other telegrams to the same man in the
same weeks.

**The independent check.** A second AI agent, which had not made the readings, transcribed the telegrams from the images
before opening ours, decoded them with its own program, and compared. Its corrections are in the texts. For 5127, 5128
and 5149 this was not blind, because it had seen our text earlier that day. Which clear-looking words are code
(*George*, *before*, *off*, *Thursday*, *worth*, *high*, *America*, *Barclays*) was settled together after the
comparison. No person has checked the readings.

## Credits and AI use

Andrew Beling, with AI agents. Claude Opus 5.6 transcribed the images, decoded, searched and wrote these notes, and a
separate Claude Opus 5.6 agent made the independent check. The code book and settings are Daniel Bourdeau’s
identification. The word index is Brice Dudout’s, with three entries added by Craig Vander Galien. The papers belong to
the Minnesota Historical Society, which publishes the images; they are linked, not copied ([SOURCES.md](SOURCES.md)).

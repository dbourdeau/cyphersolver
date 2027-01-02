# TRUD radiogram no. 39, 8 NQ to OVU, 1 July 1920 (lead 8969)

Status: read in part (15 of 26 words, strict count). Class set by the contributor; no reading_review yet.

A Soviet field radiogram taken by a Polish station. It reads with the TRUD table already published in [trud1920](../trud1920/NOTES.md). That table was read off the Polish Cipher Bureau's pencil gloss on 6986, corrected and extended under Craig Vander Galien's direction (PR #1979 and later additions). Nothing in the table is changed here. The new part is the transcription, the match, the word cutting and the reading.

Contributed by Brice Dudout with Claude Opus 5.6, 22 December 2026. **No person has checked the transcription or the Russian.**

## Source

CAW-WBH, Division II NDWP, I.301.8.667, part 1, PDF pp. [105](https://web.archive.org/web/20200704002911id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_667_1.pdf#page=105) and 106 (ff. 103-104). Two ink sheets; "8nq" to "Ovu", received 1/VII at 12 h 32, no. 39, 72 groups. The year comes from the neighbouring traffic and from *два ноль года* in the text. One group, 52100 on p. 105, is struck out and rewritten; it is transcribed once. The images are not reproduced.

6957 in trud1920 goes the other way on the same link on 30 June, OVU to 8 NQ, at shift 99. No. 39 is at shift 0.

## Reading

[Russian](reading.md) · [English](translation.md) · [word by word](units.tsv) · [literal decode](decryption.txt)

The 7th Division's chief of staff and commissar, at Ushomir, ask whether a brigade is to be moved to Zhitomir for re-forming.

**Count.** The 317 figures after *tretij* make 26 units, all figures used. 15 decode exactly with the published table (57.7%). The other 11 count as holes: six with one figure pair corrected, two that need 77 = ж, the short *одн*, the lone *а* before the date, and one unread figure. By sense 24 of the 26 are clear, but that is not the figure claimed.

77 = ж is not in the published table, which has 77 = с. The trud1920 notes mention it from a revision of 6986. *Укажите* and *Житомир* both call for it here. We do not add it to the table.

`python3 targets/trud1920no39/replay.py` repeats the decode and the count.

## Test

The protocol ([work/PREREG.md](work/PREREG.md), in French) was written and hashed before the image was opened; the transcription and the cutting rule were hashed before the run. **The hashes stayed on this machine**, so this is not a public freeze in the sense of issue #1023.

| | trigram gain, bits |
|---|---:|
| published table, best shift (0) | 25.7 |
| next shift (17) | 2.5 |
| best of 2,000 shuffled tables, each at its best shift | 14.1 |

The preset conditions were p <= 0.005 and a lead of at least 10 bits over the next shift. Both were met, in one run ([work/RESULTAT.txt](work/RESULTAT.txt), repeated by work/measure.py). The rule that a single zero closes a word was found afterwards, from the decode; it is not part of the test.

## Prior work

- **DECODE**, 22 December 2026: keyword searches "I.301.8.667" and "TRUD" return no record. DECODE's holdings are mostly early modern, so this says little.
- **Cryptiana**, 22 December 2026: unsolved.htm and GL.htm downloaded and searched for "TRUD", "I.301.8" and "Uszomir": no match.
- **HCPortal register**, 22 December 2026 (2,184 entries): no entry for TRUD. Two entries name other I.301.8 radiograms.
- **leads.json**, 22 December 2026: lead 8969, no verdict. Its vetting note leaves two questions open: the printed edition and the Bureau's translation files. No pull request reads it; #2870 is the vetting.
- **Printed Polish editions, not consulted**, 22 December 2026. *Bitwa o Ukrainę*, part 3/1 (15 June to 7 July 1920), covers the date. No accessible full text was found: archive.org has no copy, one web search found none, and the Google Books search service refused our queries (daily quota used up). Nowik (2004) was not searched for this telegram for the same reason. trud1920 records the same obstacle for part 3/1.

The Cipher Bureau knew TRUD in July 1920, so it may well have read this telegram, and a Polish translation may be in print. **No first reading is claimed.**

## Transcription doubts

One pass at 1,900 pixels on the long side, then the doubtful groups again on an enlarged crop. No second reader.

- 38578 (p. 105, line 6) - read: 38578; the second figure is overwritten, and p. 106 has 33578 for the same word (*два*); kept as written; checked: image, decode
- 137517 and 255781 (p. 105, lines 3 and 5) - read: six figures each, as written; both decode without a break; checked: image, decode
- 26334, 33330 and 74756 (p. 105, lines 3-5), 14995 and 70000 (p. 106, lines 1-2) - read: as written and clear on the image; the sense calls for one other pair in each, so the slips are the operator's or the cipher clerk's; checked: image, decode
- 55080 (p. 106, line 2) - read: 8 between two zeros; no value; checked: image, decode

## Remaining gaps

- The single 8 after *Ушомир* and the lone *а* before the date - blocker: too-short; one sign each.
- The six corrected words - blocker: no-key-material; a second reception would settle them, and none was found in the lead.
- The printed Polish text - blocker: needs-physical-access; *Bitwa o Ukrainę*, part 3/1.

## Escalation

- [x] siblings - 6957 on the same link and day gives the table; no second copy of no. 39 is recorded in the lead or in trud1920
- [x] clear-pages - heading and close transcribed; the date in the text agrees with the reception form
- [x] known-keys - trud1920's table at every shift; shift 0
- [x] print - searched online only; part 3/1 not consulted (see Prior work)
- [x] key-rebuild - n/a: the published table is used unchanged
- [x] retry - each failed word re-read on the scan's figures; corrections are listed in units.tsv, none applied to the transcription

Prepared with Claude agents, for Brice Dudout.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.667/1, p. 105, 1 July 1920](https://www.ww1ciphers.com/m/15235). 74% of the words of his text stand without brackets. Our own key on our own transcription gives 46% letter for letter. State kept: no higher state by our count.

# The States General to Jacob Hop at Berlin, 28 November 1687

A secret resolution, in Dutch, with 410 numbers. Nationaal Archief, The Hague, 1.01.02 (Staten-Generaal): the draft is inv. 4026, scans 168-169; the register copy is inv. 4592, scan 184.

**Already known in clear; no solution is claimed. The key was tested on a held-out part (94 of 94 letters), but the test was not blind.** The clear text stands beside the numbers of the draft, on scan 169, right page. This folder adds the key, taken from that text, and the transcription.

Hop, envoy extraordinary to the Elector of Brandenburg, is told to steer matters at that court, as well and as secretly as he can, so that the treaty on the Danish disputes is negotiated at Hamburg under the Elector's mediation. He is to report through the Griffier.

The same key, unchanged, also reads a ciphered passage in a letter from Hop to Gaspar Fagel, Berlin, 10 September 1687 (20 of 21 words sure). A twin letter of the same day, in print since 1866, has the same sentence in clear: see "The letter to Fagel" below.

## System

- Numbers 25 to 96 are letters, 24 letters with three numbers each. A number from 1 to 24 is an indicator and holds until the next one.
- 25-48 are four groups of six numbers. Each group holds one column of the alphabet: A *a e i n r w*, D *d h m q u z*, C *c g l p t y*, B *b f k o s x* (i = j, u = v).
- The indicator sets two things: which group comes first (always in the round A D C B) and how far the letters are turned inside each group. Four starts and six turns make 24 settings.
- Groups that have passed the end of the round are turned one place more than the others. `key.tsv` has the full table.
- 49-96 repeat the same places in a fixed order that does not depend on the indicator (`homophones.tsv`). The remainder on division by 6 is kept except by 55 and 56.
- No code numbers and no nulls.

Example, indicator 17: 32 34 37 68 = *ende*; 44 74 45 31 29 47 = *gelast*.

This is not the key of `hop1692`, where an indicator only shifts the plain alphabet. That key was tried here and fails.

## Test

The rule was taken from the part before the second 17. The rest, 94 letters from there to the end, was held out. Protocol, copies and key were hashed locally before the measure; there is no public registration. All of it is in `verification/test-frozen/`; run `PYTHONPATH=scripts python3 scripts/measure.py` there.

| | letters in order as in the clear |
|---|---|
| frozen key | 94 of 94 |
| best of 1,000 shuffled keys | 38 of 94 (median 26) |

**The test was not blind.** Before the protocol was written, the agent had seen by eye that the last words, *gedaen ende geeffectueert*, came out with letter values from the first part.

A second check was not planned. The clear has only "Cheurf. Dt. van Brandenb.", so 39 numbers could not be matched with it and were left out when the key was made. The key gives *cheurf-urstelyce deurlkuchtigheit van brandenburgh* there.

## Count

`verification/check_key.py`: 72 words, 383 letters, 27 indicators.

- 71 words come out as Dutch words with no correction. One has a slip of the clerk: *deurlkuchtigheit*, a k too many.
- 61 words are the same, letter for letter, as in the clear. The other eleven: three abbreviations and three *en~* written out, *de* twice where the clear has nothing, and the spellings *wysse*, *maniere* and *hof*.

## The two copies

They agree on every number that both have, but one. In *griffier* the draft has 57 (f), the register copy 51 (h). The numbers of the draft stop at *wat*; the last 37 numbers are only in the register copy. In the draft some groups are struck and written again; the final state is transcribed.

## The letter to Fagel, 10 September 1687: same key

NL-HaNA 3.01.18 inv. 272, scans 37-42: Hop to Gaspar Fagel, Berlin, 31 August / 10 September 1687, on his audience with the Elector of Brandenburg. Only scan 39 has cipher: 119 numbers in three passages. Files in `1687-09-10_fagel/`.

The key above, unchanged, reads it. The Elector says that very many princes of the Empire are Catholic, some without religion, "hinting thereby at the dukes of Brunswick-Lüneburg", and others lukewarm, "such as the House of Saxony"; so he feels all the more bound to stand by the States. 20 of the 21 cipher words are sure, one probable.

| mean log-probability per letter, 103 letters | |
|---|---|
| key of the resolution, unchanged | **-2.471** |
| best of 1,000 shuffled alphabets | -3.250 |
| best of 1,000 shuffled indicators | -3.046 |

This test was blind: nothing had been decoded when the rule was written and hashed. Two agents copied the numbers independently: 119 of 119 the same.

Indicator 9, not used in the resolution, occurs here on five letters. Of the three settings left free, only B turned 4 gives words (*de hee*-ren hertogen). It is kept in `1687-09-10_fagel/indicator_9.tsv`, not in `key.tsv`.

**Correction, 28 December 2026: the same sentence is in print since 1866.** Hop wrote to the Prince of Orange on the same day, 10 September 1687, about the same audience. That letter is printed in *Urkunden und Actenstücke zur Geschichte des Kurfürsten Friedrich Wilhelm von Brandenburg*, vol. 3 (Berlin 1866), pp. 784-786; the sentence is on [p. 785](https://archive.org/details/urkundenundacten03berluoft/page/785). A historian pointed us to it. We had not searched this edition, and said here that we knew no clear text.

| Cipher, letter to Fagel | Print, letter to the Prince |
|---|---|
| *eenige sonder religie, inuerende daermede de heeren hertogen van Brunswyck Lunenburgh* | eenige sonder Religie, innuerende daer mede de heeren Hertogen van Brunswyck-Lunenborch |
| *als het huys van Saxen* | als het huys van Saxen |
| *oock daerom te meer* | oock daerom te meer |

- All 21 words agree. The spelling differs in *inuerende/innuerende*, *daermede/daer mede* and *Lunenburgh/Lunenborch*.
- *inuerende* is therefore *innuerende* ("hinting") with one n left out; *infererende* falls away.
- *de heeren* confirms the setting chosen for indicator 9 (below), which rested on five letters.
- The print is a sister letter, not a decipherment of this page. It does not say which words, if any, were in cipher in the Prince's copy. We made the key and the reading without it. The count stays at 20 of 21 as reviewed.

Searched before that, without finding a clear text: opened by eye, most of them at small size: all 240 scans of inv. 272 and all 123 scans of inv. 273 (January to April 1688); none found, and no other ciphered passage seen, so no further example of indicators 1, 2 or 9. A stray number inside a line could have been missed. Not searched: Hop's own papers, his letters to the States General. DECODE, public list, titles read for "1687" (15 records: Florence, Vienna, Brussels): none of Hop or of this archive. Two web searches gave nothing. Of printed letters of Fagel or Hop from 1687, only the volume above has been looked at.

## What is inferred

- 1, 2 and 9 do not occur in the resolution (9 occurs in the letter to Fagel, above). Three settings are left over (start B with turn 2 or 4, start A with turn 1); which belongs to which is not known.
- 22 is known from few letters (ten numbers in all).
- The places of 69, 80 and 81 follow by elimination, 80 and 81 also by the remainder on division by 6.

## Transcription

- Numbers: one agent, from both copies, knowing the clear text. A second agent copied the register copy (inv. 4592) blind, from the images alone: 410 of 410 numbers the same (`verification/second_transcription_4592.txt`; four marked doubtful). The draft has had one reading.
- Clear text: two agents. The second saw only that page (`clear_text.txt`). It had *maeniere* and *saecke*, with a doubt, where the first had *manieren* and *saecken*. The numbers support the second reader on both endings.
- No person has checked any of this.

## Prior art, 23 December 2026

- This repository, its open pull requests and its issues: nothing on this resolution. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl` and `research/nationaal_archief/` have no line for inv. 4026 or 4592 of 1.01.02 (the lines with these numbers belong to 2.09.47).
- N. J. den Tex, *Jacob Hop* (Amsterdam 1861), chapter 2, tells how Hamburg was chosen for the final treaty with Denmark. In the machine text we found neither this resolution nor a mention of its cipher.
- DECODE, public list: "4592" and "4026" give only the records with those ID numbers, on other pieces; "Jacob Hop" gave nothing when `hop1692` was made. A search for "Brandenburg" showed no text: inconclusive.
- The HCPortal AI register was searched at the review of #3393: no record of Hop.
- **Not searched:** Cryptiana, printed resolutions of the States General.

## Remaining gaps

- Indicators 1 and 2 occur in neither text, and 9 is set from five letters only - blocker: no-key-material; another text in this key is needed (see the lead below).

## Leads

- NL-HaNA 3.01.18 inv. 272-273, letters of Hop to Gaspar Fagel (`na_hits.jsonl`, line 4074, a raw hit never made a lead): one ciphered passage read, see "The letter to Fagel" above. The rest of inv. 272 and all of inv. 273 were looked through at small size: no other ciphered passage seen.

## Images

Seen at full size on the archive's site: no exclusion in robots.txt, and its general terms (article 4) encourage reuse. No image is in this folder.

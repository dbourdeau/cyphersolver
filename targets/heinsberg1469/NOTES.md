# heinsberg1469: two cipher letters of the lordship of Heinsberg, 1469 (catalogue 1618, archive request ar-776)

Status: **read in part**. Key recovered and tested; both letters read as sentences, but on the strict count (sure words
only) letter 1 is 86.8 % read (473 of 545 words) and letter 2 86.4 % (76 of 88), together 86.7 % (549 of 633), under the
95 % read bar (strict_count.md). After the blind sign check of 26 Dec 2026 by model readers the count is 94.7 % (516 of 545)
and 94.3 % (83 of 88), together 94.6 % (599 of 633), also under the bar (blind_sign_check.md). The read share stays at
0.867 until a person has answered the sheet blind.

**Source.** Landesarchiv NRW, Abteilung Rheinland (Duisburg), AA 0582 Herrschaft Heinsberg, Akten, B 2, fol. 120r-v
(letter 1) and fol. 121r-v (letter 2). The archivist's summary on fol. 109r ("Heinsberg 1469") ends with "Zwei
chiffrirte Schreiben an Johann". Both letters are addressed on the back in clear: "Unsern lieben getruwen Johanne von
Russeb[ruch]" (fol. 120v), so they are letters *to* Johann von Russebruch, the lord's officer, not to Count Johann.

**Spelling of the name (provisional).** The clear address on fol. 112v of the same file (to Russebruch and Johan Hucking)
ends in *-bruch* (final h with its descender); on fol. 120v the end is cramped and fits *-ruch* as well as *-ruck*. We
write *Russebruch*, the spelling of the source as we read it; *Russebruck* is the form of the online finding aid, which
also calls a Johann van Russebruck the lord's secretary about 1466. This was read on the photographs by an AI agent, not
by a palaeographer: provisional until a person checks it.

**Sender.** The "we/us" style and the address fit Count Johann III of Nassau-Saarbrücken (1423-1472; Johann II in the
older numbering of the ADB), lord of Heinsberg through his marriage to Johanna of Loon-Heinsberg, as sender (probable:
the cipher does not name him). The Saarland numbering (Johann III) was pointed out to us by Prof. Joachim Conrad
(Historischer Verein für die Saargegend).

**Photographs** by Elke Schwedmann (WGfF, Bezirksgruppe Ruhr), taken for this project in the reading room of the
Landesarchiv NRW in Duisburg on 16-17 Nov 2026, with thanks to the Landesarchiv NRW. They are held privately for study and
are not reproduced here; only text transcriptions are. Conditions: the Landesarchiv NRW has attached no written
conditions to these photographs for us (they are a reader's own photographs, taken under the reading-room rules, which
we have not seen in writing), and we have no statement on whether processing them with AI models is covered. On 1 Dec
2026 we asked the Landesarchiv for permission to reproduce fol. 120-121 in a journal article; the answer is pending. The
question of AI processing will be put to it as well, and both answers recorded here.

**System.** Simple substitution of invented signs, word division kept; 15th-century German (Early New High German)
chancery language with Rhine-Franconian features (daz, zu, zit, uf, uch). Key: key.tsv. In the reading one sign value
gives d and b (the frozen key keeps two signs, L = d and I = b, which the two transcriptions do not always separate), one
h and ch, one u and v.

**Method.** Two blind transcriptions by two independent AI agents (transcription_*_passA/B.txt; codes mapped in key.tsv,
SIGNS.md). Preregistration frozen by SHA-256 before any key search (heldout/PREREG.md): letter 1 for training, letter 2
held out. The key came from letter 1 by frequent words (und, uns, die, daz, du, wir) and was frozen with the lexicon and
the measure script (heldout/KEY.sha256). One measure on letter 2: lexical coverage 0.580 / 0.548 (passes A / B)
against at most 0.073 for 200 permuted keys: preregistered verdict PARTIAL (threshold 0.85 not reached; the lexicon,
letter-1 words plus a hand list, misses the new words of letter 2, whose decryption reads throughout). heldout/
keeps the files as frozen (the scripts expect the original file names TRANSCRIPTION-A/B.txt).

**Protocol deviation (declared 1 Dec 2026).** heldout/PREREG.md § 3 set a precondition for the measure: the decoded
letter 1 had to read as Rhineland German (Ripuarian / Lower Rhine) over at least three consecutive lines, "else no
measure". It does not: it reads as chancery German (daz, zu, zit, where Ripuarian would write dat, zo). The precondition
was not met, so by the protocol the measure should not have been run. It was run anyway; its result (PARTIAL) stands
only with this deviation. Neither the PREREG, nor MEASURE.txt, nor the first version of these notes said so. The hand
list of the lexicon also assumed Ripuarian forms, one more reason for the low coverage on letter 2. The frozen files
are left unchanged.

**Reading.** reading_120.md (545 words) and reading_121.md (88 words); translations in translation_120.md and
translation_121.md. Strict count (strict_count.md): a word is sure only if both passes give it with the frozen key.
Letter 1: 473 sure (86.8 %), 67 probable, 2 restored, 3 unresolved. Letter 2: 76 sure (86.4 %), 11 probable, 0 restored,
1 unresolved. Both letters: 549 / 633 = 0.867 (`fraction_read`). The first proposal counted as sure the words where d or
b was chosen by sense against the frozen key (32 in letter 1, 5 in letter 2) and words with one corrected stroke:
533/545 (97.8 %) and 85/88 (96.6 %). The earlier 546 for letter 1 counted "ver- / mutes" as two words; the 552 counted
in review were 545 plus the seven words of a heading line, now moved out of the reading. Correction of 1 Dec 2026:
fol. 120v l. 2 "wusten" (both passes) is read [?musten] (w and m confused, as in r24); the earlier translation "so as to
know" was wrong.

**Content.** Letter 1: the lord's debt to Krumel (deferment of a month or six weeks, or repayment against the return of
the letters of debt with a sealed receipt; Electors' gulden struck before the letter's date, four gulden per hundred as
surcharge), new lenders' securities, a possible loan from Godart von Flodrop for a redemption (losunge), and the Vogt of
Roermond's money. Letter 2: Russebruch and Hucking the rent-master to be at Aachen on Friday evening or Saturday morning
with the money and letters; Krumel to come; the lord's envoy will be there; Heinsberg to be kept safe meanwhile.

## Transcription doubts
- d and b (signs L and I, throughout) - read: d or b by sense (geschriben, bliben, geben, haben, Heinsberg); checked: image, decode, transcription; the two passes separate the two vertical strokes inconsistently; the reviewer checked 12 places on the photographs (r02, r10, r16, r22, r24, r27, r36, v01, v02, letter 2 l. 2, 5, 9); open in general (37 words, strict_count.md).
- w and m (r24, v02) - read: m (muszen, [?musten]); checked: image, decode, transcription; pass B gives "wmuszen" in r24, both passes "wusten" in v02, where only "musten" makes sense; probable.
- last sign of Flodrop (v07) - read: [?Flodrop]; checked: image, decode, transcription; unreadable in both passes; the family name Flodorp occurs on fol. 115 of the same file; probable.
- blotted sign before "=" (letter 2 l. 1) - read: [?rent[m]eister]; checked: image, decode, transcription; pass A {del:?}; probable.
- end of the address on fol. 120v (in clear) - read: Russeb[ruch]; checked: image, decode (not cipher), transcription; cramped, -ruch or -ruck; fol. 112v writes Russebruch; provisional.

## Blind sign check (26 Dec 2026)
Two model readers named the disputed signs of the 69 moved words from single crops, without text or key; two more listed the signs of eight whole words. 50 words pass (43 in letter 1, 7 in letter 2) and 19 do not. Count before: 549 of 633 sure; after the model check: 599 of 633 (letter 1 516/545, letter 2 83/88). `fraction_read` stays 0.867: no person has answered the sheet. Result in blind_sign_check.md; criteria, answer key, answers and a script for the recount in blind_sign_check/.

## Remaining gaps
- Letter 1 r18, first word "3rude" - blocker: too-short; its first sign occurs only here, so the key cannot fix its value ("brude" or "frunde" both fit); retried with the frozen key on 1 Dec 2026.
- Letter 1 r18 "sen" and r35 "gedin"; letter 2 l. 9 "dame" - blocker: needs-physical-access; the frozen key decodes them, but the letters give no known word ("sin"/"den"? "gedinge"? a name or "dan me"?); the strokes need checking on the original, or by a palaeographer on the photographs, which are private and not in this repository.
- The 69 words moved from sure to probable on the strict count (37 on the d/b choice alone, 32 where the passes disagree or one stroke was corrected; strict_count.md) - blocker: not-attempted by a person; each reads by sense and none is a hole. Model readers did the blind shape test on 26 Dec 2026: 50 words pass, 19 do not (blind_sign_check.md). What is open is a person who answers the same crops blind, and for the 19 a palaeographer (blocker set at the integration of PR #777; decision by Daniel Bourdeau, 2 Dec 2026).

## Escalation
- [x] siblings: fol. 1-74 and 109-121 of the file photographed and opened; fol. 112v (clear address to Russebruch and Hucking) and fol. 115 (Wilhelm van Flodorp) used.
- [x] clear-pages: no decipherment on the leaves; the addresses on the backs are in clear; the archivist's summary on fol. 109r gives only "Zwei chiffrirte Schreiben an Johann".
- [n/a] known-keys: no other key of this sign alphabet is known (catalogue vetting of 3 Nov 2026: DECODE, Tomokiyo, Lasry); the key was recovered from letter 1 itself and decodes both letters in full.
- [x] print: catalogue vetting (3 Nov 2026) and repository search found no edition, regest or decipherment of the two letters; the regional journals remain to be searched.
- [x] key-rebuild: the substitution is complete from letter 1 (every sign has a value); the open question is the d/b strokes, a transcription question, not a key one.
- [x] retry: every unread and probable word retried with the frozen key and regraded on 1 Dec 2026 (strict_count.md); [?musten] corrected.

## Integration check (2 Dec 2026, PR #777)

By Claude (AI agent) for Daniel Bourdeau; decision by Daniel Bourdeau, 2 Dec 2026: merge now, with the d/b words as a recorded gap.

- `strict_count.md` checked against the class and the shares: letter 1 473/545 sure (86.8%), letter 2 76/88 (86.4%), together 549/633 (86.7%), `fraction_read` 0.867, read in part. Letter 1 has 545 words ("ver- / mutes" one word); the 552 of our review of 18 Nov included the seven-word heading line, now out of the reading. The 60 + 9 moved words were not recounted one by one here; the table lists each with both passes and the reason.
- Our two reading reviews of 18 Nov (535/546 and 85/88, entered by the contributor at our request) are restated in `profile.json` with the strict figures, grade A kept: the sentences still read; the change is in the count, not in the coherence. The transcription is not checked against the photographs, which are private.
- The 69 words moved to probable are a recorded gap, now `blocker: not-attempted` rather than `needs-physical-access`: the contributor holds the photographs, and a blind d/b shape plate (L against I) is the open route, a natural follow-up.
- Checked in NOTES: the declared deviation from PREREG section 3 (the decode reads as chancery German, not Ripuarian; the measure was run anyway), `[?musten]`, *Russebruch* from fol. 112v, `outcome.provenance` "contributed", the Landesarchiv NRW paragraph (permission to reproduce asked 1 Dec, answer pending; no image in the repository).
- Photographer credit (Elke Schwedmann, WGfF Bezirksgruppe Ruhr): entered in `outcome.credits` and `contributors.json` (PR #1279, 5 Dec 2026) after she agreed to be named as « Elke Schwedmann (WGfF, Bezirksgruppe Ruhr) ».
- Written up 2 Dec 2026 (`docs/heinsberg1469.html`; claims review owed). `validation.tsv` (reviewer's alignment of pass A with the readings) passes `docs/_validate.py` with the modern German model (the period model could not be fetched); catalogue 1618 removed.

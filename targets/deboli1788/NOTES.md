# Deboli → Stanisław August, St Petersburg cipher despatches, 1788 (Unsolved Catalogue 417)
Status: read in part, written up (4 Nov 2026). Contributor's status: read in part (Brice Dudout, 18 Nov 2026, recounted 3 Dec 2026; no. 038 of 13 May 1788, 324 of 483 words sure (0.671), 330 sure or probable (0.683), after the decrypt audit and sheet N; the key reads 0.862 of groups as sense on a held-out pair, a measure of the key, not of this despatch).

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
The key is Daniel Bourdeau's 1789 key (`targets/deboli1789/key_pass.tsv`), completed on 1788 pairs.

## The volume and its decipherments

AGAD Warszawa, Zbiór Popielów (zesp. 12) 428: 112 cipher despatches of Deboli to the King, 4 Jan - 26 Dec 1788
(letter list https://www.agad.gov.pl/inwentarze/ZbPop428.xml; scans http://agadd2.home.net.pl/metrykalia/12/album/428/).
The cabinet's Polish decipherments are the same-date texts in ZbPop 417 (list ZbPop417.xml), as `deboli1790` found for
the new-code despatches.

- **The older code is deciphered too.** The 4 Jan pair (428 k. 1 / 417 k. 17, "reçu le 15") and the 11 Jan pair (428 k. 5 /
  417 k. 20, "reçu le 22") align on their opening lines: `1332 1332` = "do do" at the only doubling ("do doniesienia"),
  `158` = "ni" in nic / doniesienia / nikim, `1970` = "Nie-" opening both letters, `803` + KMci (`1413a`, `1328 1015a`) and a
  homophone `277a` for the second "W" of WKMci on 11 Jan. So the despatches in the older code have their decipherment in
  ZbPop 417 as well (existing decipherment).
- **Pairing:** every despatch of 428 has a same-date text in 417 except nos. 038 and 039. No. 104 is 28 Nov (AGAD list
  typo "1788.11,28"); no. 059, dated "21 Juillet" on its verso, is 11 July by the order of the leaves (428 has no other
  11 July) and matches 417 k. 179.
- **The two codes alternate through the whole year**, not only until the spring: the older code (groups to about 2450;
  992, 893, 787, 1332 frequent) is still used on 25 July, at the opening of 8 Aug (switching to the new code at `4000`
  on k. 150r), and on 23 Sept 1788; the 1789-91 code is used on 13, 20, 30 May, 3 June, 29 Aug, 4 and 11 Nov.

## The despatches of 13 May 1788 (nos. 038 and 039): no clear text

ZbPop 417 jumps from 9 May (k. 113-116) to 16 May (k. 117). Both 038 (k. 74-75v) and 039 (k. 76-77v) are dated
"St Petersbourg ce 13 May 1788" and signed Deboli. The 3 June decipherment (417 k. 139) refers to this letter:
"słów Bezborodki do mnie wyrzeczonych, o których doniosłem WKMci w liście de 13. Maji".

- **038** (943 groups, 1789-91 code without a leading 4000) is transcribed in full and read in part here.
- **039** opens in another table (groups 2300-3409, framed by 9933, the French table also seen in Dec 1789) and ends with
  about 30 groups after 4000 in the Polish code. Not read. The 9 May 1788 despatch (428 k. 71-73) uses the same 9933
  table and has its French clear text (417 k. 113-114): a pair to start that table.

Content of 038 (gist secure, details not): a great dinner given "for that famous privateer lately taken into the service
here" (very probably John Paul Jones, who joined the Russian service in spring 1788); Stackelberg at table; Deboli voices
Polish unease at the King of Prussia's designs; the answer that the project of alliance will be prepared to be concluded
at the Diet, "which we shall try to turn into a Confederation", and the words "the essential thing is that we should be
able to come to your aid when it is needed; the rest of the arrangement will only be for security"; two impressions of
Deboli, the second coming from "the words underlined above, which I do not well understand" (underlined groups on k.75r);
an arrangement "with Ostermann" about Gdańsk.

## Key K4

`key_K4.tsv` = `targets/deboli1789/key_pass.tsv` unchanged + additions learned only on 1788 pairs (cipher despatch /
same-date decipherment): 12 values and 3 nulls (C02: e.g. 1085 Osterman, 1420 Stackelberg, 1980 Austr-, 2181 de Caché),
6 values attested at least twice (C03), 11 alternative values added automatically (C04: e.g. 637 list|ła, 360 ie|nie).
Each stage was frozen (SHA-256 in the key header) before its validation pair was opened. Learning pairs in `pairs/`
(20 May, 30 May, 3 June, 29 Aug, 4 Nov 1788).

## Measures (honest)

Validation on a pair never used for learning: 11 Nov 1788 (428 no. 099, k. 235r + 235v ll. 1-11, 341 groups; clear text
417 k. 276-277, 176 words), `validation/`. Measure written before computing: the cipher groups are aligned (dynamic
programming) on the cabinet's decipherment; a group is **read as sense** if it is a null, or if its value (or one of its
alternatives) equals the aligned stretch of clear text, up to two letters of ending or one letter of spelling.

| measure | K4 | 200 shuffled controls |
|---|---|---|
| groups read as sense (`scripts/sense.py`) | **0.862** | max 0.199, median 0.152 |
| exact words (`scripts/measure.py`) | 0.750 | max 0.131 |
| characters (`scripts/measure.py`) | 0.882 | max 0.289 |
| words within two letters of ending | 0.909 | - |

K3 gives 0.859 on the same pair, and 0.836 on 8 Aug 1788 (also held out). The score plateaus near 0.86 even on learning
pairs (0.83-0.84): part of the gap is the alignment itself, part is that the code writes stems and syllables and the
cabinet supplied endings from the sense. These figures measure the key on a held-out pair, not the share of 038 that is
read: the 96.6% of groups with a key value that `read.py` counts (911 of 943) overstates it, and the decrypt audit of
18 Nov 2026 (below) gives the share measured on the marked reading. Hence "read in part".

## Files

- `transcription/c038_1788-05-13.txt`: the 943 groups (0/8 loop ambiguities marked `^`).
- `reading/c038_1788-05-13.decoded.txt`: line by line, groups and values.
- `reading/c038_1788-05-13.txt`: Polish text in sentences, holes marked; `reading/c038_1788-05-13_en.md`: English.
- `key_K4.tsv`, `pairs/`, `validation/`, `scripts/` (`python3 scripts/sense.py key_K4.tsv validation/c099_1788-11-11_cipher.txt validation/p098_1788-11-11_clear.txt 200`).

Next step: a group-by-group human review of 038 (and of the held-out pair) to settle the alternatives and holes; the
French table of 039 from the 9 May 1788 pair.

## Scope: despatch 039 is not part of this entry

No. 039 (13 May 1788, k. 76-77v) opens in a different table (groups 2300-3409, framed by 9933, the French table also seen in
December 1789), so under the one-key-one-entry rule it belongs in its own entry, not here. The 9 May 1788 despatch
(428 k. 71-73) uses the same 9933 table and has its French clear text (417 k. 113-114): a pair to start that table.

## Pointers from Brice Dudout, 5 Nov 2026 (issue #286; not checked here)

- K4 is already in use in the "4000" pieces of 1787 (AGAD, Zbiór Popielów 3, e.g. pieces 14 and 38), so the key predates 1788.
- In 1787 Deboli's despatches use five systems (ZbPop 3): the old Polish code of ZbPop 444, tables 9933, 3865 and 12282, and the
  1789-91 code with leading 4000 in three pieces. System 3865 (1786-87) is the same as system "2084" (1783-85), an alphabetical
  one-part code (100 "à" ... 2300 "ser", 3401 "s" ... 3791 "za"); no validated key yet.
- The King's cabinet kept Deboli's despatches in clear in AGAD, Archiwum Królestwa Polskiego (zesp. 11) 262-269 (1779-1789),
  which can serve as clear texts for these systems (catalogue 413-416 notes, PR #283).

## Remaining gaps

- 13 May 1788 no. 038: 32 groups without a value in K4, and 11 groups with unsettled alternatives (e.g. 637 list|ła, 360 ie|nie) - blocker: open-codes; each occurs too few times in the learning pairs and no context narrows them.
- 13 May 1788 no. 038: 12 lettered groups missing from K4 (1317a, 2083a, 695a, 1449c, 782a, 1160a, 1337b, 2082a, 94a, 789c, 1221b, 1300c), read as guesses and marked - blocker: open-codes.
- 13 May 1788 no. 038: the second digit of `1886^` at k.74v.10/8 and k.74v.27/2 (0 or 8) - blocker: illegible; a new check needs a clean "0" as reference.

## Escalation

- [x] siblings: every despatch of ZbPop 428 except nos. 038 and 039 has a same-date decipherment in ZbPop 417; five of them (20 May, 30 May, 3 June, 29 Aug, 4 Nov 1788) were used as learning pairs and 8 Aug and 11 Nov as held-out pairs
- [x] clear-pages: the cabinet's Polish decipherments in ZbPop 417 are the clear texts and were aligned for each pair; none exists for no. 038
- [x] known-keys: Bourdeau's 1789 key (`deboli1789/key_pass.tsv`, K3) was the starting point, and K4 beats it by a small margin (0.862 against 0.859 on 11 Nov 1788)
- [x] print: a web search on 4 Nov 2026 found no printed edition of the 1788 despatches; the Institute of History's *Korespondencja polityczna Stanisława Augusta* has Deboli volumes for 1781, 1782 and a 2015 volume of the king's correspondence with Deboli and Cieciszowski, none for 1788
- [x] key-rebuild: K4 = the 1789 key plus three frozen extension stages learned only on 1788 pairs (12 values and 3 nulls, 6 values attested at least twice, 11 automatic alternatives)
- [x] retry: no. 038 was decoded with the final K4 after the third stage; the 32 groups without a value stay open

## Decrypt audit and blind check (Brice Dudout, 18 Nov 2026)

Daniel Bourdeau's decrypt audit (`research/decrypt_audit/audit.py`, PR #710 at f8c51fa) found 86 of 426 compared words of
the reading departing from the key without a mark. Reproduced with the same script and sorted one by one:

| cause | words |
|---|---|
| a digit possibly misread in the transcription (tested below) | 9 |
| a lettered group (e.g. 1317a, 695a, 1449c) absent from `key_K4.tsv`, read with the plain group's value | 12 |
| a key value abbreviated, cut short, missing or doubtful (wkmc, minist, wz, konferen, wewnetrzna cut at 10 letters...) | 24 |
| the reader's choice: endings, letters or words supplied | 37 |
| alignment artefacts of the audit (chcąc, pisma, ia, tylko) | 4 |

The lettered groups are guesses: in the 1789 key, 339 of 373 lettered groups have a value different from their plain group.

**Blind check (sheet D, 18 Nov 2026).** Brice Dudout compared 10 doubtful digits and 2 known-answer controls on the AGAD images by
forced choice between sign shapes, without the expected answers. Controls 2/2. The sheet was built and scored by an AI agent
(it is not a human_check), and no selection rule was written and hashed before it, so it gets no `sign_check` record: it is
recorded here and in a solution step. Its hidden key (`sign_check/planche-D-key.json`, boxes and option mapping only, no image;
SHA-256 88ec198c…) and the exported answers (`sign_check/planche-D-answers.json`, SHA-256 f1c3ae85…) are committed byte for byte.
- 7 digits are written as transcribed (2065 at k.75r.28/5 and k.74r.10/7, 1048, 365, 1693, 2082, 1385): those departures
  are the reader's emendations, now marked.
- 1 transcription error: k.75v.08/6 is **2085** (cy), not 2065. Corrected in the transcription.
- 2 stay open: the second digit of `1086^` at k.74v.10/8 and k.74v.27/2 is a wide lying loop (∞), read by Brice Dudout as an
  elongated 8. The transcription now gives `1886^` with the doubt mark kept; 1886 = al (17 of 21 in the pairs) gives
  "uśmiechał się" and "Odpowiedział", which make sense, while 1086 = p does not. Both words stay **probable** (`{...}`).
- Fault of the sheet: the reference vignette for the "closed 0" was cut from `1001^` at k.74v.28/4, which is itself
  ambiguous, so the 0/8 question for those two groups was not fairly put. A new check needs a clean 0 as reference.
- The entry `2065 = baw` of `key_K4.tsv` is unchanged (one occurrence; no pair supports another value).

**Limits.** One reviewer; one faulty reference sample; the check confirms or corrects transcribed digits, and adds no sure
word to the reading.

**The reading after the audit.** Every departure that the audit finds is now marked in `reading/c038_1788-05-13.txt`:
letters supplied or changed by the reader in `[ ]` inside the word, key letters dropped by the reader as `{-x}`, the 12
lettered groups as guesses in `[ ]`. Only the 4 alignment artefacts are left unmarked; `audit.py` then finds 4 of 412
words departing. The decoding file follows the corrected transcription.

Count measured on our copy on 18 Nov 2026: 485 words, 322 sure, 6 probable (`{word}`, or followed by
`[?]`), 109 with supplied or dropped letters, 48 unread (`{group}`, `[...]`); for the count after sheet N, see below.
The read share counts sure words only; the key's held-out measure (0.862 of groups read as sense on
11 Nov 1788) stays in `outcome.validation`, as a measure of the key, not of this despatch.

**Possible effect on 1789.** If 1886 = al is right here, the two occurrences counted as "p" for 1886 in the 1789 pairs
(`key_K4.tsv`: 1886 al 17/21, p:2) need a look. The 1789 targets are not changed by this entry.

**Sign check, 23 Nov 2026 (sheet N).** A second forced-choice sheet, built to a rule written and hashed before any thumbnail
was cut (`sign_check/planche-N-rule.md`, SHA-256 007e5abf…0808b36). Brice Dudout answered 7 questions: 3 known-answer controls
(695 3rd digit = 5, 786 3rd digit = 6, 2154 4th digit = 4) and 4 targets, each a digit that is shaped between two readings;
the clean reference shapes were cut from groups whose digits are settled by the key. Controls 3/3. The four targets, by the
integration clause as written:
- k.74v.13/3 `1116` -> **`1110`** (0): 1110 = pro (49/52); the word is "proiekt", as in k.74v.29 (same run 1110 360 460 1426).
- k.75v.28/8 `1167` -> **`1117`** (1): 1117 = przy (102/106); "przystąpili".
- k.75v.30/5 `293` -> **`295`** (5): 295 = hetmana (3/8 in the pairs).
- k.74v.23/5 `2044` -> **`2004`** (0): 2004 = bedzie (31/75).
These four groups are marked `!` in the transcription (read at the sheet). Each word is now fully given by the key and
counted sure: proiekt, przystąpili (which absorbs the former `{1167}` and `stąpili`), hetmana, będzie. Count (the maintainer's
recount, PR #964, 25 Nov 2026): 483 words (two merged), **324 sure**, 6 probable, 108 with supplied or dropped letters, 44 unread,
and `Za{2169}`, which holds an unread group and is a hole (our first count had it sure: 325). Sure words before sheet N 321 of 485,
after 324 of 483: `outcome.fraction_read` and `read_share` are **0.671** (sure only); sure or probable 330 of 483 = 0.683.
The class stays **read in part**; the lying loop (1886^, 1001^) was not asked again (same homograph as on sheet D). One reviewer.
Sheet N has 4 target signs, under the minimum of 8 for an `outcome.sign_check` record, so it is recorded here and in a solution
step only. Rule, answers, results and the sheet's hidden key (`sign_check/planche-N-key.json`, boxes and option mapping only,
SHA-256 ecc98931…) are in `sign_check/`; no image is committed.

## Maintainer review, round 5 (3 Dec 2026, PR #964)

The six points of our 25 Nov review are answered: sheet D is out of `outcome.human_check` and, with no rule hashed
before it, recorded in NOTES and a step with its key and answers (hashes 88ec198c... and f1c3ae85... check); sheet N
(4 signs) is in NOTES and a step, its key committed (ecc98931... checks), no `sign_check_pending.json`; three dated
steps; `fraction_read` and `read_share` 0.671 on sure words; the reading header gives the recount. Recounted here:
483 words, 324 sure. Fixed here: the reading_review (grade B, recorded by the maintainer review; the earlier one kept
as an author note) and the dudout credit (both sheets, source PR #964). Open, as before, for Daniel: `1886^` written
while the check left it open, and three words counted sure from a 4-sign sheet. The page (`docs/deboli1788.html`) still
gives 0.862 and needs updating.

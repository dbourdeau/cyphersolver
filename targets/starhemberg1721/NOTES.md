# Starhemberg to Giuseppe Riva, 1720-1721: three letters in a letter-number cipher (Biblioteca Estense, Autografoteca Campori, Starhemberg; lead 1568)

Status: read in part, contributed. Most of the cipher was deciphered at the time between the lines; what is new is the
part that carries no gloss. No claim of a first reading (see Prior art). Since the maintainer review of 3 Dec 2026
(PR #1222, "Maintainer review of the second pass" below) the figures of record are counted in cipher words: 21 Dec 1720
6 of 6 and 31 May 1721 20 of 21 are read; 14 Jun 1721 70 of 80 (87.5%) is read in part, so the target stays read in part.

Contributed by Malcolm McBratney (Brisbane), working with Claude (Anthropic). Issue #432 and its comment; reviewed by
Daniel Bourdeau on 12 Nov 2026, who asked for this cipher to have its own entry, apart from the Riva table
(`targets/riva1722`).

## What the documents are

Three letters from Count Starhemberg in Vienna to Giuseppe Riva, the Duke of Modena's agent in London. Modena, Biblioteca
Estense Universitaria, Autografoteca Campori, S, "Starhemberg (von), Guido". The library files them under Guido; the
content fits Conrad Sigmund von Starhemberg ("il mio ritorno in Inghilterra ... con carattere d'Ambasciatore", 31 May
1721), which the reviewer accepts.

| id | date | leaves | cipher units | read (strict) | units with no gloss | read |
|---|---|---|---|---|---|---|
| starhemberg_1720-12-21 | 21 Dec 1720 (date not checked at full scale) | cc. 13-14, postscript on 13v | 33 | 30 = 90.91% | 13 | 10 = 76.92% |
| starhemberg_1721-05-31 | 31 May 1721 | cc. 17-18, cipher on 17r | 104 | 93 = 89.42% | 36 | 31 = 86.11% |
| starhemberg_1721-06-14 | 14 Jun 1721 | cc. 1-2 | 289 | 249 = 86.16% | 110 | 97 = 88.18% |

Sums: 30 + 93 + 249 = 372 of 33 + 104 + 289 = 426; without a gloss 10 + 31 + 97 = 138 of 13 + 36 + 110 = 159.
Per-line sums: `counts.txt`. Images: Estense IIIF, `https://edl-jarvis.cultura.gov.it/meta/iiif/<record id>/manifest`;
record ids: ab7fcc2d-90cb-4218-be0a-54a04a68f40d (31 May 1721, cc. 17-18), 4f2940f8-efe8-423f-add5-bdb1bc9ae895
(14 Jun 1721, cc. 1-2), 7667c7b4-5601-4fdd-accd-b7eb68426022 (21 Dec 1720, cc. 13-14; catalogue date 21-12-1720).
Image service ids per page: `second_pass/IDS_v1.0_4Dec2026.md`. Not in git.
The 14 Jun 1721 and 21 Dec 1720 records carry no cipher tag in the library's catalogue.

## The system and the key

One number per letter, separated by dots. Vowels are 1-5 (a e i o u) and again 10 20 30 40 50. Consonants run in
alphabetical order from 11: b c d f g l m n p q r s t z = 11 to 24. A double stroke after a group doubles the consonant.
Numbers mostly from 80 up are codes for common words and names (the open codes 59, 9 and 62 are listed lower; 80 questo, 84 et, 86 essere, 89 che, 94 lo, 96 di, 97 della,
98 di, 108 Hoffman, 210 Duca: all from the glosses). It is not the Riva table: K3 fails on these letters.

Key K21 (`key.tsv`): 22 letter values and 210 = Duca, every one from the contemporary gloss at the foot of c. 17r, which
covers the first half of the 31 May letter and breaks off in mid-word. Method: key from plaintext beside the ciphertext.
K21 was then applied once, unchanged, to the rest of that letter and to the other two letters. The other two letters carry glosses too (14 Jun interlinear over about 62% of its groups, 179 units; 21 Dec on 20 of 33 units); they were not used to build the key.

The q question (raised by the reviewer). In K21 20 = e, and 20 also stands where q is wanted (quelli, qui, acquistati).
The order of the table explains it: 20 is the second vowel among the tens and the tenth consonant in the run from 11,
so the writer's table had 20 twice. The same order gives 11 = b and 24 = z, both confirmed by words (Borosini glossed;
ziffere, notizia, nazione). This is derived, not seen in a key sheet, and no count uses it. The reviewer notes that
`targets/selvatico1719` has 20 = qu and that this cipher resembles the 1719 table: the two share 1-4 = a e i o and
12-15 = c d f g. A full-scale recheck of every 20 was asked for and is NOT done; one crop was looked at (`holes.md`).

## What the letters say

- 21 Dec 1720, postscript: "Lei continui di scrivermi in ziffere spesso" (keep writing to me in cipher, often). The
  first line is glossed; "in ziffere spesso" is not.
- 31 May 1721: his return to England is certain, as Ambassador. In cipher: the Duke of Modena does well to continue his
  devotion to the House of Austria (glossed); "those who have been faithful to it have gained very great advantages
  ... on this point" (not glossed; new).
- 14 Jun 1721: the South Sea affair; whether an opera company will be formed in London this year and what it would pay
  an excellent singer. In cipher: Borosini is in Vienna, sings tenor, has no equal in Europe, and would join if asked
  for in the name of the King or of the company; a letter of request to Starhemberg would do. A certain Colman has
  arrived to serve under St Saphorin; is he the son of "Hoffman"? And he wants the talk of court and nation in London
  about Vienna's conduct towards "Sig. Cnigt" (Robert Knight, the South Sea cashier, by sense). New, with no gloss:
  "suo parec[...]io", the proposal and "servirò ... il tenore Borosini", "il St. Saporin", "al sig. [Hoffman]",
  "toccante il sig. Cnigt", the closing words and the signature code.

## Corrections to our issue

1. The comment on #432 gave the two extra letters as figures only. Their transcriptions, decodes and readings are here.
2. 21 Dec 1720: 31/33 becomes 30/33. The 24 of "ziffere" was counted read as t.
3. The comment said the 21 Dec letter was "READ"; at 90.9% it is read in part.
4. "20 = e or a slip of the writer" (issue): replaced by the table-order explanation above, still unproved.

## Second pass (4 Dec 2026): counts in words, glosses transcribed

Not the figure of record: the frozen files, `key.tsv`, `units.tsv` and `counts.txt` are unchanged. Files in `second_pass/`
(`SECOND_PASS_v1.0_4Dec2026.md` gives the rules, emendations, readings and arithmetic). Made by Claude (Anthropic) for
Malcolm McBratney from the full-resolution Estense images (one reader, not blind).

- The glosses of 14 Jun and 21 Dec 1720 and the foot gloss of 31 May are transcribed diplomatically
  (`GLOSSES_diplomatic_v1.0_4Dec2026.md`); code values with their evidence in `CODE_VALUES_v1.0_4Dec2026.tsv`.
- Counted in cipher words, as the README bar is (`words_v1.0_4Dec2026.tsv`, `count_words.py`, `COUNTS_WORDS_v1.0_4Dec2026.txt`;
  a word given by a period gloss counts as read). W0 is the record as it stands; W1 adds rules R1-R5, each needing
  the maintainer's acceptance: R1 the double stroke doubles the consonant; R2 20 = q as well as e (gloss "qui" over 20 5 3,
  1v.L1, and table order); R3 code values from a gloss apply where the same code stands unglossed (89 che, 80 quest-, 108
  Hoffman, 11 b); R4 24 = z (gloss "nazione"); R5 the cross + = h ("suo parecchio", one place, by sense).

| letter | words | W0 (record, in words) | W1 (second pass) | bar |
|---|---|---|---|---|
| 21 Dec 1720 | 6 | 4 + 2 holes = 6 | 6 + 0 = 6 | under 40 words, at most 2 holes: read in W0 and W1 |
| 31 May 1721 | 21 | 16 + 5 = 21 (76.19%) | 20 + 1 = 21 (95.24%) | under 40 words: read in W1 (needs R1 and R3) |
| 14 Jun 1721 | 80 | 66 + 14 = 80 (82.50%) | 71 + 9 = 80 (88.75%) | need ceil(0.95 x 80) = 76: not read, short by 5 |

- Open in 14 Jun: codes 59, 9, 236, 62, 85, 301 (no gloss, no value) and three writer's slips (servi[r]ò, Sap[o]orin, d[e]l).
- Full scale also settles: the `#` of 1r.L12 is a cross, `+`; 1r.L16:4 is 21; 1r.L18:13 is 22 (retraced); 1r.L19:10 is 2
  (a slip, not 21); 1v.L2:8 is 63; 1v.L4:14 is 62; 1v.L1:11 is 236.
- The first-pass transcription and units.tsv still carry `21?` at 1r.L16 (transcription doubt); the second pass settled it as a clear 21 (writer's doubled r in *permissione*), counted read. ajbeling's AI check (issue #1923, 11 Dec 2026, c. 1r L14-21, 78 of 426 groups, read blind) agrees: the second 21 is clear and L19 "servi 2? 4" is as transcribed. The first-pass layers are left as they are; no person checked the images.
- The 15 Jan 1721 letter of the same file (cc. 15-16, record 325f68c5-9581-4362-ba67-dde5b6e268aa) was looked at on the
  1,036-px images: clear text only, no cipher.

## Remaining gaps

- every 20 re-read at full scale (20 = e in "verso", "essempi"; q in "quelli", "qui"); "acquistati" (31 May, 17r.L6-L7), where the table-order reading of 20 as q leaves 23 to be u in one place and t in the others - blocker: illegible; the 1,400-px image shows clean figures but no separate sign for the two values of 20, and no key sheet of the writer is known. Since 4 Dec 2026: the period gloss "qui" over 20 5 3 (1v.L1) shows the decipherer of the time read 20 as q; the stroke question is still not checked at full scale
- codes 59, 9, 62, 85, 236, 301 and four places of the 14 Jun 1721 letter (`holes.md`) - blocker: open-codes; each occurs once or twice with no context that decides it. Since the 3 Dec 2026 review: with the slips servi[r]ò, Sap[o]orin and d[e]l and parecchio (below) these leave 14 Jun at 70 of 80 words, 6 short of the 76 the bar needs
- the clear text of the letters is mostly not transcribed (the glosses are, since 4 Dec 2026, one reader, `second_pass/`) - blocker: needs-physical-access; not needed for the cipher count, and the clear hand of 21 Dec is faint; left for a second reader with the images
- parecchio (14 Jun, 1r.L12): the cross `+` read as h (R5) by sense only, one occurrence - blocker: too-short; kept as a proposal at the 3 Dec 2026 review, counted as a hole; a second use of the sign or a gloss would settle it
- Lindgren 2016 not seen - blocker: needs-physical-access; Il Saggiatore musicale 23/2, pp. 277-374, paywalled, a library copy is needed; the Borosini passage of 14 Jun 1721 is the most exposed
- cc. 3-12 of the Starhemberg file, not examined for more of this cipher (cc. 15-16, 15 Jan 1721, looked at 4 Dec 2026: no cipher; per our catalogue enumeration cc. 3-4 are 14 Jan 1726 in French, cc. 5-8 and 9-10 the glossed 1726 letters of the Riva table, `targets/riva1722`, cc. 11-12 13 Mar 1726) - blocker: needs-physical-access; not reachable from here at integration

## Further work (outside this target's texts)

- No second transcription and no second reader of the three letters. At integration all 104 groups of the 31 May 1721
  letter (c. 17r) were compared with the image by an AI reader: all agree; the 14 Jun and 21 Dec transcriptions were
  not compared with any image by anyone but their transcriber.

## Integration check (12 Nov 2026)

- `scripts/build.py` rerun on a copy: 30 of 33, 93 of 104, 249 of 289 (372 of 426 = 87.32%); unglossed 10 of 13, 31 of 36,
  97 of 110 (138 of 159 = 86.79%); `units.tsv` and `decryptions/` regenerate identically. A second decoder written from
  `key.tsv` and the transcriptions alone agrees on 33 of 33, 104 of 104 and 282 of 289 groups (the seven differences are
  trailing doubt marks and the sign for an illegible group).
- Timestamps: RFC 3161 replies (Sectigo) of 11 Nov 2026: 31 May 1721 22:07:00 GMT (it holds `KEY_K21.tsv`, md5
  0bbf709160237928df5c7390547d7183), 21 Dec 1720 23:09:47, 14 Jun 1721 23:29:11. The key file is byte-identical in the
  three stamps and the SHA-256 of every stamped file in the repository equals its manifest line, so the key existed in those files at those times (the stamps
  show only that the files existed then; that it was fixed before the other two letters were transcribed is by the contributor's record). The glossed units of 31 May (68 of 104) are the key's own source and prove nothing;
  the glossed units of 14 Jun (179) are a check that was not used to build the key but is not counted as a test either.
- Image: c. 17r of 31 May 1721, all eight cipher lines, 104 groups, compared by the integration check (an AI reader): the transcription agrees throughout, and the foot gloss
  ends "mostrano che [struck] e vel:" as quoted.
- The Riva table K3 applied to the 31 May letter gives no language; K21 gives Italian. Two keys, two folders: the Riva table
  is in `targets/riva1722`. K21 is related to the 1719 table of `targets/selvatico1719` (b c d f g at 11-15, n at 18, q or qu
  at 20) but r s t z (21-24 here, 25-27 and 29 there) differ.
- Counting: the figures count cipher units under the strict rule of this folder (codes, the doubling mark, doubts and emended
  units are not read). A rough count by words, from the asterisk spans of `readings/` (a word with a bracket or `?` as
  open), gives about 57% for the three letters (14 Jun 1721 54%): an estimate, not a measurement. Neither is near 95%.

## Escalation

- [x] siblings: the Estense Starhemberg file swept; two more letters in this cipher found (14 Jun 1721, 21 Dec 1720); the other letters of the file are in the Riva table (`targets/riva1722`)
- [x] clear-pages: the foot gloss of c. 17r is the contemporary decipherment of the first half of the 31 May letter and the key's only source; the glosses of 14 Jun and 21 Dec read between the lines
- [x] known-keys: the Riva table K3 (597 and 3,435 of 5,000 shuffled keys as good, per the contributor's note: it does not read these letters) and the 1719 table of `selvatico1719` (r s t z differ) tried
- [x] print: Lindgren and Timms 2003 searched in an open copy (no cipher); Lindgren 2016 not seen (paywalled), recorded as a gap
- [x] key-rebuild: K21 is the gloss values only (22 letters, one code); since the 3 Dec 2026 review the figures of record use K21b (`second_pass/key_K21b_pass2_v1.0_4Dec2026.tsv`): the doubling mark, 20 = q, 24 = z and the code values 11, 63, 80, 84, 86, 87, 89, 94, 96, 97, 98, 108, all from the period glosses of the three letters; the cross = h (R5) stays a proposal
- [x] retry: every unit not read is in `units.tsv` with its reason; the places of the 14 Jun letter and the 20s are listed in `holes.md`

## Prior art (checked 11-12 Nov 2026): priority not established

- The contemporary glosses: 267 of the 426 units carry a gloss written at the time on the letters themselves (234 of them read here, counts.txt: 62 + 152 + 20 of 68 + 179 + 20). Not ours. The new part is the 159 units without a gloss, 138 read (86.79%).
- Lowell Lindgren, "Gioseffo Riva (1682-1739), a Diplomatic Arbiter of 'buon gusto' in the London of George I",
  Il Saggiatore musicale 23/2 (2016), 277-374: NOT SEEN (not open access). It uses this Starhemberg file (a letter of
  13 March 1726 is cited at p. 353, per Stefani) and treats Riva's recruiting of singers for the Royal Academy
  (pp. 300-307, 336-343, per Stefani). The Borosini passage of 14 Jun 1721 is exactly its subject and is mostly
  glossed on the page, so it is likely to be quoted there. Treat this letter as probably known until the article is read.
- Lindgren and Timms, RMA Research Chronicle 36 (2003), open copy searched through a fetch tool (first 500,000
  characters): no cipher; Borosini appears in notes on Steffani's letters of 1724, not from this letter; Starhemberg
  once, as the writer of an unprinted letter.
- This repository: `targets/selvatico1719/NOTES.md` lists the Starhemberg letters as "not worked".

## Files

`transcriptions/` (the frozen files, unchanged), `key.tsv`, `overrides.tsv`, `unglossed.tsv`, `scripts/build.py`,
`decryptions/`, `units.tsv`, `counts.txt`, `readings/`, `translations/`, `holes.md`, `timestamps/`.

## Claims review by a second reader (12 Nov 2026)

An independent reader checked the page against this folder. Changed:

- The glossed share: 267 of the 426 units carry a contemporary gloss, of which 234 are read here (62 + 152 + 20); "234 of 426 deciphered at the time" was wrong and is replaced in Prior art, `profile.json` (credit about 63%, not 55%) and the page. The new part is the 159 unglossed units, 138 read (86.8%).
- `read_share` of each letter in `profile.json` is now the strict unit share (90.9, 89.4, 86.2%); it had been a word-rule count (86, 89, 87%) that clashed with the unit figures.
- Order of events: the stamps show only that the key files existed at 22:07, 23:09 and 23:29; "fixed before the other two letters were transcribed" is by the contributor's record.
- The glance box now says that 14 Jun and 21 Dec carry glosses too and that they were not used to build the key.
- Dropped "on the two letters tried" (the notes give only 597 and 3,435 of 5,000); the gloss quoted as "e vel:"; numbers "mostly from 80 up"; the 21 Dec card no longer claims the earliest use in the file (cc. 3-12 and 15-16 not examined); the Borosini 1724-25 remark is marked not checked; the image check is named as an AI reader's.

## Maintainer review of the second pass (3 Dec 2026, review round 5)

By Claude (AI agent) for Daniel Bourdeau, maintainer review (round 5); not a person.

Decision on the rules of `second_pass/SECOND_PASS_v1.0_4Dec2026.md`:

- **R1 (the double stroke doubles the consonant): accepted.** The rule was already stated in "The system and the key"
  above; six of nine glossed words with the mark show the double letter, and every place wants it.
- **R2 (20 = q as well as e): accepted.** The period decipherer wrote "qui" over 20 5 3 (1v.L1; the unit was already
  marked "glossed" in `units.tsv` before this pass), and the table order puts q at 20. Not decisive for any verdict:
  31 May stays read without it (2 holes, within the short-text floor).
- **R3 (code values from a period gloss apply where the same code stands unglossed): accepted.** 89 che, 80 quest-,
  108 Hoffman and 11 b were already listed as gloss values in the header of `key.tsv` and in "The system and the key";
  K21 itself is a key from a gloss applied to unglossed text. This is key recovery from adjacent plaintext, not sense.
- **R4 (24 = z as well as t): accepted** (gloss "nazione"; t/z is an Italian spelling variant in -tione). Not decisive:
  21 Dec is read without it.
- **R5 (the cross + = h): not accepted; kept as a proposal.** By sense only, one occurrence, no gloss. parecchio stays a
  hole. It decides no verdict either way (14 Jun is under the bar with or without it).
- **R6 (transcription doubts settled at full scale): accepted;** it changes no word count.

Figures of record, in cipher words (`second_pass/pass2_units_accepted_2026-12-03.tsv`, which is the PR's unit list
without the R5 row; `count_words.py` output in `second_pass/COUNTS_WORDS_accepted_2026-12-03.txt`):

| letter | words | read | holes | verdict |
|---|---|---|---|---|
| 21 Dec 1720 | 6 | 6 | 0 | read (100%) |
| 31 May 1721 | 21 | 20 | 1 (acquistati, the writer's slip) | read (20/21 = 95.2%, over the bar without the floor) |
| 14 Jun 1721 | 80 | 70 | 10 | read in part (87.5%; 76 needed) |

Sensitivity: 31 May without R2 has 2 holes (19/21 = 90.5%), read by the short-text floor; without R1 or R3 it has
3 holes, not read. The unit counts of `counts.txt` (372 of 426) are kept as a unit-level figure, not the class.

Checked here: `count_words.py` re-run reproduces the PR's `COUNTS_WORDS_v1.0_4Dec2026.txt` byte for byte and covers
all 426 units once each; without R5 it gives 70/80 for 14 Jun, as the PR states. Not checked here: the gloss
transcription and the full-scale readings against the images (the Estense IIIF host refused from this sandbox); one AI
reader, not blind, no person.

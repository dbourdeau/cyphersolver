# kurtz1623: Kurtz von Senftenau's main cipher, letters of 23 Dec 1623 and 27 Apr 1624

Status: read. Both letters measured over the read bar after the image check of issue #1876 (11 Dec 2026); written up 11 Dec 2026 (`docs/kurtz1623.html`).

Catalogue 1227 (in part: regests 59078 and 59133).

Contributed by Andreas Jäger (GitHub JaegerAndi) in issue #1498 (8 Dec 2026), as the archive
"Kurtz 1623/24" (Zenodo), made with Claude through Claude Code. This target holds the part about the
Kurtz main cipher (catalogue 1227 in part: regests 59078 and 59133). The third item, regest 59173
(Kurtz to Althan, 8 Oct 1624), is in another cipher and is filed as `targets/kurtzalthan1624/`
(key recovered from ciphertext-only, written up). The pointer to the online edition came from
issue #1101 (aymeloglu).

## Documents

| id | shelfmark | from / to | cipher |
|---|---|---|---|
| 16231223a | HHStA Wien, Türkei I, Kt. 109, Kv. 1, fol. 166r-169v (regest 59078) | Kurtz, Constantinople, to Ferdinand II | 42 passages |
| 16240427 | HHStA Wien, Türkei I, Kt. 109, Kv. 2, fol. 151r-152v (regest 59133) | Kurtz to Hans Caspar von Stadion | passages throughout |

Images and the edited clear text: QhoD (Quellen zur habsburgisch-osmanischen Diplomatie, GAMS Graz),
`o:kuse.l.hbg.16231223a` and `o:kuse.l.hbg.16240427`; the edition prints the cipher as `[chiffre]`.

## Key

`contributor_jaeger/key_system1.tsv` (= `daten/schluessel.tsv`). Built from the 24 cipher passages of
Kurtz to Ferdinand II, 12 Dec 1623 (`o:kuse.l.hbg.16231212`), which carry an interlinear decipherment
of the time: 54 sign forms (42 letter signs for 23 letters, most letters two signs and n three; 8 nulls;
4 word signs: e. May., Bethlen, obristen visier, probably zu). A digit pair written as one sign differs
from two digits (27 = a against 2 7 = e f; 25 null against 2 5 = e t; 45 = c against 4 5 = t t).
20 more forms first seen in 1624: 13 valued by hill climbing against a 5-gram model of the edition's
clear text (`daten/neue_zeichen_werte.json`, `daten/neue_zeichen_lm.log`), five by shape and the agreement of
the two transcriptions, two word signs left without a value (source column of `key_system1.tsv`, checked in the
write-up round of 11 Dec 2026). The reading overrules two fitted values: [NEU_Z] (null) is z, [NEU_GAMMA] (t) an
unread word sign.

Method class: key recovered based on adjacent plaintext (a sibling letter's decipherment in the same
series), not ciphertext-only and not a key of the time.

## Reading (contributor's count, `daten/wortzaehlung.json`)

| letter | words | sure | probable | unresolved | sure share |
|---|---|---|---|---|---|
| 16231223a | 756 | 714 | 40 | 2 | 94.4% |
| 16240427 | 542 | 495 | 45 | 2 | 91.3% |
| 16231223a, after the image check (#1876) | 756 | 721 | 33 | 2 | 95.4% |
| 16240427, after the image check (#1876) | 542 | 523 | 17 | 2 | 96.5% |

Leaving out the seven words in ordinary script in each letter: 714 of 749 (95.3%) and 517 of 535
(96.6%). Both letters reach 95% on either count, December by two words. Overall 1,244 of 1,298 (0.958).

Reading files: `daten/lesung_*.md` (every change with its reason and grade) and
`daten/lesefassung_*.md` (the reading), English in `readings.csv`. Probable words count as holes; by
the contributor's count both letters were under the read bar, and after the image check below both are
over it. The content agrees with the decipherments of the time of 6 and 26 Jan
1624 (the deal with Ali Aga: 8,000 for him, 5,000 for the grand vizier, a bond for 13,000).

Edition corrections the contributor proposes from the 12 Dec 1623 key passages (not checked here):
passage 13 "dreyssig tausent", not 3,000; passage 15 "amovirung".

## Review (8 Dec 2026, maintainer round 23)

- **Test 1 (held out from the key).** `code/05` (read, not run: running the contributor's code was
  refused by this session's permission check) builds the key from `abschrift_1212_A` passages 1-24 only.
  Applied to the 33 deciphered passages not used (24 Sep 1623, all 27; 12 Dec 1623, six): 89.4% of 682
  letters, 74.8% of 135 words; 200 shuffled keys at best 11.4%. Structurally held out, but no freeze
  reached GitHub, no timestamp and no issue comment came before it, and it was made after 27 Nov 2026,
  so the order rests on the contributor's record. Normalisation is lenient (u/v, i/j, doubled letters).
- **Test 2.** 29 Aug 1624 against its chancery copy, reported with the 12 Dec key alone: 87.7% of
  letters in common runs. Not touched by the language model.
- **Test 3** ("22 passages of 1624 decrypted blind before their decipherments were found", 91.5%):
  not verifiable as blind. The 5-gram model's corpus (`tei_corpus`, left out of this filing) holds the
  edition's printed decipherments, and the values of the new 1624 signs were fitted with that model.
- **Not checked here:** the transcriptions against the images (gams.uni-graz.at refused by the
  network on 8 Dec 2026); the archive's own scripts were not run. Since checked in part: the 35 words
  of the image check below (issue #1876, passage 42 seen here on facs_7).
- `contributor_jaeger/SHA256SUMS.txt` lists the whole Zenodo archive; `tei/`, `tei_corpus/` and
  `daten/lm5.json` were left out (edition copies and a derived model), and the Althan files moved to
  `targets/kurtzalthan1624/contributor_jaeger/`.

## Image check (issue #1876, 11 Dec 2026)

Craig Vander Galien (GitHub CraigVG) checked the probable words where transcriptions x and y disagree
on the QhoD facsimiles, with AI tools under his direction. Every reading stays Jäger's; 35 words move
from probable to sure (`image_check_1876.tsv`, one row per word):

- **Doubled, right-opening C = o** (NEU_E in x, NEU_C2 in y; one sign in all 23 places of 27 Apr 1624).
  In Kurtz's cipher of 29 Aug 1624 (`o:kuse.l.hbg.16240829b1`) it stands where the chancery copy
  (`o:kuse.l.hbg.16240829`) has o in *soldatescha* and *solte*.
- **Tall angular z with a curled foot = z** (NEU_Z / NEU_ZETT; three words in April). The copy of
  29 Aug has *zu bringen* and *zu befahren* there; key A had no value for it.
- **A written 2 7 read as two signs, e f** (not 27 = a): *befurdert* (14) and *befunden* (26) in
  December. The 29 Aug copy has *befunden* where the key-A decryption of the cipher gave *baunden*.
- Single forms on the facsimile: *summa* (21, 24; bar over the m-triangle), *leidenlichen* (22; 9 = d),
  *vilerley* (41; C_REV = l), *Bethlen* (42; the large broad-based triangle glossed *Bethlem* on the
  12 Dec 1623 sheet), *hulf* and *obs* (April, passage 1).

Checked here (review round 11 Dec 2026): the counts (714 + 7 = 721 of 756; 495 + 28 = 523 of 542); the
29 Aug pair in the repository's own test (`contributor_jaeger/daten/blindtest_0829.txt`: *befunden*
against *baunden*, *zu bringen* where key A left the z blank, *soldatescha* with the o); and passage 42
on the facsimile `https://gams.uni-graz.at/o:kuse.l.hbg.16231223a/facs_7` (f. 169): the triangle after
"sorf" is clearly larger and broader-based than the small m-triangles of the same page. The other 34
sign forms were not checked one by one; Craig offered crops with page and pixel positions on request.
GAMS answers by curl at `.../facs_N` (the `IMAGE.N` route returns 404).

## Transcription doubts

- the probable words (33 in 16231223a, 17 in 16240427 including *uber Venedig*) - read: as in `daten/lesefassung_*.md`, where each choice between x and y, digit-pair split (27/2 7, 25/2 5, 45/4 5) or o/l/k form is listed with its reason; checked: image, decode, transcription (blind x and y). Image: 35 more words were settled in issue #1876; the 50 left were looked at in the write-up round of 11 Dec 2026 (below). The image supports the reading where the sign is plain (*unrichtig*: the h-sign is clear; *günstiger*, in ordinary script, reads as x; *Bethlenisch*: the smeared sign fits i; *sollichs*: the o-sign) and does not settle the rest at the scale looked at, so the sense decides them. None regraded: all 50 stay probable and are counted as holes.
- 16231223a passage 23, sign after "fr" (high loop with a dot) - read: [?]; checked: image (facs_2, write-up round 11 Dec 2026: a tall loop with a dot after 7 Lp), decode (no key value gives a word; "fr[?] briefen"), transcription (x and y have it); unresolved, counted as a hole.
- 16231223a passage 23, large half-circle word sign - read: "Sultan" [?]; checked: image (facs_2, write-up round: a large half-circle, once in this letter, and the contributor finds the same sign in the letter of 25 May 1624, where the Sultan fits), decode (from the sense only); unresolved, counted as a hole.

Write-up round, 11 Dec 2026 (image look at the 50 probable words). Each word was located on the GAMS
facsimiles (`.../facs_N`, 2592 px wide) by aligning transcription x with the reading; the line strips were
looked at reduced to about 0.6 of full size, by Claude (no person). All 15 April words that are in the lanes
were seen (*uber Venedig*, in neither transcription, was not looked at); in December the words of passages 12-40 and 42 were seen, but the locator did not follow passage 41
onto its later lines, so its seven words after *zwischen* were not seen. The distinctions in question (whether a
2 and a 7 are one sign or two, the reversed C with or without its bar, 9 against Lq, k against o) need the
sign enlarged one by one, as in issue #1876; at the strip scale they stay open.

## Remaining gaps

- 16231223a/23: the sign after "fr" (a high loop with a dot; "mit fr[?] briefen") - blocker: too-short; used once in the
  1,298 words, found in none of the six sibling readings, and may be an unenciphered abbreviation.
- 16231223a/23: the large half-circle word sign, read as "Sultan" - blocker: too-short; two uses (this letter and
  25 May 1624) and no key value. The edition's chancery copy of 25 May writes "dem türggischen khayser" at the sign
  there, so the person is secured and only the exact word (Sultan or türkischer Kaiser) is open; whether the sign
  of 25 May is the same sign rests on the contributor's transcriptions (rounded sign on facs_1 of 25 May seen here, not
  identified one-to-one).
- 16240427/1: a Gamma-shaped and a box-shaped word sign (a person at the Porte; a party allied with England) - blocker:
  too-short; one use each, neither named in the six sibling readings (the sign lists were not compared sign by sign), no
  decipherment of the time.

The 50 words graded probable are read words with a doubt, not unread text: they are listed under
Transcription doubts and counted as holes, and both letters are over 95% with them counted so.

Outside this target: the other letters of the series read in the contributor's archive
(`lesefassung_16240318`, `0525`, `0810`, `0903`, `1003a`, `1008`) are outside catalogue 1227 and not reviewed here; they were
searched for the word signs above on 11 Dec 2026 (Escalation, siblings).

## Escalation

- [x] siblings: the edition's deciphered Kurtz letters gave and tested the key (12 Dec and 24 Sep 1623), the
  decipherments of 6 and 26 Jan 1624 agree with the content, and 29 Aug 1624 with its chancery copy settled three
  sign forms (issue #1876). Done 11 Dec 2026: the six other letters of the series in the contributor's archive
  (`lesefassung_16240318`, `0525`, `0810`, `0903`, `1003a`, `1008`) read for the word signs of passage 23 and 16240427/1:
  the half-circle recurs only in 25 May 1624 (passage 2, "dem [Sultan] zu gratulirn"), where the chancery copy has
  "dem türggischen khayser"; no sibling reading names a Gamma-shaped or box-shaped sign, or the loop after "fr".
  The facsimiles were looked at: 16231223a facs_2 shows a solid half-disc before the e. May. sign, as read; on 25 May
  facs_1 a rounded half-disc-like sign stands in line 3 of passage 2, which fits but was not matched sign for sign.
  No plaintext for any of the four unread signs was found.
- [x] clear-pages: the edition prints the cipher as [chiffre]; no decipherment on the 8 + 3 images of the two letters.
  The chancery copy of 25 May 1624 ("Kanzlei" lines in `lesefassung_16240525.md`) is the only clear page that bears on a
  sign here (the half-circle, above); the chancery copies of 29 Aug 1624 are those of issue #1876.
- [x] known-keys: Kurtz's key of 12 Dec 1623 is the key used; the Althan letter of 8 Oct 1624 (kurtzalthan1624)
  is in another cipher.
- [n/a] print: the regests say "without decipherment" and the edition has none; the HHStA could not be asked
  (the contributor could not reach its information system).
- [x] key-rebuild: 20 sign forms first seen in 1624 valued by hill climbing against the edition's clear text.
- [x] retry: image check of the probable words: 35 settled in issue #1876 (`image_check_1876.tsv`); the other
  50 looked at in the write-up round of 11 Dec 2026 (Transcription doubts) and left graded probable; they can
  be settled one by one on enlarged signs as in issue #1876.
  A further look on 11 Dec 2026 at four more words at about full size (verordneten, verschreibung, comandamenten,
  aigentlichen; 16231223a passages 26, 28, 22, 31): the sign strings are legible and match the reading's letter counts, but the
  x/y differences are not tied to a sign in the files, so none could be settled and none was regraded. The hook's
  "85 probable words (40 + 45)" is the contributor's count; the count in force is 50 (33 + 17).

## A second copy of the letter of 18 March 1624 (2026-12-23, KubaFracek)

Work by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek); no person has checked the signs. Files in
`verification_kubafracek/`. This letter is outside the two documents of this entry (see Remaining gaps, "Outside this target"); the counts, `fraction_read`
and Jäger's files are not changed.

- **What it is.** `o:kuse.l.hbg.16240318.b` (Kt. 109, Kv. 2, fol. 112r-113v, facs_6-8) is a second copy of Kurtz's letter to Ferdinand II of 18 March
  1624, enciphered anew. It was not used in this folder before. `transcription_16240318b.txt` has all three passages (1,351 signs);
  `transcription_16240318_p2-3.txt` has passages 2 and 3 of the first copy (fol. 115r, 275 signs), which Jäger noted but did not transcribe.
- **No new text.** Jäger read passage 1 from the first copy and showed that the edition prints a decipherment of the time; passages 2 and 3 have
  one between the lines of fol. 115r.
- **Test of the key** (`compare.py`, `result.txt`). With `key_system1.tsv` as it stands, passage 1 of the two copies decodes to the same letters at 0.990 (Jäger's x)
  and 0.989 (y). Where the key offers a choice of sign, the second copy uses another sign in 26% of the places (267 of 1,030), so it was enciphered anew and not copied sign
  by sign. 100 keys with shuffled values give at most 0.813; that figure is high because three signs in four are the same in both copies.
- **Points of `lesefassung_16240318.md` it settles** (`variants.tsv`): *gelaistet*, not *gelaist* (the second copy writes 4 2 4, so the 2 5 of the first is e t and not
  the null 25); *imme* is a slip for *ihme*, *brichten* for *berichten*; *so dan* with o; *befunden* and *referirn* again with 2 7 as two signs. *gnal*
  stands in both copies, so it is an abbreviation and not a slip.
- **q.** 72 written as one sign is q in *qualificirten* (passage 2, both copies, under the decipherment of the time). `key_system1.tsv` has no q.
- **How the signs were read.** The first transcription was made with the key and the decipherments known. A second reading of the second copy and of passages 2 and 3 was made
  from the images by another agent of the same model without them. It gave 1,406 of 1,627 signs the same. Most differences are its naming of three
  shapes (4 as Lq, Lq as 9, the i loop as the null loop); with those set equal, 94% agree. Every remaining difference was looked at on the image, and 22 signs of
  the transcription were changed. No change of sign altered a word except the spellings *weiln* and *ergabige*.
- **Open:** *einer* in passage 2 and *tractirn* in passage 1 of the second copy; 72 against 7 2, and 27 against 2 7, rest on the spacing.

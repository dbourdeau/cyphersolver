# Count of Siruela to Philip IV, Genoa, 19 May 1638 (catalogue 755, item EST,LEG,3594,156)

Status: read (25 Dec 2026: 93 of 94 cipher words, 98.9%, sure words only; for the maintainer to confirm). 87 words are given by the key.
Six are sure only by a contemporary plain copy of the same letter, 3594,153: **the text was already known in clear in the bundle**. One hole, code 197.
Details in "Recount of 25 Dec 2026" below; sections dated earlier keep the figures of their date.
Before: read in part (17 Dec 2026: 87 of 94 on the corrections of sign check G; 89 of 94 on the files as then committed).
Before: read in part (18 Nov 2026, recounted over cipher words, sure words only: 89 of 94, 94.7%; 87 of 94, 92.6%, on the corrected files). Was read (Brice Dudout, 28 Oct 2026; 93 of 94 words read in their sense, 89 certain, 3 probable, 1 restored, 1 unresolved; Daniel Bourdeau's 95% rule).
The sign sheet of 18 Dec 2026 (section "Human comparison of five signs") is not applied: its reader is the contributor, not independent.

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Published write-up:
https://bdudout.github.io/europe-chiffree/en/documents.html#genes-1638

## Recount of 25 Dec 2026

Asked for by the maintainer on PR #2742 (22 Dec 2026) as a separate change, with the #710 and sheet G recodes. Rule: cipher words only,
sure words only; what makes a word sure is stated for each word in `validation/153_alignment.tsv`, column `sure_by`. Percentages are
truncated, not rounded (87 of 94 is 0.9255, so 0.925 here; earlier entries wrote 0.926).

| what makes the word sure | words | which |
|---|---|---|
| the key, and the plain copy 153 has the same word | 84 | see the table file |
| the key only; the copy has another word | 3 | no. 2 el (copy: al), no. 40 provisiones (copy: provision), no. 64 muchas (copy: nueuas) |
| the plain copy only | 6 | no. 3 marqués, 45 aquí, 65 instancias, 69 haciendo, 81 faltando, 87 quien |
| nothing: hole | 1 | no. 29, code 197 |
| **sure** | **93 of 94 (98.9%)** | |

- **By the key alone: 87 of 94 (92.5%), under the bar.** The class rests on the copy, by answer 1 of 17 Dec 2026 (last sections): a word the
  plain text beside it gives, and that the signs do not contradict, is read.
- Method of the six words: read from an existing clear text, not deciphered. No key value is taken from 153; `key_K3f.tsv` is unchanged.
- The three words where the copy differs stay sure because the key gives them. The maintainer decided this for no. 40 (answer 2);
  nos. 2 and 64 were not known to him then, and we apply the same answer to them. If all three were holes: 90 of 94 (95.7%);
  if only nos. 2 and 64: 91 of 94 (96.8%).
- [haciendo] is the weakest of the six: code 205 has no value in K3f, so only the copy gives it here. K3k (`targets/philip1638`) has
  205 = haciendo as well, not re-derived here.
- 197 stays a hole: the copy has "Don Fran[cis]co[?] de M[e]lo[?]", abbreviated under blotted ink.
- The extent becomes *read*: over 95%, one scattered code open, escalation done. `first_break` is left as it was; the maintainer said he
  would look at it once 153 was filed (#2531).

**Correction to the transcription of 153.** `validation/153_plain.txt` had "el Marques" (L2) and "las muchas Instancias" (L6). The saved image,
enlarged, has "al Marques" and "las nueuas Instancias". The reader who was blind to the cipher had both right on 21 Dec 2026; we kept
the other reading and did not mention the difference. So 153 confirms **90** of the 94 words, not 92, and it is a parallel text with three
different words, not a word-for-word copy. The readers of 153 are three AI readings; no person has checked them against the image.

**Recodes.** `transcription.txt`: L01 8 -> 8̶; L04 ot -> et; L04 16 added after ux; L06 it -> ut; L08 32 17 -> 32 12; L10 8 -> 8̂ (241 signs, before
240). Of the 87 words given by the key, three depend on these recodes (me, fuese, municiones). The recodes come from a sheet read by the
contributor; the copy has the same three words. `decryption.txt` is the key applied to the new transcription, sign by sign. `reading.md`:
marks removed from the six words and from me; "con que tenía" is now "con quien tenía".

**Sign sheet of 25 Dec 2026.** Read by a different person from Brice, who had not seen the reading (initials kept on file). The rule is the one
hashed before the sheet of 18 Dec (SHA-256 49ffe7b0...0402d). It asks for four witnesses out of four; the printed sheet carried two, both answered
correctly, so it is two witnesses short of its own rule. Whether that is enough is for the maintainer. Answers:

| place | answer | bearing |
|---|---|---|
| L06, second 86 of `86 17 86 36` | hooked 86 | aquí |
| L11, first 86 | hooked 86 | quien |
| L04, e/o | et | me; agrees with the recode |
| L08, 12/17 | 17 | against the recode |
| L08, 32/37 | 37 | would spell "instansias": by the rule the word stays probable |

Not counted, and no word of the recount rests on it. By the rule, without 153, it would give 89 of 94 (94.6%), under the bar. Five target signs, so
no `sign_check` (eight needed). The answers of Brice Dudout to the same rule (18 Dec) stay "not applied: contributor, not independent".

## Transcription doubts

- 12 or 17 (L08, `32 12 m`) - read: 12; checked: image, decode, transcription; readers disagree: 12 on sheet G and in three AI looks (17 and 25 Dec), 17 on the sheets of 16, 18 and 25 Dec. 12 has no value in the key, so the word instancias rests on the copy 153 alone. Not settled.
- 32 or 37 (L08, before it) - read: 32; checked: image, decode; 37 for the reader of 25 Dec and for an AI look of 18 Dec, 32 for the human reader of 18 Dec and an AI look of 25 Dec; 32 = ci fits the copy's "Instancias". Not settled.
- 86 plain or hooked (L06, L11) - read: 86; checked: image, decode, transcription; hooked for the reader of 25 Dec and for the AI looks; Brice Dudout answered plain on 18 Nov, hooked on 16 and 18 Dec. Not settled. The key has no hooked 86 and none is added; aquí and quien rest on the copy 153.
- et or ot (L04) - read: et; checked: image, decode, transcription; e on sheet G and on the sheets of 18 and 25 Dec; the copy has "me". Settled.

## Document

Archivo General de Simancas, Estado, legajo 3594, no. 156 (EST,LEG,3594,156; PARES 3586918), image 1.
19 May 1638; signed original. Genoa → Madrid.
Sender: Juan de Velasco y la Cueva, Count of Siruela, Spanish ambassador at Genoa. Recipient: Philip IV.
PARES record and images: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3586918. Images are not reproduced here.

In the spring of 1638 the Spanish ambassador at Genoa had to lay in munitions on the spot. The King had ordered the Marquis Pablo Jerónimo Pallavicino (“Palavesín”) to advance him the money; the Marquis was stalling. Velasco told the King in cipher: if he failed his suppliers, they would fail him in turn.

## Scope within entry 755

Entry 755 lists 20 cipher letters (1638-1651). For the 1638 letters of Velasco y la Cueva the bundle EST,LEG,3594 keeps
contemporary plain copies next to most of them: 143/142, 146/145, 147/144, 158/157, 160/159, 169/168 (and, per our
inventory, 149/148, 151/150, 165/164). These are existing decipherments and were used only to rebuild and test the key.
3594,156 was first said to have no plain copy among items 3594,110-242 (28 Oct 2026). That was wrong: 3594,153 (PARES 3586887) is a
plain copy of it, found by Brice Dudout on 16 Dec 2026, after the reading (issue #2531; last sections).
The letters of 1643-1651 (3598, 3600, 3602, 3637) are in other ciphers and were not attempted.

## System

the “numerical” cipher of the Genoa embassy in 1638: vowels 16–20, syllabic series of five numbers (25 ba, 30 ca, 35 sa, 40 da, 45 la), disguised syllables (consonant changed, vowel kept: ya = ra, ha = na, at = ma), single letters (m = s, ß = n, E = t) and code signs (85/86 = que, 279 = orden, hnf = Vuestra Majestad).

## Key and validation

`key_K3f.tsv`. Rebuilt on the pairs 146/145, 143/142 and 169/168, frozen (SHA-256) before each test. The earlier held-out
tests (169 later pages; 158/157) gave 0.75-0.84 of characters, below the criterion fixed in advance (>= 0.85 of characters
and >= 0.75 of words); the causes were code words still missing from the key and our own confusion of two signs of the
second hand (tall long-s = s, small loop = a). Final main test, pre-registered: 3594,160 (`validation/160_cipher.txt`,
19 lines, frozen before the plain copy was opened) against 3594,159 (`validation/159_plain.txt`): **0.896 of characters,
0.784 of words**, 200 permuted-value control keys: 99th percentile 0.343 / 0.204. Criterion met.
Further check: applied unchanged to 3594,147, the previous key version recovered its contemporary plain copy 3594,144 at
0.923 of characters / 0.850 of words.

**All six key sets tested** (each frozen by SHA-256 before its test; one measurement each; 200 permuted-value control keys).
K3f, the key in this folder, is the sixth. Four failed, one passed only under the older bar, and the bar was raised (not
lowered) after the second test.

| key | built on | held-out test (transcription frozen before the plain copy was opened) | characters / words | controls p99 | bar | result |
|---|---|---|---|---|---|---|
| K3 (6441306f...) | 146 segment A | 146 segment B against 145 | 0.733 / 0.633 | 0.312 / 0.172 | characters >= 0.80 | failed |
| K3b (ae8abae7...) | K3 + values taken from segment B | 169 against 168 | 0.838 / 0.681 | 0.325 / 0.143 | characters >= 0.80 | passed under that bar (words 0.681, under the later 0.75) |
| K3c (51168c12...) | K3b + 143/142 | 169, later lines, against 168 | 0.750 / 0.713 | 0.292 / 0.138 | 0.85 / 0.75 (protocol addendum 6-8, written before the test) | failed |
| K3d (ab782712...) | K3c + 23 codes from 169/168 | 169 image 3 against 168 | 0.825 / 0.694 | 0.327 / 0.153 | 0.85 / 0.75 | failed (a supplementary test on 147 against 144 gave 0.923 / 0.850; by the protocol it does not replace the main test) |
| K3e (1831a941...) | K3d + 5 values from 144 | 158 against 157 | 0.843 / 0.626 | 0.349 / 0.180 | 0.85 / 0.75 | failed (0.876 / 0.744 after one sign of our transcription was corrected: indicative only) |
| K3f (b0b4d5c9...) | K3e corrected: hi = ni, "hi 245" as one group, tall long-s and small loop told apart in the second hand | 160 against 159 | **0.896 / 0.784** | 0.343 / 0.204 | 0.85 / 0.75 | **passed** |

Each failed test spent its passage: no later key was measured again on it. What the failures taught (missing nomenclator
codes; our confusion of two signs of the second hand; the hi = señor error of K3e) went into the next key, and the next test
was on lines whose plain copy had not been opened (later pages of 169 for K3c and K3d, new pairs for K3e and K3f).

## Reading

Count of 28 Oct 2026, superseded by the recount of 25 Dec 2026 above. First published decipherment, to our knowledge; a plain copy of the time, 3594,153, was found afterwards. Rule applied: Daniel Bourdeau’s, 95% of the words read from the sense. Cipher part: 94 words (“V. M.” counted as two); certain 89 (94.7%), probable {x} 3 (3.2%: marqués, me, faltando), restored from the sense [x] 1 (1.1%), unresolved ‹…› 1 (1.1%); read from the sense: 93/94 = 98.9%.

Files: `transcription.txt`, `decryption.txt` (each line and its token values), `reading.md` (Spanish), `translation.md` (English).

## Notes

Written 28 Oct 2026. The marks on marqués, me, faltando and haciendo were removed on 25 Dec 2026 (recount above).

- The Marquis Pallavicino. The bundle keeps, as nos. 154 and 155, the copy of a letter from the “marqués Pablo Jerónimo Pallavicino” to Velasco dated 25 May 1638 (PARES): presumably the sequel. “Palavesín” is the Spanish form of the name, spelled syllable by syllable in the cipher (an 45 x 16 37 ß).
- {marqués}. Code sign 250 stands for “marqués de Leganés” in Medina de las Torres’s letter of 20 April 1638 (3594,146, aligned with its plain copy 145). Here the sense (“se le ofrecían”, “mandarle”, “que cumpla”, all singular) points to one man, Pallavicino: we read “el marqués” and mark it as probable.
- {me} acudiese. The cipher has ot (= mo) before “acudiese”; “me” is required by the sense (the money was to be paid to the ambassador): probably a copying slip for et (= me).
- {faltando}. The group 8̂ carries a circumflex unknown to the key; ax 8 E 17 8̂ ß 43 gives “fal-ta-?-n-do”, which sense and syntax require us to read “faltando”.
- [haciendo]. After “que le estoy”, code sign 205, followed by a stroke like other code signs, occurs nowhere else; “haciendo” is restored from the sense (“las instancias que le estoy haciendo”).
- ‹197›. A code sign not attested elsewhere; it names the person in whose absence Pallavicino was to advance the money (probably the governor of Milan, the Marquis of Leganés, or another minister); we leave it unresolved.
- Spellings. “fuse” (for fuese), “miniciones” (for municiones) and “necezario” are enciphered as such; we normalise them in the established text.

## Human comparison of five signs (planche of 18 Dec 2026): not applied

Not applied: contributor, not independent (review of PR #2742, 20 and 21 Dec 2026). The answers below are recorded; no count, transcription, reading or class is changed by them.

Fact observed. A sign sheet whose rule was written and hashed before the sheet was built (SHA-256 49ffe7b0...0402d; answer key kept outside the sheet, checked after the answers) was put to one human reader, Brice Dudout, who declared that they had not seen the expected reading. The sheet had four witnesses of known answer across all its questions (not only this letter's), all four answered correctly. Answers for this letter, by the rule fixed beforehand:

| Sign | Place | Answer | Effect |
|---|---|---|---|
| A | L06, second 86 of `86 17 86 36` | 86 (hooked drawing) | {aquí} no longer depends on a hooked/plain distinction: sure |
| B | L11, first 86 | 86 (hooked drawing) | {quien} likewise: sure |
| C | L08, `32 17/12 m` | 17 | {instancias} sure (the filed 17) |
| D | L04, e/o of {me} | e ("et") | me sure; L04 recoded ot -> et |
| E | 32/37 | 32 | no change |

On A and B the reader remarked that the hooked 86 and the plain 86 are the same sign 86 (their words: "tes 2 signes sont 86"); that is their observation, not a measurement. The sign check G of 18 Nov 2026 and the sheet of 16 Dec 2026 had given them contradictory answers on A and B (plain 86, then hooked 86); A, B, C and D had been shown to them before (sheet G of 18 Nov 2026, sheet of 16 Dec 2026). They declared the expected reading not seen and all witnesses were correct; this does not make them independent, so the answers are not counted. The two AI model readings of 17 Dec 2026 (#2624) that gave hooked 86 are not counted either way.

Effect the answers would have had, sure words only (not applied). Before the sheet (corrections of sheet G): 87 of 94 = 92.6%; filed files: 89 of 94 = 94.7%. With the sheet: 90 of 94 = 95.7%. The counts stay at the filed level and {me} stays probable.

Limits (analysis, not fact). One human reader, who is the contributor of the reading and who has seen the earlier sheets of these signs: not an independent reader. The sheet has fewer than 8 questions on this letter, so it is not a `sign_check` and none is added. The sheet's crops are not republished. The sheet-G corrections were recoded in `transcription.txt` on 25 Dec 2026.

## Remaining gaps

- Code 197 (the person in whose absence Pallavicino was to pay) occurs only here; the copy 153 has a blotted abbreviated name (blocker: open-codes).
- Closed 25 Dec 2026: code 205, haciendo by the copy 153.

## Escalation

- [x] siblings: parallel decipherments in AGS Estado 3594 supplied and checked the key.
- [x] clear-pages: 3594,153 reported as the plain copy of 156 (Brice Dudout, 16 Dec 2026, issue #2531); transcribed into validation/ on 21 Dec 2026, corrected on 25 Dec 2026.
- [x] known-keys (17 Dec 2026): K3k of `targets/philip1638` (Philip IV to Siruela, 20 Nov 1638, same Genoa family, 219
  rows) lists 205 = haciendo with source C06, which its header gives as values learnt on the pairs 151/150 (not re-derived
  here), so [haciendo] has support outside the sense; 197 is not in K3k and stands unvalued in 3594,312 too (philip1638
  NOTES, l. 61 of its transcription). The six key sets K3-K3f of this folder are the same series. The Rome embassy keys of
  Philip IV (1643-45) have another nomenclator (philip1638 known-keys step). Erratum from philip1638: 97 = camino in
  `key_K3f.tsv` is 94; not used in 156.
- [x] print (17 Dec 2026): web search for an edition of Siruela's Genoa letters of 1638 (Spanish and Italian titles; and
  scienceblogs.de, cryptiana): none found; catalogue 755 and the PARES record are the only descriptions known. Tomokiyo's
  and Lasry's lists were not searched page by page.
- [x] key-rebuild (17 Dec 2026): 197 and 205 occur once each in 156, so no rebuild from the cipher can value them; 205 comes
  from K3k and from the plain copy 3594,153, and 197 only from 153 ("Don Fran. de Mlo", probable). No other unread group.
- [x] retry (17 Dec 2026): the two unread groups and the probable words regraded with K3k. 205 now has a key value
  (haciendo) but stays restored here until the source of K3k's C06 value is confirmed to be independent of this letter;
  197 has none. The five probable words ({marqués}, {aquí}, {quien}, {instancias}, {faltando}) are questions of the sign
  or the sense, not of the key, so no key change moves them. Next, outside the key: transcribe the plain copy 3594,153
  into `validation/153_plain.txt` (PARES 403 to curl, 429 in Chrome on 17 Dec 2026) and commit the sheet G corrections,
  then apply answer 1 of the last section (93 of 94).

## Sign check G, 18 Nov 2026

Level sought: "AI decipherment, human-checked on a sample of signs" (`outcome.sign_check`; files in `sign_check/`). It checks
how signs are written, not the key or the reading, and it changes neither the class nor the read share.

**Who did what.** The checker is Brice Dudout, the contributor of this reading (a project member, not an independent reader).
He answered blind: one boxed sign per question, shapes cut from sure words of the same letter, plus "none / other shape",
"illegible" and "not a sign"; no value, gloss or word shown. An AI model (Claude Opus 5.5) wrote the rule, chose the signs by
it, cut the thumbnails, built the sheet, scored the answers and interpreted the two free-text remarks. The answer key stays
private; its content for each question is in `sign_check/sheet-G-results.tsv`. No image or thumbnail is committed.

**Rule** (fixed on 18 Nov 2026 before the answers; written in French in our files and **not hashed**; given here in English):
1. one sign per unmarked word whose departure from the key may come from the transcription (municiones, fuese), and per
   marked word whose mark may fall on the image ({me});
2. the two hooked-looking 86s (aquí, quien), each shown with plain 86s;
3. a sign the reading leaves out (the 8 of L01); a digit on which a value missing from the key depends (2nd digit of "17/12",
   L08; 3rd digit of 205);
4. the only rare sign on which a sure word depends (ß' = f, once: "ofrecían");
5. two controls with a known answer, in sure words, on the same shape families as the targets of item 1 (the i of "it" in
   cumplimiento; the o of "on" in respondido);
6. no question on normalised spellings, on code 197, or on the accent of 8̂ (clearly visible: a question of value, not shape).

**Answers.** `sign_check/sheet-G-answers.json`, exported 2026-11-18T11:51:38Z (SHA-256
5d64a54a4625579f63339179256cb1c69eb024b6c2e17a6f7c1052222aff005d). Controls 2 of 2. Nine target signs: 4 corrected ("ut" for
"it", municiones; the sign missing at the end of L04, fuese; "et" for "ot", me; 12 for 17, instancias); 4 as transcribed (both
86s are plain 86s, so the hooked-86 hypothesis is rejected and "aquí", "quien" are readings by the sense; 205 confirmed;
ß' is a sign of its own, f); 1 unresolved (the first sign of L01 is a barred 8, a sign with no value, probably a null). No
value of `key_K3f.tsv` is contradicted, and nothing was added to the key.

**Not yet done (18 Nov 2026; done on 25 Dec 2026).** What the answers contradict is to be recoded or marked in the reading first. The four corrections and the
new marks ({aquí}, {quien}, {instancias}, the barred 8) are applied in our local copy only; `transcription.txt`,
`decryption.txt` and `reading.md` here are unchanged. The published reading "con que tenía" should read "con {quien} tenía".
On the corrected local copy: 87 sure, 5 probable, 1 restored, 1 unresolved of 94 words (87/94 = 92.6 % sure; 92/94 read by
the sense).

**Limits.** One checker, inside the project. Two controls show little on their own. The signs were chosen because they were
doubtful: a diagnostic, not a sample of the text. No person has audited the model's part.

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

On the repository files: 94 words ("V. M." as 2), 89 certain, 3 probable, 1 restored, 1 unresolved: **89 of 94 = 94.7%**.
On proposed corrections from PR #710, which are absent from the filed transcription and reading (18 Nov 2026, after Brice Dudout's blind check of 9
signs and 2 controls): 87 certain, 5 probable ({marqués}, {aquí}, {instancias}, {faltando}, {quien}), 1 restored
([haciendo]), 1 unresolved (197): **87 of 94 = 92.6%**. Either way under the bar: class **read -> read in part**. The
comment of 18 Nov on #710 kept "read" by counting probable words as read (97.9%); that does not hold under the rule
of #728. One reviewer. `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

Floor for short texts (README, 19 Nov 2026): does not apply, 94 cipher words (the floor is for fewer than 40).

## Parallel plain copy 3594,153 (issue #2531, 16-17 Dec 2026)

Reported by Brice Dudout: AGS Estado leg. 3594 no. 153 (PARES 3586887, free reproduction) carries the text of 156 in plain
Spanish, signed Siruela, "Génova y Mayo 19 de 1638" (the PARES notice gives 25 May). It was read once on screen by an AI
agent for him, not blind and not compared with the image by a person. It was not checked by the reviewer: PARES answered
403 to curl and 429 in Chrome on 17 Dec 2026. It was found after the reading and played no part in building or testing K3f.

What 153 gives, at the same place of the same phrase, for the words of 156 that are not sure: aquí (l.4-5), quien (l.8),
instancias (l.6), faltando (l.7), haciendo (l.6, the only attestation of code 205), marqués (l.2: "el Marqués Pablo Gerónimo
Palavesin", with no "de Leganés"). Code 197: "Don Fran. de Mlo" (l.3-4), perhaps Don Francisco de Melo; abbreviated and
heavily inked, probable only. Word 40: the cipher of 156 gives "provisiones" (207 Ɉ yo x g 37 18 he l), 153 has "provisión".

How it is counted (answers of 17 Dec 2026 to the four questions of #2531):
1. A contemporary plain copy of the same letter is "the plain text beside it" of the read bar (README Conventions, 19 Nov
   2026): a word it gives at the same place, and that the signs do not contradict, is read. That makes **93 of 94 (98.9%)**,
   197 the one hole. It is applied only when (a) 153 is transcribed into `validation/153_plain.txt` with its PARES id and
   line numbers, and (b) the #710 and sheet G corrections are committed to `transcription.txt`, `decryption.txt` and
   `reading.md`. Until then the figure is 87 of 94 and the class read in part.
2. Word 40 stays sure: the key gives "provisiones" from sure signs, and the reading follows the cipher. The singular of 153
   is a copyist's variant, noted here; it is not a hole.
3. The series values ut = mu and in = pi are key values from the structure of the K3f series (in `key_K3f.tsv`, key
   validated on 160/159), not values taken from context: the words that use them stay sure.
4. [haciendo] becomes a sure word on 153 under answer 1 (code 205 = haciendo, from the copy), not {haciendo}.

The blind sheet of 16 Dec 2026 (4 of 4 controls; same reader as sheet G, who knows the reading) answered "hooked 86" for
aquí and quien and 17 for instancias, against "plain 86" and 12 on sheet G of 18 Nov. One reader giving two answers is not
counted either way; with 153 those words no longer depend on the sign. Two AI model readings of the same crops (Claude Sonnet and Claude Opus, 17 Dec 2026, issue #2624: blind to the reading, 4 of 4 controls each, brief hashed before the runs, hash kept by Brice Dudout) both give hooked 86 for aquí and quien and 12 for instancias. They are machine readings, not a human sign check, and are not counted; a human look at the hook against the hooked 86s of 158, 160 and 169 is still open.

Contamination: the letter has a plain copy of its time in the same bundle (`conditions.prior_solution`: in archive, found
after reading). The key was recovered here from other pairs and is unaffected; whether the reading still counts as a first
break is for the maintainer (`outcome.first_break`).

## Clear copy 3594,153

Written 21 Dec 2026. Corrected 25 Dec 2026: 153 confirms 90 words, not 92, and three differ (recount above); the recount is now applied.

AGS Estado leg. 3594 no. 153 (PARES 3586887) is a letter entirely in plain Spanish, signed (Count of Siruela, "Genova y Mayo 19 de 1638"), with the same text as the cipher 156: the same two plain passages and, between them, the 94 cipher words in the same order. It is a parallel plain text of the same dispatch, not a desk decipherment of 156 (nothing on the sheet ties it to one). It is transcribed in `validation/153_plain.txt` (Opus reading, not blind; second reading by Fable, blind to the cipher; uncertain readings listed in its header) and aligned word by word in `validation/153_alignment.tsv`.

Result of the alignment: 92 of the 94 cipher words are confirmed by 153; 1 differs (no. 40, cipher "provisiones", plain "provision"; kept sure under answer 2 above); 1 stays unsettled (no. 29, code 197, "Don Fran[cis]co[?] de M[e]lo[?]", abbreviated under blotted ink). The six words the plain copy would settle (marqués, aquí, instancias, haciendo, faltando, quien) are read the same way by both readers. Method category of those six words: "read from existing decipherment"; no key value is taken from 153.

The recount to 93 of 94 (0.989) is reported but NOT applied. Under answer 1 above it applies only when the #710 and sheet G corrections are also committed to `transcription.txt`, `decryption.txt` and `reading.md` (condition (b)); this change does not do that. The figures stay as above and the class is unchanged.

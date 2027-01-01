# Coenraad van Beuningen to Gaspar Fagel, 23 May/2 June 1676

Status: read in part. The full text of the letters of June, September and November 1674 is known from their period decipherments; 545 of the 547 cipher groups of 1674 count as read, 517 by the key alone (counts below). The five letters of 1674 are read; the letters of June and October 1676 are read in part; **key recovered based on adjacent plaintext**. No earlier reading of
this letter was found in the sources checked, and it has no contemporary decipherment. The extent is **PARTIAL**: the
reading does not meet the repository's bar unconditionally.
Decipherment by **Feyseel Nur (with Claude and Codex)**; added 5 October 2026.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

30 December 2026: the letters of 19 June, 11 September and 27 November 1674 set to read by the rule of issue #4889 (words written over the cipher at the time, or given by a clear copy of the same message, count).

## Document and key

Coenraad van Beuningen, Dutch envoy in London, wrote to Gaspar Fagel from
Westminster on 23 May/2 June 1676. Nationaal Archief **3.01.18, inv. 249,
scans 131–132** holds the letter: 131R, 132L and 132R. There are **278 cipher
tokens** among clear Dutch passages. A braced spelling counts as one token;
clear text, insertion brackets and superscript endings add no tokens.

The key was rebuilt from the clerks' interlinear glosses of sibling letters in
**inv. 248 (1675), 249 (1676) and 250 (1677)**. Thirty transcription TSVs are in
`transcription/tx/`. Some glosses are in a later hand, identified in
`evidence/ext2/hits.tsv`; they are not all contemporary clerk evidence.
The June letter itself has no contemporary decipherment. The historical
parallels below corroborate its subject, rather than provide its plaintext.

The system combines a homophonic letter table, colon-marked common words and
letter-prefixed numbers for an alphabetical Dutch nomenclator. Superscripts
add endings; a hyphen marks a compound prefix. Long s is transcribed `s`, not
`f`. The digit correction `z108` → `z103` is recorded in
`evidence/ext/digit_checks.tsv` and applied to the June transcription.

## Reading

`reading.txt` keeps the line labels, clear passages and deciphered stretches.
Question marks mark inferred readings; square brackets retain unresolved text
or an editorial explanation. Spacing and grammatical expansions are editorial.

> … op 't Subject van 't MY aen-gebracht dessein op den BRIEL ende HELLEVOET …

The French *dessein* concerns Den Briel and Hellevoetsluis. Du Plat and two
Frenchmen are to cross to Bruges to hire, or buy, bylanders. Du Plat has obtained
a pass for **Thomas Straught** and a party of men; the number of men is uncertain.
The English soldiers are to remain unaware of the plan until they cannot turn
back. Van Beuningen distrusts the informer. He pays an uncertain sum through a
burgher who must refund it if the information proves false.

> Du PLATT heeft ondertusschen EEN pas voor EENEN THOMAS STRAUGHT … afgehaelt …

He recommends secrecy and considers asking Brussels to arrest Du Plat with
the two Frenchmen at Bruges. Amsterdam rumours already concern orders against
the plan and the possible detention of the fleet under Bastiaensz.

The States General's secret resolution of **26 May 1676** summarises Van
Beuningen's cipher letter of **19 May**, an earlier letter. *Calendar of State
Papers Domestic, 1676–7*, **SP 29/381 no. 168**, mentions “Capt. Plat ... against
whom the States have published a placart”. This supports the historical setting;
it does not independently settle the June codes or the informer's truthfulness.

## Corrections and uncertainties

| Code | Reading and evidence |
|---|---|
| o177 | **ondertusschen**, not *onder anderen*: inv. 248 scan 313R has the same `54: o177` construction. |
| n155 | **genomen**, hence `74:-n155` = **op-genomen**; inv. 250 scan 305L has a later-hand *genoomen*. Excluding that hand removes one token from strict coverage. |
| z108 → z103 | **Zee**, after the digit correction; twice glossed on inv. 249 scan 142R. |
| b386 | **brengen**; the 272L *bylegginge* attribution was a misread. |
| m161 | **mede** is attested in inv. 248 and 250, but “mede proeven … als woorden ende parolen” remains awkward. Attestation does not repair the syntax. |
| g121 | The retained **gemelte** is I. The glossed alternative **selve** is M; it is a different word, not evidence for *gemelte*. “Den selven” would be editorial inflection. |
| v274 | June **vernemen** is I and conflicts with **verwondert** on inv. 250 scan 103R. Neither reading resolves both passages. |
| t218 | The sum paid is uncertain. *Tweehondert* is an I proposal; hundreds elsewhere are written as a number plus `h165` **hondert**. |
| 63: | Two M-quality *men* glosses do not erase the conflicting *can* gloss. |

The twelve residual I tokens are **c324, d210, e274, o211, p113, p122, s254,
t218, v111, v274, w141 and w204**. They propose, respectively, *consteren*,
*dertigh*, *engrosseren*, *onderrechten*, *parolen*, *participant*, *soecken*,
*tweehondert*, *vaertuyg*, *vernemen*, *geweten* and *woorden*. Each occurs once.
With *gemelte* retained, **g121 is an additional I token**. **s439** is unread,
in the **sup-** range; *sweeren* is not retained as a candidate.

Repository grades mean H = primary-key support, C = known-plaintext support,
M = uncertain, I = inferred. The historical key tables instead use H for a
sibling gloss and C for partly contextual spelling. Those bands are retained
as evidence history, not presented as repository-grade totals. There is no
primary key sheet here. `key/corrections.tsv` records the reviewed values;
`scripts/decode.py` applies them without overwriting the original tables.

## Measurement and controls

The Codex re-measure in `codex_review/review2.md` gives:

| Scenario | Strict H+C+M |
|---|---:|
| All gloss sources and our *gemelte* | **264/278 (94.96%)** |
| Excluding later-hand glosses, retaining *gemelte* | **263/278 (94.60%)** |
| Only if g121 is read as the glossed *selve* and the later-hand *genomen* is accepted | **265/278 (95.32%)** |

**Same-code direct gloss support is 241/278 (86.7%).** These are the review's
support measures, not a measured claim that 95% reads as coherent Dutch.
The twelve I tokens and s439 remain even in the conditional scenario, partly
clustered. The awkward *mede* clause and v274 conflict also remain.

The earlier blind-test accounting is corrected to **M 10/10, I 3/6** (one near
match and two misses among the I predictions). The key is **not cleanly blind**:
files already cite scan-128 glosses and `s250` was subsequently revised to `s258`.
`evidence/blind_test.tsv` preserves the comparison; the reviews explain its limits.

The shuffle control finds **93%** of spelled words of four or more letters Dutch,
against **1.2%** mean over **1,000 shuffled keys**, maximum **11.6%**. It tests
the spelling layer and includes a fixed list of names and historical spellings.
It does not validate inferred nomenclator values, syntax or sums. The recorded
result is retained; the word list is not included and the control has not been
rerun for this addition.

`evidence/ext2/RESULT.md` records an earlier upgrade claim. The second Codex
review supersedes its unconditional 265/278 and H claims. Both reviews are
preserved verbatim, including the first review's earlier counts and judgments.

## 23 Oct 2026: verification 3 (explicit-hole score)

The v3 sweep scored `reading.txt` as German (the text entry had no language; 0.528 explicit-hole), a false alarm. As
Dutch, with the line labels and the closing editorial-note lines cut, the body scores 0.872 explicit-hole (41/47
sentences, hole rate 0.048); plain 0.0 because the Dutch word list is modern and does not know 1676 spelling. The
entry now carries `language: nl` and `reading: june1676_reading.md` (the same text without line labels and notes) and keeps read.

## Read share over cipher words only (16 Nov 2026)

README Conventions now measure the read bar over the words written in cipher only. The reading puts spelled cipher
words in UPPER CASE but leaves code readings in lower case, like the clear text, so case does not separate them. Each
line of `reading.txt` was therefore aligned to its line in `transcription/june1676_tx.txt`, where the clear text is
between ~tildes~. The reading words that match the clear segments are clear, and the rest are cipher
(`research/reading_audit/r23_beuningen_split.py`, run from this folder). The clerk's interlinear insertions are text,
not holes. By the contributor's record:

- cipher words: 274 read; 3 unread (s439 `[...]`; t218 `[t218: som onzeker; tweehondert?]`; BR[U]GGE, a supplied
  letter); 12 inferred words marked (?), the twelve I tokens of Remaining gaps
- read share over cipher words: **0.946** (was 0.956, scored on `june1676_reading.md` whole, where the lower-case
  insertions `[ins ...]` and the struck-through note were counted as holes)
- whole letter with the clear text, not the measure: 0.973 on the same rules

The letter goes from read to read in part. The target was already read in part, and the token measure (264/278,
94.96%) is unchanged. Remaining gaps are unchanged.

## Verification 12 Dec 2026 (ajbeling, issue #1941)

AI agents compared lines 131R.03-131R.11 (36 tokens, plus the insertion over 131R.09) with the image; no person checked the images. No token disagrees and no transcription changes. Reporter notes: the last figure of z103 looks like this clerk's 3, which fits the recorded correction z108 -> z103 (the first table above; `evidence/ext/digit_checks.tsv` row 2); b387 touches the page edge and a second blind reader took the last stroke for a comma, b387 stays the likelier reading; a short dash follows the 40 in HELLE-VOET (131R.04) and is not kept in the braced run; v307 (not r) is confirmed by comparison with r157 and v511.

## The five letters of 1674 (25 Dec 2026, ajbeling with AI agents)

Inventory 247 of the same archive holds five letters from Van Beuningen to Fagel in this cipher, all of 1674. All 117
scans of the volume were looked at. The files are in `letters1674/`.

| letter | scans of inv. 247 | cipher groups | word given by the period text | by the key only | not read |
|---|---|---:|---:|---:|---:|
| Windsor, 9/19 June 1674 | 27R, 28L | 86 | 86 | 0 | 0 |
| 11 Sept 1674 New Style | 55R, 58R | 103 | 103 | 0 | 0 |
| Westminster, 17/27 Nov 1674, private letter | 83R, 84L | 58 | 56 | 2 | 0 |
| 27 Nov 1674, report of an audience | 78L-80L | 290 | 288 | 2 | 0 |
| Westminster, 4/14 Dec 1674 | 96R, 97L | 10 | 0 | 10 | 0 |
| together | | 547 | 533 | 14 | 0 |

A spelled word counts as one group.

**Counted on the key alone** (maintainers' count, 26 Dec 2026, from `period_readings.tsv` and the key files): a group counts only
when the figures as written give the whole word; differences of spelling and inflection are allowed, slips and codes written
without their letter are not. The values were partly taken from these same letters, so this shows what the key gives, not a test.

| letter | from the key alone | not given whole |
|---|---:|---|
| June | 77 of 86 (0.895) | *Arlinton*, *invlgers*, *Whllhamson*, *taem*, G.120 (*generael*), 511 twice, 116, 130 |
| 11 September | 97 of 103 (0.942) | 338, 511 twice, *afterblyven*, *ttil*, A.271 |
| 17/27 November | 56 of 58 (0.966) | *trotestbnsche*, E.162 (*Co: van Engelants*) |
| 27 November | 277 of 290 (0.955), 275 before 29 December | *desidereede*, *laer*, *Lociart*, *ol* twice, G.120 (*querelle*), *teiels*, *eel*, *eelnoghde*, S.338 (*strydende*), *geschiede*, *schrifselyck*, T.171 (*favoriseren*; the key has *traverseren*) |
| December | 10 of 10 | |

O.123 in the December letter is **offensie**: inv. 248 scan 160L has "V.511. O.123.
79: G.205." with *Vranckr. offensie soude geven* written above, the same phrase as in the December letter.

**Who read them first.** Fagel's office did, in 1674. A clerk wrote out the June and September letters in clear, and the two
fair copies are bound beside them (scans 26R and 27L; 56R to 57L). The two November letters have the words
written above the numbers. So these four are readings with a period decipherment, not solutions of ours. The December
letter has no words above its ten groups and no fair copy in the volume; we know of no earlier reading, and it is read here with this folder's
key. A pencil note on scan 27R says that the letter was copied for "den Heer Ranke" in September 1861; 55R has a similar note that is only partly legible. Ranke's
*Englische Geschichte* (1877 edition, vols. 5-8, searched as full text) names Van Beuningen in passing and prints
neither letter.

**How the copies test the key.** Before this work the key had never been tried on a letter with a full clear text. It was fixed (this folder's
key with its glosses, as in `wainut/check.py`), and the two transcriptions were settled on the image, before the
June and September letters were decoded. Of 189 groups the key gives the clerk's word for 132, another word for 9 and
nothing for 48. A thousand keys with the values shuffled inside each table give 1.4 on average and at most 10. One
limit: the agent that ran the test had already seen the clerk's copies at page size, but built neither the key nor its glosses.

**What the letters add to the key.** `letters1674/key_1674.tsv` lists 216 codes and colon words with their witnesses, 104 of
them without a value here before. `letters1674/letters_1674.tsv` gives twelve letter numbers that the table lacks:
8 e, 11 y, 13 i, 16 and 17 o, 39 d, 43 f, 52 i, 54 k, 91 y, 93 w, and since 29 December 60 l. The number 52 is **i**, not h as proposed in the
WAINUT table: *die, hier, niet, is* (June), *is* (inv. 250 scan 103R). 51 stays **h**; the one place
that wants i (*Williamson*, 27R) is the writer's slip. The 1676 letter does not use 52 and nothing in it changes.
`letters1674/glosses_1675_77.tsv` adds 90 further values from glosses in inv. 248–250, found while looking for the codes the
1676 letter lacks; one reader read them once. One published value is corrected there: C.136 is *cederen* (inv. 249 scan 242L,
inv. 250 scan 25R); the *comen* of inv. 249 scan 142R is a 136 without its letter, meaning K.136.
On the six pages with readings that WAINUT transcribed, the additions raise the groups decoded in full from 167 to 191 of 210, and the new words fit:
"in den staet in de welke sy syn geweest voor den oorlogh souden wesen HERSTELT", "geen resolutie WAS nogh by den staet
voor AF genomen KONDE", "SUCCES vande WAPENEN op frontieren van Duytslandt".

**How the cipher works.** Each letter of a spelled word is a number below 100, and most letters have several numbers.
A number below 100 with a colon is a whole common word. Everything else is a capital letter and a number from a word list in
nearly alphabetical order. One line of the June letter, scan 27R line 15:

| written | meaning |
|---|---|
| V.536. | vrundschap (friendship), from the word list |
| *van* | in clear |
| 511. | Vranckryck (France); the V is left out here, elsewhere it is V.511 |
| *ende t' pousseren van een prompte* | in clear |
| V.519. | vrede (peace) |
| *de* | in clear |
| F.160. M.116. | Fransche maght (French power) |

A spelled word from the same letter: 49,52,40,78 = h, i, e, r = *hier*.

**What was happening.** England had left the war against the Dutch by the Treaty of Westminster in February 1674, and
the Republic was still fighting France. Van Beuningen was in England to win Charles II over, or at least to keep him
from helping Louis XIV. In June he reports that Arlington and Williamson admit how strong France is but draw from it only
the need for a quick peace. In September he weighs whether Parliament will meet and what could be hoped from it. In
November he gives Charles II's words in audience: the King "was not free in regard to France, and his honour and word
bound him". The private letter of 17/27 November passes on what he thinks the Duke of York wants. In December he
names the Duke as the chief obstacle. All of this is from the letters themselves, apart from the treaty, which is
common knowledge; why the clerk's fair copies were made is not recorded.

**How it was done.** AI agents (Claude Opus 5.6) transcribed all 547 groups twice, each without sight of the other or of
a decode. The two versions differed in about twelve real places, which were settled on the image first. The second agent then compared every
period word with the clerk's copy or gloss and recounted the groups with its own script. No person has checked the images. The
clear text was transcribed once and checked only where a cipher passage led to it. Rebuild the counts, the decodes and the test with:

```
python3 targets/beuningen1676/letters1674/check.py
python3 targets/beuningen1676/letters1674/check.py --before
```

**Where the figures and the word differ.** The readings give the word; the decodes in `letters1674/decryption/` keep what
the figures spell. June: *Arlinton*, *invlgers*, *h* (Heer), *Whllhamson*, *taem* (tael), *spreekt*, *dvs*. September: *ttil*
(stil), *wt putten*, *afterblyven*. 17/27 November: *maestright*, *afbreck*, *trotestbnsche* (Protestantsche). 27 November:
*desidereede*, *laer* (daer), *Lociart* (Lockhart), *ol* (om), *schrifselyck*, and 60 for n in *een* and *d'een noch de andere*.
In September 338 stands where the clerk first wrote *Religie*, then *propositie*, struck both and put *Staet* in the margin.

**Two more groups of 27 November (29 Dec 2026, dudout with AI agents).** This completes Andrew Beling's work above; the
transcription, the key and the reading are his. We looked again at the fifteen groups that the key did not give, on the
archive's full-size images of scans 78 to 80. Two close, thirteen stay.

- **60 is l.** The figure had no value. The words of the time show it twice in this letter, *als* {27,60,83} (79R.07) and
  *schriftelycke* (79R.01), and the clerk's *Hellevoet* on inv. 249 scan 121R has it too (there read "60 or 58"). It is the last number of the l slot, 56 to 60;
  m begins at 61. This gives *als*. In *een*, *d'een noch* and the group glossed *met* the 60 is just as clear on the page and
  the word wants another letter, so these stay slips of the writer.
- **80L.04 has 86', not 86:** (*van*). A raised apostrophe follows the figure, as after 87 on 79L.23 and 79R.15, where the word is
  *t'*. So it is the letter 86, t, and the group gives *t'* ("t' geen daer tegens"), the word written above it.

The other thirteen are written as they were transcribed. The letter of G.120 (*querelle*) on 79L.06 looks more like a q than the g's of the
same page, but Q.120 would rest on this one gloss, so it stays open. The letter of 11 September was gone through in the same way:
all six groups are written as transcribed, and its count does not change. A second AI agent copied the lines with these two signs, and
others, from the image, without the key, the glosses or our reading. It read every 60 as 60, and after the 86 a raised apostrophe, with a colon or a
comma below it that it could not tell apart. No person has checked the images.

## Recount of the letters of 1674 (29 Dec 2026)

Daniel Bourdeau decided in PR #4889 that a word spoilt in the cipher counts as read when it is written over the cipher or stands in a clear copy of the same message. The 30 groups that the key alone does not give are listed one by one in [letters1674/clear_words.tsv](letters1674/clear_words.tsv), with the word of the time and where it stands.

| letter | by the key alone | with the words of the time | where they stand |
|---|---:|---:|---|
| June | 77 of 86 (0.895) | 86 of 86 | the clerk's clear copy of this letter, 26R and 27L |
| 11 September | 97 of 103 (0.942) | 103 of 103 | the clerk's clear copy of this letter, 56R to 57L |
| 17/27 November | 56 of 58 (0.966) | 58 of 58 | above the groups |
| 27 November | 277 of 290 (0.955) | 288 of 290 (0.993) | above the groups |
| December | 10 of 10 | 10 of 10 | none, and none needed |
| together | 517 of 547 | 545 of 547 | |

- **The clear copies are of the same letters.** They are bound beside them, and they have a word for each of the 86 and 103 groups, in order, within the same clear text (`period_readings.tsv`). One small difference is noted in the September reading (*voor*, in the copy only); it touches no counted group.
- **Two groups of 27 November stay holes**, although a word stands above them. Over 79L.07 is *met*, but the figures spell *teiels* and our reading has *tegens*. Over T.171 on 79R is *favoriseren*, where the key has *traverseren*, glossed so on 79L; the word above may be a guess.
- **The figure 60 and the apostrophe of 80L.04** ("Two more groups of 27 November" above) matter only for the count by the key alone. *Als*, *schriftelycke*, *een*, *d'een noch* and *t'* are written above their groups, so the second count does not depend on them.
- No image was opened for the recount. `python3 targets/beuningen1676/letters1674/recount.py` makes both counts. The letters of 1676 have no words of the time and are not concerned.

## The 1676 letter, looked at again (25 Dec 2026)

Its text, key and count are left as they were: 274 cipher words marked, 12 of them inferred, 3 unread, 0.946 (the count
script is `research/reading_audit/r23_beuningen_split.py`). Three of its published glosses may read differently, but a blind
check did not bear that out, so they stand as doubts, listed below.

The letter stays **read in part**. The repository's rule of 19 Nov 2026 counts only sure words, and besides the inferred
ones sixteen groups rest on context without a gloss: a125 *abuseren*, a172 *Admirael*, b259 *bestaen*, i169 *indien*, k101
*keeren*, p112 *papier*, p128 *paspoort* (twice), p129 *passeren*, r452 *restitueren*, t139 *toeleg* (three times), v307
*verseeckeren*, v477 *voorkominge* (twice). Counted as open, they and the inferred words bring the share to about 0.89.

**The blind check of three glosses.** An AI agent that had seen neither reading was given fourteen unlabelled full-size
crops: nine glosses of the three codes and five controls. It read the controls *macht* and *alliantie* rightly, *goede* as
*goeden*, and missed *vrede* and *vigeur*. Of the three codes it confirmed neither the published reading nor the proposed
one. The test is weak, since it missed two controls and the crops were cut close, but it is no confirmation.

## A letter of October 1676 (added 26 December 2026, ajbeling with AI agents)

One of the unglossed siblings listed under Remaining gaps: Van Beuningen to Fagel, Westminster, NA 3.01.18 inv. 249 scans 254R to 256L, in his own hand. The page has a later pencil note "Dat.. Octob 1676"; the dossier gives 30 October 1676. The cipher is on 254R and 255L only: **35 cipher words**. Nothing is written above them, and we know of no clear copy or earlier reading. The files are in `letter_1676-10-30/`.

**It is read in part: 31 of 35 words (0.886).** 29 come from the key of this folder as it stood; two need a code added now from period glosses in sibling letters (`key_additions.tsv`): **C.349 continueren** (inv. 248 scan 161L, one witness) and **E.169 het Parlement** (inv. 249 scans 252L and 245L, inv. 248 scan 89R, inv. 250 scan 305R). The four others:

- *querelle*: the figures give *quepelle*, with a clear 75 (p) where r is wanted. One wrong figure of the writer; with it the count is 32 of 35 (0.914).
- **V.495**, twice, has no gloss on any page searched. We propose *voorspoedigh*: the word list has V.493 *voorslagh*, V.494 *voorslagen* and V.503 *vorderen* around it, the letter has it once plain and once with *heit* written above, and both sentences ask for it. **This is a proposal, not a reading, and it is not counted.** If it were accepted, the letter would stand at 34 of 35 with the slip.
- **R.517** is open. It stands just before R.519 *ruine* and R.520 *ruineuse*, so perhaps *ruineren*; one sentence is no proof.

Two of the words read have a figure that is doubtful on the image: G.270 (the last figure looks like an a; *groote*, and "al te groote progressen" is glossed in full on inv. 248 scan 161L with the same code) and E.169 (thin second figure). Without these two the image alone gives 29 of 35.

**What it says.** Charles II will support the allies only when their affairs go so badly that the Spanish Netherlands are in danger. When things go well, the English wish the war to go on, so that the mainland wears itself out and "this kingdom overflows with luxury". The King is milder than Parliament. The one advantage to be had from England is that France has the more reason to want peace.

**How it was done.** An AI agent transcribed the two pages; a second one copied the numbers without sight of the first copy or of a decode and found the same numbers, with the doubts listed. A third looked at both pages again when the files were made and corrected two clear words (*al te*, *derselver*). No person has checked the images. `python3 targets/beuningen1676/letter_1676-10-30/check.py` gives the decode and the count.

## Transcription doubts
- Hoff, last two signs (247 28L.13) - read: 42,43; checked: image, clerk's copy, decode (*hof_* before 43 had a value); evidence: blotted, the clerk writes Hoff
- G.120 (247 28L.07) - read: g120; checked: image, clerk's copy, key, decode (gives *geen*); evidence: the figure is a 2, the clerk writes *generael* (G.170 in the key), so a slip of the writer
- P.126 (247 28L.01) - read: p126; checked: image, clerk's copy, decode (no value before); evidence: figures written over others, the clerk writes *partyschap*
- A.271 (247 58R) - read: a271; checked: image, clerk's copy, decode (no value for A.271 before); evidence: an open a or o with a tail; the clerk writes *opiniatreren*, which is O.271 on 55R, so O is meant; not used for the key
- 511, 116, 130, 338 without their letter (247 28L, 55R) - read: V.511, P.116, N.130, S.338; checked: image, clerk's copy, decode (the full codes give the clerk's words); evidence: the same words stand beside the full codes elsewhere
- G.120 glossed *querelle* (247 79L.06) - read: q120; checked: image, gloss, decode (G.120 gives *geen*); evidence: this secretary writes G and Q alike, G.120 is *geen* elsewhere
- 87,41,52,40,60,83 glossed *met* (247 79L) - read: as written; checked: image, gloss, decode (*teiels*); evidence: the figures give t, e, i, e, l, s with the key, the gloss says *met*; read *tegens* (60 for 66 is this secretary's slip in *een* on the same page; 52 for a g is open); not used for the key
- P.169, glossed *parlement* (247 83R) - read: p169; checked: image, gloss, decode; evidence: P.169 is glossed *parlement* on inv. 250 scan 305R too, although the word is usually P.116

- M.161 (1676 letter, 131R.19) - read: *mede*, as published; checked: image, decode, blind reading; evidence: one agent read the glosses as *meer* on inv. 248 scans 214R (twice), 311R (three times), 312R and inv. 250 scan 105R, which would give "meer proeven ... als woorden ende parolen"; the blind reader read neither word (*midelen* on five crops, *vreeden* and *vreden* on 214R), low confidence throughout; open
- G.121 (1676 letter) - read: *gemelte*, as published, inferred; checked: image, decode, blind reading; evidence: the gloss on inv. 250 scan 104L was published as *selve*; two agents read it as *geene* ("de naem vande geene op den welcken het pas staet"), the blind reader could not read it; open
- V.274 (1676 letter) - read: *vernemen*, as published, inferred; checked: image, decode, blind reading; evidence: the gloss on inv. 250 scan 103R was published as *verwondert*; two agents read it as *vernemen*, which would remove the conflict, the blind reader read *Nederlands*; open
- G.270 (October 1676, 254R.29) - read: g270; checked: image, decode, blind copy; evidence: the last figure is written like an a; "groote progressen" is glossed over the same code on inv. 248 scan 161L
- E.169 (October 1676, 255L.10) - read: e169; checked: image, decode, blind copy; evidence: the second figure is thin; E.163 (the King) is excluded by the sentence, which sets the two against each other
- R.534 (October 1676, 255L.05) - read: r534; checked: image, decode, blind copy; evidence: the key of the letters of 1674 has *rycken*; period glosses on inv. 250 scans 304R and 305L and inv. 249 scans 250R and 252R have *Ryck*, which the sentence wants ("om dit Ryck")
- 76,25,10,75,9,56,57,10 (October 1676, 255L.08) - read: as written, *quepelle*; checked: image, decode, blind copy; evidence: the 75 is clear; *querelle* is meant

## Remaining gaps
- 1676 letter: twelve residual I tokens (c324, d210, e274, o211, p113, p122, s254, t218, v111, v274, w141, w204), plus g121 when *gemelte* is retained, and unread s439 - blocker: no-key-material; context and alphabetical position do not establish these readings, and s439 lies in the sup- range. A gloss of the same code in another letter would settle each. Searched on 25 Dec 2026 on full-size images, code by code, without finding a further gloss of any of them (nor one of the twelve codes of the next item): inv. 248 scans 5, 29–31, 34, 89, 136–139, 159–161, 167–169, 183–184, 202–203, 214–216, 225–227, 292–293; inv. 249 scans 207, 241–245, 250–252, 260, 264–265, 302–303; inv. 250 scans 11–12, 20, 25–27, 57–59, 92–94, 100–101, 103–104, 121, 124, 138, 140, 142, 144, 148, 304, 306. Glossed letters on other scans of inv. 248–250 and in later volumes were not searched for them.
- 1676 letter: sixteen tokens of twelve codes read from context without a gloss (listed under "The 1676 letter, looked at again") - blocker: no-key-material; the same kind of gloss would settle them
- 1676 letter: the glosses of m161, g121 and v274 in doubt (see Transcription doubts) - blocker: illegible; a reader who knows these secretaries' hands has to look at inv. 248 scans 214, 311, 312 and inv. 250 scans 103–105
- October 1676 letter: V.495 (two words) and R.517 (one word) - blocker: no-key-material; a gloss of either code in another letter would settle it. Searched without finding one, on the glossed pages: inv. 248 scans 29, 31, 34, 89, 136, 139, 160, 161, 168, 169, 183, 202, 203, 215, 216, 225, 227, 292, 293, 311-313; inv. 249 scans 242-245, 250-252, 260, 264, 265, 302, 303; inv. 250 scans 11, 26, 27, 57-59, 93, 94, 101, 103-105, 121, 124, 138, 140, 142-144, 148, 304, 305. Other glossed letters of inv. 248-250 were not searched for them
- October 1676 letter: the wrong figure in *querelle* - blocker: needs-physical-access; the slip is in the letter itself, only another copy or a draft could show the right figure
- Unglossed siblings: inv. 249 (1676) scans 118, 218–219; inv. 250 (1677) scan 86; inv. 248 (1675) scans 190, 238–239 - blocker: no-key-material; inventoried and still workable with the reconstructed key, without a complete reading claimed here

## Escalation
- [x] siblings: all 117 scans of inv. 247 looked at on 25 Dec 2026, five letters read (`letters1674/`); inv. 248–250 inventoried in evidence/inv_notes.txt; thirty glossed transcription files compared; the unglossed siblings above remain workable
- [x] clear-pages: the inventory distinguishes glossed and unglossed letters; no contemporary decipherment accompanies the June letter
- [n/a] known-keys: no primary key sheet is identified in these records; the working key comes from the sibling glosses
- [x] print: the 26 May secret resolution and CSPD SP 29/381 no. 168 corroborate the subject; neither is a decipherment of this letter
- [x] key-rebuild: May, November and cross-year glosses extend the three tables; later hands and conflicting readings remain distinguished
- [x] retry: the second Codex review re-tokenizes 278 positions and compares three strict scenarios; unresolved codes and sense remain explicit

## Sources and reproduction

- Nationaal Archief [3.01.18 inv. 249](https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/249), scans 131–132; gloss sources also in [inv. 248](https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/248) and [inv. 250](https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/250). Individual scan and line references are in transcription/tx/ and evidence/ext2/hits.tsv.
- States General, secret resolution, 26 May 1676, summary of the cipher letter of 19 May.
- *Calendar of State Papers Domestic, 1676–7*, SP 29/381 no. 168, Capt. Plat and the States' placard.
- Lead image: **Nationaal Archief, 3.01.18, inv. 249, scan 131 (CC0)**.

Run from the repository root:

```
python3 targets/beuningen1676/scripts/measure.py
python3 targets/beuningen1676/scripts/decode.py
python3 targets/beuningen1676/scripts/decode.py --exclude-later
python3 targets/beuningen1676/scripts/decode.py --selve
python3 docs/_check_profile.py --measure targets/beuningen1676/transcription/june1676_tokens.txt
python3 docs/_check_profile.py beuningen1676
python3 docs/_check_writeup.py beuningen1676
python3.14 targets/beuningen1676/scripts/build_site.py
```

The optional control requires `BEUNINGEN_OPENTAAL=/path/to/opentaal.txt` when
running `scripts/control.py`. No dictionary or manuscript images other than
the lead crop are included. No DECODE record is identified for this letter.
No verified correspondent portrait is available among the existing site assets.

## Contribution by WAINUT (21 Oct 2026)

WAINUT (a Dutch AI company, https://github.com/WAINUTAI) applied the key of this folder to the unglossed siblings
listed under Remaining gaps: inv. 248 scans 190 and 238–239, inv. 249 scans 118 and 218–219, and inv. 250 scan 86.
The key, the glosses and the June reading are this folder's, and nothing above is changed. This section adds transcriptions
and decodes of those pages, a calibration on scan 131R, a shuffle control, and a few letter numbers that
`key/key_letters.tsv` lacks. The files are in `wainut/`. No complete reading of any page is claimed.

**How the work was done.** The number groups were transcribed from crops of the NA scans by Google Gemini
(gemini-4-argon), in the token convention of `transcription/june1676_tx.txt`. Decoding, controls and analysis were
done with AI language-model agents. On every page for which a reading is given below, the cipher tokens were checked
by eye on the NA scans in two separate passes. The 15 resulting corrections are listed with their basis in
`wainut/corrections.tsv` and are applied in `wainut/transcription/`. The clear text in those files is the model's
transcription and was not proofread in full. Inv. 249 scan 219 was not checked by eye.

**Keys.** Key A is `key/key_letters.tsv`, `key/key_words.tsv` and `key/key_codes.tsv` with `key/corrections.tsv`,
as `scripts/decode.py` applies them: 76 letter numbers, 39 colon words, 62 codes. Key B adds every code and
colon-word gloss in `transcription/tx/*.tsv` (tokconf H or M) and `evidence/ext2/hits.tsv`. Where glosses differ,
the most frequent wins (H counts twice), and key A wins where both have a value. That gives 51 colon words and 432
codes. Key B contains no value of ours: it is this folder's gloss transcriptions, used as a key. None of the pages
below is among the gloss sources. Some key-B values used below rest on a single witness: g120 *geen* (249 scan 121R,
M), t178 *treden* (248 scan 313L, M), s105 *salveren* (249 scan 165L, M), c302 *conquesten* (249 scan 279L, H), and
v204 *vergaderen* and v493 *voorslagh* (only 250 scans 304R–305L, the later hand).

**Calibration on 249 scan 131R.** Of the 109 cipher tokens of 131R in `june1676_tx.txt`, the model transcription
has 101 identical (92.7%). The differences are three wrong digits (b387 as b389; 81 as 82 and 47 as 42 in one
group) and four grouping slips. With key A, 101 of the 109 decoded tokens are identical. Key B decodes 107 of the
model's 108 tokens, and the text agrees with the reading above apart from those slips.

**Coverage and control.** Coverage counts the cipher tokens that the key decodes completely. Control T scores the
key-B decoded runs by their mean log-probability per character under a character 5-gram trained only on clear text
(the clear passages of these pages and of `june1676_tx.txt`, and the glosses in `transcription/tx`). The real key B
is compared with 200 keys whose values are shuffled within each table (seed 1675). The columns count the shuffles
that score as high as the real key: whole key; colon words and codes only (letter table kept); letter table only.

| NA 3.01.18 | letter | key A | key B | T: whole key | codes only | letters only |
|---|---|---:|---:|---:|---:|---:|
| 249 scan 131R (calibration) | 23 May/2 June 1676 | 107/108 | 107/108 | 0/200 | 35/200 | 0/200 |
| 248 scan 190R | 4/14 June 1675, clerk copy | 25/34 | 27/34 | 0/200 | 13/200 | 0/200 |
| 248 scan 238R, last three lines | 10/20 Aug 1675, clerk copy | 11/19 | 15/19 | 1/200 | 50/200 | 0/200 |
| 248 scan 239L | same letter | 70/119 | 97/119 | 0/200 | 0/200 | 0/200 |
| 249 scan 118R | 12/22 May 1676, autograph | 1/3 | 1/3 (2 partly) | too short | | |
| 249 scan 218R | 9 Oct 1676, autograph | 9/23 | 18/23 | 0/200 | 4/200 | 0/200 |
| 249 scan 219L | same letter, end | 1/6 | 1/6 | 94/200 | 104/200 | 200/200 |
| 250 scan 86L, top | 20/30 Mar 1677, clerk copy | 6/12 | 9/12 | 0/200 | 2/200 | 3/200 |

The codes-only column is weak even on 131R (35/200), where the reading is established: a model trained on glosses
gives any shuffled Dutch word a fair score. It therefore says little about the nomenclator values. The evidence for
those is that they are glosses of the same codes in sibling letters.

**Readings.** CAPITALS come from the key (key B), `[x123]` and `[NN:]` are codes that key B lacks, `?` is a letter
number not in `key_letters.tsv`. Superscript endings are left out. Clear text is the model's transcription. The
English gists are our interpretation across the gaps.

- **248 scans 238R–239L, Sondley near Windsor, 10/20 Aug 1675.**
  > ende de wyle ik seide DAT DAER IN HAER HO: MO: NIETS [v270] soo [l119] DE FRANSCHE [i216] OP HET [b160] VAN
  > CONQUESTEN IN DESE OORLOGH GEDAEN en … SOO VRAEGHDE MY SYNE MAYT OF HAER HO: MO: SOUDEN [w182] [a363] EEN VREDE
  > MET EEN GENERALE RESTITUTIE VAN ALLE het GEOC?UPE?RDE IN DEN OORLOGH daer op ik geantwoordt heb, dat DAER TOE
  > GEEN RESOLUTIE [91:] NOG? BY DEN STAET VOOR A? GENOMEN ??NDE maer DAT HAER HO: MO: IN ALLE [g200] GEEN VREDE
  > KONDE MAECKEN ten zij HAERE GEALLIEERDEN IN DEN STAET in de welke SY SYN GEWEEST VOOR DEN OORLOGH SOUDEN WESEN
  > [h149] ENDE DAT INDIEN SYNE MAYT DE [p266] VAN EEN GENERALE RESTITUTIE BY VRANCKRYCK ??NDE UYT [w159] HET E?N
  > GROOTE PAS TOT DE VREDE scheen TE SULLEN SYN … ENDE TE [w154] DAT DEN OORLOGH OP DIE UOET [66:] [t124] WERDEN
  > soo DAT de REPUGNANT?E DIE DESE VOORSLAGH VOOR DESE in de GEEST VANDE CO: heeft gevonden DOOR DE [v153] sedert
  > IN de SAECKEN VOOR [v110] ?T [s418] VANDE [w121] OP FRONTIEREN VAN DUYTSLANDT scheint eenigermate opgeheven

  Gist: Charles II asked whether the States would [accept] a peace with a general restitution of everything
  occupied in the war. Van Beuningen answered that no resolution had yet been taken, but that the States could make
  no peace unless their allies were restored to their pre-war state; if the King obtained a general restitution
  from France, that would be a great step towards peace. The King's earlier repugnance to the proposal seemed
  somewhat removed since [events] on the German frontiers. On 239L the whole-key and the codes-only shuffles both
  give 0/200.
- **248 scan 190R, 4/14 June 1675.**
  > MAER DAT MEN sich NIET MOST ILATTEREN DAT sijn Majt. soo LANGE de FRANSCHE [c104] [r173] SOUDEN SYN SIGH DAER
  > OVER IN OORLOGH SOUDEN ?NLATEN TEGENS [d219] dewijle SYN EER NOGH DEN [f114] [g140] VAN SAECKEN HEM [s426] NIET
  > TOELIETEN

  Gist: one should not flatter oneself that the King would go to war against the French over the Spanish
  Netherlands, since neither his honour nor the [...] of [his] affairs would allow it. ILATTEREN is *flatteren* if
  the first number is 42 (f), as the scan may allow; the transcription keeps 12. d219 is uncertain in its last
  digit (d214 is *deselve*).
- **249 scan 218R, 9 Oct 1676.**
  > aen des Coninghs [g169] OM UAN NUW AF te TRACTEREN over de [a312] met HAER HO: MO: hebbende de Heer Williamson
  > mij gesegt dat hij geloofde, men soude met WERCK kunnen TREDEN als ik LAST SAL HEBBEN ende is apparent dat de
  > [v452] van die SAECKE sal helpen [f105] [s357] RESOLUTIE van den RUPTURE met VRANCKRYCK … gedaghten sijn SYN
  > PARLEMENT te VERGADEREN

  Gist: Williamson said work could start once Van Beuningen had instructions; the matter would help towards a
  resolution for a rupture with France; the King intends to convene Parliament. TREDEN and VERGADEREN rest on
  single witnesses (above).
- **250 scan 86L, 20/30 Mar 1677.**
  > nodigh was DAT HAER HO: MO: OP EAN [r173] VOET DAER OVER met [s489] [c240] … om de SPAENSCHE NEDERL. te SALVEREN

  Gist: to speed the peace the States would have to [come to terms] on a [...] footing; the King would then do his
  best to save the Spanish Netherlands. `{10,4,65}` gives *ean* because 4 = a in the table; the sense wants *een*.
  r173 is also open on 190R.
- **249 scan 118R, 12/22 May 1676.** "van de DESSEYN op de BRI?L ende HELLEUO?T": the plan against Den Briel and
  Hellevoetsluis of the June letter. The third number of the Briel group is overwritten and uncertain.
- **249 scan 219L.** One of six tokens decodes and the control shows no signal (94/200). We could not decode it
  with this key.

**Open codes** (not in key B; `wainut/check.py` section 6): 190R c104, r173, d219, f114, g140, s426; 238R v270,
l119, i216, b160; 239L w182, a363, 91:, g200, h149, p266, w159, w154, 66:, t124, v153, v110, s418, w121; 218R
g169, a312, v452, f105, s357; 86L r173, s489, c240; 219L v517, c344, z1, v531, k143.

**Letter numbers not in `key_letters.tsv`** (proposals for you to judge; not used in the decodes above):

| number | value | where (eye-checked pages) | fits the slot order of the table |
|---|---|---|---|
| 8 | e | 239L *geoccupeerde*, *een*; 118R *Briel*, *Hellevoet* | yes (e = 6–10) |
| 13 | i | 190R *inlaten*; 239L *repugnantie* | yes (i = 11–15) |
| 35 | c | 239L *geoccupeerde* | yes (c = 32–33) |
| 43 | f | 239L *vooraf genomen*; also `{43,86}` before s418, unclear | yes (f = 42) |
| 52 | h | 239L *nogh* | yes (h = 49–51) |
| 54, 16, 17 | s, y? | 239L `{54,16,70,37,10}` and `{54,17,69,38,7}`, context *synde* | no: 54 sits between h and k; left open |

**What this does not settle.** On the six pages with readings, 43 of 210 cipher tokens (20.5%) are not fully
decoded by key B, and the gists bridge them by interpretation. We did not check printed editions, or whether Van Beuningen sent parallel letters
to the Griffier (NA 1.01.02). The profile, grades and Remaining gaps above are left for you to update if you
adopt any of this.

Reproduce from the repository root (standard library only; it rewrites `wainut/readings/`):

```
python3 targets/beuningen1676/wainut/check.py
```

Scans: Nationaal Archief 3.01.18 [inv. 248](https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/248)
scans 190, 238, 239; [inv. 249](https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/249) scans 118,
131, 218, 219; [inv. 250](https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/250) scan 86. No images
are included.

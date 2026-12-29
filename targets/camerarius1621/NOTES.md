# camerarius1621: Ludwig Camerarius's code of 1621-22 (letters to Count Johann Albrecht of Solms, BSB Clm 10397)

Status: in progress. Not yet written up: no site page or README row. Read in part, with escalation steps still open (see Remaining gaps and Escalation). The status below is the contributor's. Next step (integration review, 24 Nov 2026; no outside blocker): transcribe the sibling letters n.193 and n.196 of the same series and key (MDZ bsb00116446 scans 795 and 805, glosses partly in key.tsv) and re-check 1513, 2472 and 1682 against them; the series n.129-210 is listed as transcription_missing with public images, so the target is not yet a "read in part" stopping point.

Read share now, 27 Dec 2026 (second blind reading, PR #4546, last section below): 86 of 91 words in the code groups of n.194, **0.945**,
still read in part. The figures in the next two paragraphs are those of the first reading, over the whole letter with its clear text.

Read share by the README rule, 14 Nov 2026 (Brice Dudout, PR #559; reproduced at the integration): 858 words, 74 holes,
**0.921** (n194/reading_n194.md, the 13 paragraph references such as [01-07] left out); the contributor's 796 of 844 tokens
(94.3%) below counts a multi-word [?...] or [...] as one token. The 60 code groups were looked up again in key.tsv by
an own script at the integration: 56 as decrypted, the other 4 the places marked (1513, 858 not in the key; 1682, 43 doubt).

Status, 3 Nov 2026: **read in part** (borderline). One letter (n.194) transcribed and decoded; 796 of 844 tokens read
(94.3%), below the 95% bar after the independent check's fixes (the first count, 95.3%, did not survive it). Outcome
method "read from existing decipherment": the Solms letters carry interlinear decipherments in a second hand, so this
is a transcription of an already deciphered letter, not a break (CONTRIBUTING rule 6). Key partly rebuilt as a code
list from glossed pairs. Not in the catalogue: found by WAINUT's sweep of the Munich Camerariana.

Contributed by WAINUT. The work was done with AI language-model agents; an independent agent made the check in
`VERIFY.md`. No human palaeographer has checked the text.

## Documents

- **Solms series**, Halm 1874 p. 91-92, Cam. 47 = **Clm 10397** n.129-210 (the sweep put it in Clm 10398 by mistake;
  Halm's page 92 lists n.129-210 before "Vol. 48. n.1"). MDZ bsb00116446, 912 scans, from microfilm, 1418 px wide.
  Letters of Ludwig Camerarius to Count Johann Albrecht II of Solms-Braunfels, Frederick V's Grand Master of the
  Household, Feb 1621 - late 1622 (scans 581-906). Originals, mostly unsigned ("E. G. underthäniger gehorsamer Diener").
- **Key source n.63**, Clm 10398 (Cam. 48, MDZ bsb00116447) scans 287-290, fol. 140-141v: Camerarius to Frederick V,
  Hamburg 25 Mar / 4 Apr 1622, copy, "z. Th. in Chiffern die erklärt sind": code groups with their meanings written over.
- **n.106**, Clm 10398 scan 469 (fol. 233): "Francesco Rota" to "Mr. Vatron", The Hague 8 Apr 1624. A different system;
  see Open items.

## The system

A nomenclator written into German clear text: code numbers 2-4 digits (about 40 to 3200) for words, names and titles,
in the alphabetical order of the plaintext (a one-part code), with several numbers for frequent values (Chursachsen
552/553/554; König in Dennemarck 1683/1687, König in Böhmen 1684 and probably 1682; Erzstift 923/934; Translation 2850/2851); and numbers below about 70
for single letters, used to spell words not in the list (homophones: "Land 60.49.43.50.63.19.42" = Land-drosten in
n.63). Camerarius names himself in code (484) and writes of himself in the third person.

## Key (`key.tsv`)

87 entries (43 and 1682 set to `doubt` and 1393 renumbered 1394 after the independent check), each with its source (letter and scan) and status: `both` (n.63 gloss and a Solms gloss agree), `n63`,
`solms` (a gloss in a Solms letter), `doubt`. Values come only from glossed pairs; none from context alone. Two
corrections made from glossed pairs: 1181 = Gelt (n.149, scan 641; the n.63 reading "Fried" is withdrawn), 1686 =
König in Engelland (n.172 scan 728 and scan 853, both "Kö. in Engel.").

Tests:
- `scripts/heldout.py`: values from n.63 alone, applied to n.194 (other volume, other recipient), against the
  glosses written in n.194 as transcribed here. 18 occurrences of 11 distinct groups: 14 agree (13 if 553 "Chur S."
  is not accepted as an abbreviation of Chursachsen; 1344 "Gr. hofm." added after the check), 0 disagree, 4
  untestable (no gloss). Limits: it tests key values only, on 11 groups; the n.63 dictionary is typed into the script
  and nothing in the folder proves it was fixed before n.194 was read. The script now flags glossed groups outside
  their n.63 alphabetical slot: 6 flagged, all explained (43 is the doubtful group below; [2]858 sorts as 2858;
  1213 is glossed with the Latin synonym "legat" for Gesandter; 1441, 1442, 1444 are glossed with the duchy only,
  value Hertzog in X).
- `scripts/order_check.py`: 72 firm values, 3 out of alphabetical order, each explained: 1501 D. Hoe (sorts under Hoe),
  2743 -strasse (second part of Berg-strasse), 2858 Bethlen Gabor (sorts under T, Transsylvanien, after Translation
  2850/2851). Limits: it skips groups below 100 (so 43 is never tested) and sorts every "König in X" under König, so
  it cannot see that 1682-1687 interleave Böhmen, Dennemarck and Engelland.

## Survey of n.129-210 (task: find letters without a contemporary decipherment)

Scans 540-912 were fetched one at a time, 1 s apart, and an AI language-model agent counted code groups per page
(working files of WAINUT, not in this target; piece numbers as the model read them, approximate). About 4,500 code groups across about 75 pieces; the densest are n.198-210 (scans 813-896). The
model's "glossed/unglossed" counts proved unreliable (it reported 0 glossed on n.194 fol. 416r, which is glossed), so
gloss presence was checked by eye on bands of these scans: 582 (n.129), 589 (n.131), 597, 601, 609, 619, 625, 637,
641, 646, 651, 703, 715, 724, 728, 741, 749, 754, 757, 795, 797-799, 805, 821, 831, 838, 853, 859.
**Every letter checked carries interlinear decipherments over its code groups**; single groups are left unglossed
here and there (484 Camerarius often; the margin postscript on scan 646 partly). No wholly unglossed letter was found,
so there is no ciphertext-only break in the series: each letter is a transcription job. Not checked by eye: the rest
of the pieces of the survey.

## Reading of n.194 (scans 797, 798 = 800, 799; fol. 413r, 413v, 416r)

Files in `n194/`: `transcription_n194.txt` (102 lines, clear text and code groups), `code_groups_n194.tsv` (60 code
groups: two passes of the digits, the gloss as read, the reading), `decryption_n194.txt` (rebuilt by the checker),
`reading_n194.md` (German), `translation_n194.md` (English).
`python scripts/check_marks.py n194` rebuilds the decryption from transcription, table and key; it fails on any
unmarked departure from the key, any unmarked doubtful value or sign, and any mark without a doubt under it. Result:
`result: ok`.

Word count against the 95% bar (from the checker, after the fixes): clear-text words 784, of which 43 not read
([?word], [...], or under the pasted slip); code groups 60, of which 55 read; all tokens 844, **read 796 = 94.3%**.
Words marked [?word] are counted as not read even where a reading is proposed. Before the independent check the
count was 804 = 95.3%; the check showed two code groups and six clear-text words that should have been marked.

## Fixes after the independent check (VERIFY.md, 3 Nov 2026)

Each point about signs was re-examined on crops of scan 799 at 2.6-5x before it was changed. No disagreement with
the check remains.
- 1393 -> **1394** (l.87): the last sign has the form of the 4 in 1344 and 1684, not the round 3 inside the same
  group. Both of our passes had 1393, so the pass check could not catch it. Value Heilbronn unchanged.
- **1682** (l.72): the gloss reads "K. i. B." (the last letter has two bows and a waist), not "K. in D.". This gloss
  was the only source of key entry 1682, which is now `[?König in Böhmen]`, status doubt. It changes who is asked
  to write to the Lower Saxon Circle: the King of Bohemia (Frederick V), not Christian IV. 1684 = König in Böhmen is
  glossed elsewhere, so a second homophone is plausible.
- **43** (l.83): marked doubtful. The n.63 letter table gives o=43, numbers below about 70 are single letters, and
  43 is out of alphabetical slot for "Dohna". A small stroke before the 4 may be a pen mark or a short 1 (143).
  The gloss "v. Dona" is certain; its first word ("Freyh."? "Burggr."?) is open.
- 1344 (l.83): the gloss is legible as "Gr. hofm.", agreeing with n.63; key status now `both`.
- Clear text marked doubtful: l.71 fürchte ich (or "förchte dz"), l.75 den (or dem/zum), l.79 motus (or modus),
  l.80 verlangen (or "hinlang-"), l.92 schicken (or schreiben). The check also reads part of l.73 ("hett dz drei-")
  where we have two [?...]; not adopted, as we could not confirm it.
- Translation: interpretive fillers are now marked [conjecture: ...].

Transcription method: code digits read twice (strips at 1.5-1.9x, and a second read at another scale; for fol. 413v
the independent second exposure on scan 800). Clear text: read by eye from strips at 1.7-1.9x; an AI language-model
draft (a WAINUT working file, not in this target) was used only as a cross-check and is often wrong.

Summary: Bremen, end of May 1622, during Camerarius's mission to Denmark and the Lower Saxon Circle for the exiled
Frederick V. News of Prince Maurice's raid into Brabant; worry about England, the transfer of the electorate to
Bavaria and the Brussels conference. The Bremen diet has refused the archbishop's triple levy, through Camerarius's
groundwork; imperial envoys at Lüneburg demand a contribution from the Lower Saxon Circle, which is to be granted only
if the Elector Palatine is restored. Electoral Saxony quarters troops in Thuringia. Christian IV of Denmark is
"too deep in private matters" (Osnabrück, Verden) and goes to Norway in June. Christian of Brunswick has raised
100,000 thalers from the Eichsfeld. Camerarius has written several times to the King of Bohemia without an answer.

## Remaining gaps (n.194)

- 1513 (fol. 413r line 28): gloss not legible on the microfilm; no other occurrence seen. Context: something granted
  to the Count of Oldenburg.
- 2472 (fol. 413v line 69): gloss not legible; slot R between Regierung 2456 and Resolution 2503 suggests Reichstag
  (the Norwegian assembly the King must attend); marked doubtful.
- [2]858 (fol. 416r line 82): the left of the group is under a pasted slip; the gloss "B. Gabor" fits 2858 Bethlen
  Gabor (glossed in n.193 and n.180); marked doubtful because the sign is not fully seen.
- 1682 (fol. 416r line 72): gloss "K. i. B." read on re-examination (King of Bohemia; the first read "K. in D." gave
  Denmark). Sole source of the key entry; marked doubtful. A better image of the gloss would settle it.
- 43 (fol. 416r line 83): gloss "v. Dona", but 43 is o in the n.63 letter table and out of alphabetical slot; a small
  stroke before the 4 may make it 143. Marked doubtful.
- Clear text: 43 words not read, of which 6 are covered by the pasted slip on fol. 416r (an outside blocker: needs the
  original or a colour scan); 6 were marked after the independent check (see above); the rest are microfilm-limited
  words in the Kurrent hand.

## Escalation

Tried: n.63 key; glosses in n.193, n.194, n.196 and 20 other scans of the series; alphabetical slot; second exposure
(scan 800); a language-model draft as cross-check. Next: colour scans of the originals from the BSB would settle the
three groups and most uncertain words. The other ~74 letters of the series are open transcription jobs with the same
key; n.193 and n.196 are next (their glosses are already partly read into `key.tsv`).

## Open items

- **n.106 ("Rota" to "Vatron", 1624), not part of this target**: Italian clear text with run-together two-digit numbers and the letters g, p,
  t, c, x, & as code signs; no decipherment on the page; ciphertext-only. Names the Capuchin Giacinto ("Non erubesco
  Evangelium", cf. n.108). Not attempted. A separate system; the one genuinely open target found here.
- n.63 scan 290: read 28 Dec 2026 (PR #4790), pairs in `n63-scan290/`; the new values are not yet in `key.tsv`. It showed that
  1081 is Friede, not Feinde: the glosses on scan 287 and in n.193 were looked at again and say Friede too.

## Prior art (3 Nov 2026)

- Dan's repo origin/main: no Camerarius, Clm 10397/10398 or Solms target; open PRs (#201, #216, #227) unrelated. The
  only Camerarius hit is R4284 (Riksarkivet, 1628), a different numerical cipher.
- Web searches (Camerarius, Chiffre, Solms, Clm 10397; Schubert 1955): no decipherment or edition of the
  Camerarius-Solms letters found. F. H. Schubert, *Ludwig Camerarius 1573-1651. Eine Biographie* (Kallmünz 1955; 2nd
  rev. ed. Münster: Aschendorff 2013, 773 pp.) worked through the Camerariana and may quote the glossed passages; not
  seen. Ernstberger's 1961 edition is the Camerarius-Behaim correspondence of 1636-48, not this series.
- The glosses on the pages are contemporary or early decipherments: prior art for every glossed letter.
- After the independent check (3 Nov 2026): one more web search for the *Briefe und Akten zur Geschichte des
  Dreißigjährigen Krieges* with Camerarius, Solms, 1622 found no matching letter, but no volume was opened.
  Schubert (1955; 2013) and the Briefe und Akten series (including the Neue Folge for 1618-1651) remain unchecked;
  either may quote or summarise these letters. **Nothing in the content of n.194 is claimed as new.**

## Images

https://www.digitale-sammlungen.de/en/view/bsb00116446?page=797 (n.194), ?page=795 (n.193), ?page=805 (n.196);
https://www.digitale-sammlungen.de/en/view/bsb00116447?page=287 (n.63), ?page=469 (n.106). Fetched by `scripts/fetch.py`
and the survey script (IIIF, one request at a time, ~1 s apart, User-Agent WAINUT-research); no blocks met. Scans in
`scans/` are not for git.

## Note (14 Nov 2026): camerarius1630

The Hague letters of 1630 (targets/camerarius1630, Riksarkivet) use a different code: six group numbers occur in both lists and all six
differ in value (487, 722, 2095, 2472, 2503, 3143). Separate entries.

## 14 Nov 2026: full-texts pass, the series listed

The document `series` (n.129-210 other than n.194) had no entry in `outcome.texts`. Nothing of those letters is
transcribed in this folder. It is now listed as `not prose` with `transcription_missing`; `series_survey.md` sets
out what is recorded about the series (the survey above and the `key.tsv` rows taken from n.129, n.133, n.149,
n.152, n.172, n.193, n.196). Open, as before: the letters themselves are transcription jobs (images public; not
undertaken). n.194 is unchanged.

## 22 Dec 2026: complement to the key from Clm 10416 n. 59-60 (lead 2185)

Contributed by Brice Dudout, with a Claude agent (claude-opus-5-6). No person has checked the values against the images. The key is WAINUT's;
this adds to it. `key.tsv` and the files of n.194 are **not changed**.

Two pieces on the succession in Bohemia (MDZ bsb00116464, scans 510-520) are in the same code and carry decipherments of the time. No passage in
them was unread, so nothing is claimed as a new reading. `n59-60/key_extension.tsv` has 49 letter signs and 99 code groups, 9 of them
already in `key.tsv`.

**Test of the letter signs** (`n59-60/frozen/`, protocol in French): the table of n. 59 on the spelled words of n. 60. All 109 signs it covers, of
149, agree; the best of 200 permuted tables reaches 0.229 (bar 0.85, set before). Limits: the glosses had been seen; the hashes were made locally;
one spelling in `spelled60.tsv` was corrected after a first freeze, before any score (*sanctone*); one word was left out. The code groups were not tested.

**Proposed for `key.tsv`, for its author to decide:**

- **43**: *Achatius von Dohna*. The gloss in n.194 (scan 799) reads "Herr Ach. von Dona" to our agent, which fills the open first word. One reading.
  It does not settle whether the group is 43 or 143; 43 is also *o* in n. 59-60.
- **2714** *Spanische*: the gloss here gives the same value, so the doubt could go.
- **2472** [Reichstag]: 2470 is *Reichsstände* here, which fits the slot.
- 554, 1646, 1679, 1680, 2263 and 2368 agree; 1682 *König* is consistent.

Prior art, 22 Dec 2026: nothing on Clm 10416 in the HCPortal AI register (2184 records) or in 33 of about 320 Cryptiana pages; in the repository, lead
2185 and pull request #265 (leads). DECODE was not searched live: **inconclusive**. No edition of the two pieces found; Schubert (1955) not opened.

## 23 Dec 2026: three letters of Clm 10421 in this code (pull request #3066)

Contributed by Brice Dudout, with a Claude agent (claude-opus-5-6). **Decoded, not read**: nobody else has reviewed the reading. Everything is in
`clm10421/` (see its `NOTES.md`); `key.tsv`, `n59-60/` and `n194/` are not changed.

Three letters in Italian of May-July 1622 (MDZ bsb00116469, scans 73-77), one to the chancellor at Heidelberg, the writer not established. They were
first submitted as a target of their own, `rusdorf1622`, with a letter key taken from glosses in the same volume. The maintainer saw that it is this
key: a script confirms that the 36 numbers in both have the same values. With the letter signs of `n59-60/`, 64 of 130 cipher words are sure, 53
probable and 13 open; 34 of the probable ones are code values, mostly guessed from the sentence and the alphabetical place.

**For the author of `key.tsv` to decide:**

- **1683** is *König in Dennemarck* here, from scans 582 and 749. The new letters need the *King of Bohemia*: they call the same person 1684 and then
  "il detto 1683". A faint gloss in Clm 10421 (scan 493) reads "Roy de Bo[..]". On scan 749 the glosses over 1683 and 1684 look the same to our agent.
  The review of #3066 opened scans 582 and 749 and agrees: the gloss over 1683 on scan 582 is "Kö. in Bemen", the same word as "Bemen" over 304 lower on
  that page, and unlike "König in Dennemarck" over 1687. So 1683 should become *König in Böhmen*. `key.tsv` is not changed yet, because the decode and the
  counts of `clm10421/` have to be made again with it.
- **2453** *Regenspurg* and **2748** *Straßb[urg]* are glossed on scan 749 and are not in the list.
- **501**: a "signor" in the new letters, so [?Cardinal ...] does not fit well.

## 27 Dec 2026: second blind reading of n.194

Contributed by Brice Dudout, with Claude agents (claude-opus-5-6). Everything is in `n194/second_reading/`; the first reading (`n194/*`) and `key.tsv` are
**not changed**. No person has checked it. The key and the first reading are WAINUT's work, and most of the values stand.

| n.194 | first reading | second reading |
|---|---|---|
| words inside the code groups (README rule, 16 Nov 2026) | 79 of 94, 0.840 | **86 of 91, 0.945** |
| code groups | 55 of 60 | 59 of 62, 0.952 |
| whole letter, clear text included (never decides the class) | 0.921 | 0.978 |

The bar of 0.95 is **not** claimed: our rule asked for both cipher counts, and the count by words is one word short.

**How.** Two AI agents (A, B) each copied the whole letter from neutral image strips: text, numbers, and the small writing over the numbers. They had no key,
no published reading and no list of open places. Two others (C, D) read 37 shuffled crops of the same numbers in other letters of the series, and two more
(E, F) 41 crops of 1683 to 1687. A value counts only if both readers of a pair give the same word without a doubt mark, or if another letter settles it.
The rules (`RULE.md`, `RULE-2.md`, `RULE-3.md`) were each hashed before the reading they govern; the order rests on our own record. The two later ones were
written after the earlier results were known. The author of the rules had seen the page and the published reading, and did not vote.

**Controls.** A and B each agree with all 16 glosses whose value comes from another letter (best of 1,000 shuffles 7). 1686 comes out as England at 3 of 3
places and 1687 as Denmark at 1 of 1. The new values fall in their alphabetical place: 923 before 934 *Erzstift*, 1513 after 1503 *Hof-*, 2472 after 2470
*Reichsstände*. `python check.py` reprints the counts and the first control.

**What changes** (`n194/second_reading/key_changes.tsv`):
- 923 is the *Erzbischof* (of Bremen), not the *Erzstift*, which is 934. It stands six times in the letter: a person acts, not a territory.
- 1683 is *König in Böhmen*, not *König in Dennemarck*: 21 of 31 places read so by both without doubt, none as another country. The review of #3066 had
  said so from scan 582.
- 1513 is *Hofproceß*, 2472 *Reichstag*, 2850 *Tractation* (not *Translation*), and "ii." (11) is *zu*, a code group that had been read as *und*.
- Many places of the clear text: for example *Leuttmeritzer* (not Fränckischen) *Creiß*, *außdrücklich wider*, *zur Nachvolg* (not Nachbarn),
  *benevolentiam* (not violentia), *moles belli*, *ettliche melden*, *Sie haben ... nicht komen können*.

**Still open (5 words):**
- 672, twice. A reads *Creistag*, B the same with a doubt; elsewhere it is glossed *Creistag* (scan 822) and *Convent* (scan 832). Our third rule counts
  both as holes. After the blind readings one person was shown the two glosses as image choices, with three control questions (all right), and chose
  "none of these" at both places. So *Creistag* is not confirmed, and both groups stay open.
- 43, three words. The gloss "Herr Ach. von Dona" is clear to both readers, but 43 is the letter *o* elsewhere, and 143 is *antwort*, so the number is not
  explained.

**For the maintainers.** `key.tsv` can take these values once `clm10421/` is decoded again with 1683 = *König in Böhmen*; four words there that are marked
"contradicted" would then agree with the key. The review on file for n.194 describes the first reading. We did not touch the review, the state or the class.

Read in part of the series only: scans 813-868, 795, 805, 582, 601, 637, 728 and 749 were searched for these numbers (869-896 have no code). Prior art was
not searched again.

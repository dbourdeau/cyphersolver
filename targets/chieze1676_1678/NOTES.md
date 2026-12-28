# Sébastien de Chièze to Gaspar Fagel, Madrid, 1676-1678: twelve cipher letters

Status: finished (27 December 2026). Deciphered with the known heemskerck1676 key, unchanged, and checked against the period decipherments written on the letters. 1,200 of 1,204 cipher words read as sense (99.7%, measured). Key state: known (the heemskerck1676 key), with 17 three-digit codes, 6 of them already known from heemskerck1676 (codes.tsv).

Nationaal Archief, The Hague, Raadpensionaris Gaspar Fagel, NL-HaNA 3.01.18 inv. 388 ("Missiven van Sébastien de Chièze ... aan Gaspar Fagel", 1676-1679). Twelve letters of Chièze, the Republic's envoy in Madrid, to the Grand Pensionary, written in French, mostly in clear, with passages in figures. 21 scans, 5,379 figures.

**This is not a first reading.** Almost every group of figures has its decipherment of the time written above it, and the content of several letters was used in print by Krämer in 1892 (see Prior art). What this folder adds is a full merged transcription of the figures, the check that the 1676 key of `heemskerck1676` reads all twelve letters without change, the three-digit codes, and the reading of the few groups that carry no period gloss. The text says little that the period decipherments did not already say.

## Letters

| letter | date | scans | figures | cipher words | read |
|---|---|---|---|---|---|
| 1 | 26 Aug 1676 (dateline read by the first copyist) | 0014L-0015L | 947 | 207 | 207 |
| 2 | 20 May 1676 (dateline on 0052L) | 0051R | 143 | 31 | 31 |
| 3 | 20 May 1677 (dateline seen) | 0058L | 163 | 40 | 40 |
| 4 | 1 July 1677 (dateline seen) | 0059R-0060R | 340 | 84 | 83 |
| 5 | 15 July 1677 (dateline seen) | 0061R-0062R | 1,450 | 333 | 333 |
| 6 | 29 July 1677 (dateline on 0067L) | 0064L, 0066R | 575 | 119 | 119 |
| 7 | 21 Oct 1677 (dateline on 0087L) | 0086R | 200 | 43 | 43 |
| 8 | 18 Nov 1677 (dateline on 0090L; the working list had 5 Nov) | 0089R-0090L | 274 | 71 | 70 |
| 9 | 6 May 1678 (dateline seen) | 0126R-0127R | 252 | 56 | 55 |
| 10 | 21 May 1678 (dateline on 0132L; the working list had 20 May) | 0129L, 0131R, 0132L | 710 | 149 | 149 |
| 11 | 17 June 1678 (cover, 0146L) | 0144R-0145L | 291 | 64 | 63 |
| 12 | 8 Oct 1678 (dateline on 0170L) | 0169R | 34 | 7 | 7 |
| all | | 21 scans | 5,379 | 1,204 | 1,200 |

Figures measured with `python docs/_check_profile.py --measure --digits` on a figures-only extract of `transcription.txt` (5,378 figures plus one lost at a burnt edge). Cipher words are counted by `decode.py` on the reading, words split at spaces and apostrophes, a word broken by a point counted once.

Letter 8: the cipher begins on 0089R, which opens a new letter ("Monsieur"), and the letter is signed on 0090L "Madrid le 18 de Novembre 1677". The date 5 November in the working list does not fit this letter.

The dates of letters 2, 6, 7, 10, 11 and 12 were read on the scans in the review of PR #4436 (AI agent, 27 December 2026): "Madrid le 20 de May 1676" (0052L), "Mad. le 29 Juillet 1677" (0067L), "Mad. le 21 Octob. 1677" (0087L), "Madrid le 21 May 1678" (0132L, margin), the cover of letter 11 "17 Juny 1678" (0146L) and "Madrid le 8 Octobre 1678" (0170L). So letter 2 is the earliest of the twelve; the numbers of the letters follow the first working list, not the dates.

## System

The heemskerck1676 key (Heemskerck and Chièze, Madrid, 1675-76): one figure per letter, homophones in blocks (three consecutive numbers for each consonant, more for the vowels), a point after each word. Three-digit numbers stand for names and words. The figures are written with commas inside a word and points between words.

## Method

1. Access: the 21 scans of inv. 388 (Nationaal Archief images, 5,000 px wide), chosen from the earlier survey of the volume (`heemskerck1676/NOTES.md`, "Remaining gaps").
2. First transcriptions of the figures and of the period glosses by three Claude agents (letters 1-4, 5-8, 9-12), frozen with hashes before any key was applied.
3. Independent second copies of all twelve letters by two more agents (letters 1-5; letters 6-12), without the first copies, the key or the glosses; a third blind copy of the hard lines (0089R 29-34, 0126R, 0127L/R, 0129L margin, 0144R 24-30, 0145L, 0169R 9-10).
4. A settlement of 17 disputed figures on enlarged crops, frozen before any comment on sense (`settle.tsv` in the private working folder; places 8 and 11 low confidence).
5. Merge (this session): the copies aligned by script, every difference resolved in this order: agreement of two copies, the settlement, the period gloss, then the scan by eye on a crop. 100 resolutions and 13 notes are logged with the copies' values and the reason, and 54 doubt marks of the first copies were cleared where the second copy read the same figure and the letter fits the gloss (private `final/merge_log.tsv`). Figures still doubtful carry `?` in `transcription.txt`.
6. Decode with `../heemskerck1676/key.tsv` unchanged (`decode.py`), the codes of `codes.tsv`, and `corrections.tsv` for every group whose reading is not the plain decode (writer's slips, word division, abbreviations, figures outside the key, doubts).
7. Reading and translation revised from three drafts so that they follow the final transcription (`reading_fr.md`, `translation_en.md`).

The values 27, 93, 96 and 99 that the first copies gave in five places are misreadings of 22, 43, 46 and 90: the second copies and the scans give these (a gloss stroke crossing a 2 makes it look like 7). The key needs no change for them.

## Results

| measure (`decode.py`, `measure_output.txt`) | count | share |
|---|---|---|
| cipher words read as sense | 1,200 of 1,204 | 99.7% |
| figures in groups of one- and two-digit figures whose key letter agrees with the reading (aligned) | 5,285 of 5,333 | 99.1% |
| the same, position by position, in groups whose reading has the length of the decode (`key.tsv`) | 5,178 of 5,218 | 99.2% |
| groups of figures (not single codes) read straight from the key, spelling and word division aside | 1,080 of 1,129 | 95.7% |
| groups with a writer's slip of one or two figures, read from the gloss and the sense | 43 | |
| groups with a figure outside the key (25, 28, 77, 94) | 4 | |
| groups left doubtful | 2 (+ 2 codes) | |
| single three-digit code groups | 42 (17 codes) | |

The reading follows the period gloss where there is one; the drafting agents checked the glosses on the image, because the first copyists' gloss transcriptions have many misreadings (about a hundred in letter 5 alone). So the agreement above is between the key and the gloss as re-read, not a blind test. The figure given before this merge (2,194 of 2,297 letters, 95.5%) came without its method and is not reproduced; the recomputation on the final text is the one above.

The key: 82 of its 83 values occur (0 does not). Every disagreement with the reading is a writer's slip listed in `corrections.tsv`. Values outside the key, one occurrence each (`key.tsv`): 76 = z ("alliez"; the second occurrence of 76 after `heemskerck1676/1676-04-06`), 25 = w ("Niewpoort", as 25 = w in the Dutch instruction of 1675), 28 where e is wanted ("veuille", clear on the scan; a slip or a value of its own), 77 where f is wanted ("efforts"; the second copy read 37), 94 where u is wanted ("autre", both copies).

Method category: the letters are classed "read with known key" (docs/_methods.py: a key already identified for this correspondence and applied), not "key recovered from adjacent plaintext" as the owner suggested on issue #4368, because every letter value comes from the heemskerck1676 key, unchanged, which was itself recovered from adjacent plaintext (the glossed memoir in inv. 387) in that target; only the codes that are new here (nine values, and the doubtful 153) were recovered from adjacent plaintext, the period glosses over them; 143 has no value.

The codes (`codes.tsv`): 119 LL.HH.PP., 135 Pays Bas, 169 France, 178 Espagne, 179 Roy (of Spain) and 186 Don Juan agree with `heemskerck1676` (the 1675 instruction and the 1677 extract); 135 and 186, seen once there, occur five and three times here. New: 190 Portugal, 194 Angleterre, 195 Roy d'Angleterre (number doubtful), 241 Ambassadeur, 267 commerce, 288 ligue offensive, 289 defensive, 315 traité, 319 paix, and two doubtful: 143 (no gloss) and 153 (gloss read "Dennemarc"?). 241 was given as "Roussillon" in one first-copy gloss (0126R 15); on the scan that gloss reads "l'Ambass.", as on 0062L 17, and both places read "l'Ambassadeur d'Angleterre".

Groups without an interlinear gloss of their own, as far as the copies and drafts record: 0059R 28 "pu" (24,8); 0127L 1 "ceux" (49,86,9,46); 0127R 22 "inutiles" (the word is written in clear after the figures); 0144R 24 code 143; and 0089R lines 29-34 (underlined, deciphered instead in a marginal note in another hand, which agrees with the key decode). The gloss lists of letters 5-8 are not reliable enough to say that no other group lacks a gloss.

What the letters say, in short: Chièze reports conversations with Spanish ministers and Don Juan on the war and the peace, rumours of a secret Spanish negotiation with France (couriers through San Sebastián, the Marshal de Gramont at Bayonne, a Capuchin, a marriage of Mademoiselle d'Orléans with Charles II), Spain's threats to give up the Low Countries, its failure to pay the subsidy for Evertsen's fleet in 1678, and the irresolution of the Court. See `translation_en.md`.

## Doubtful and unread groups

Unread or not settled (counted as not read):
- 0060L 03, 56,45 "mr" - read M[lle]; the gloss looks like "Me." or "Mle"; Mademoiselle d'Orléans.
- 0127R 21, 58?(18),73 "st" - read [e]t; first figure blotted (settle.tsv place 11, low); the gloss above is "&".
- 0090L 03, code 153 - gloss read "Dennemarc" by one draft, illegible to the first copyist.
- 0144R 24, code 143 - no gloss of its own, inside "entier repos"; value not established.

Read, with a doubtful figure (`?` in `transcription.txt`):
- 0014R 25, 24,17?(13),3,47 and 15?(13): settle.tsv place 1; slips for "paix" and "a".
- 0062L 20, 195?(197): code, last digit obscured; gloss "le Roy d'Anglet:".
- 0062L 25, 89?(87): e either way.
- 0062R 04, 1[?]: faded; "iours".
- 0064L 16, 50?(40): settle.tsv place 8 (low); "soubconnoyent"; and 12,[?]: a figure probably lost at the burnt edge ("aussi").
- 0064L 21, 33?(38) "Iaques"; 0064L 23, 8[?] "conseil" (burnt edge); 0064L 24, 13?(18) "extraordinairement".
- 0089R 29, 10?(16): read 10 on the scan (a descender from the line above crosses the 0); two copies read 16; "la lettre".
- 0090L 02, 50?(80): "Cerda", named in clear two lines lower.
- 0129L M1, 31?(3): settle.tsv place 12; "bien".
- 0131R 33, 23?(22); 0131R 35, 73?(77).
- 0145L 02, 92?(72): settle.tsv place 17 (low-medium); two copies read 72, which gives "son"; 0145L 12, 62?(82) "y".

Clear text: 0089R 35-36 reads "s'er-|ronnent" on the scan; "s'estonnent" (are surprised) is the likely sense and is not what is written. Corrected from the first copy's context notes on the scans: "je doute" (not "je loue", 0127L 6), "notification" (0127L 4), "ou etoient LL.HH.PP." (0127L 5), "asseure estre" (0059R 26), "ou il adjoutoit" (0060L 02), "que de" (0060L 09).

## Prior art

- **Krämer 1892.** F. J. L. Krämer, *De Nederlandsch-Spaansche diplomatie vóór den vrede van Nijmegen* (Utrecht 1892), cites Chièze's missives to Fagel throughout 1676-77, among them cipher letters, from the decipherments of the time; he says that those decipherments are often faulty. Footnotes name letters of 26 August 1676 and of 1677; pp. 279-281 quote at length the cipher letter of 5 May 1677 (not one of these twelve). Searched in the archive.org OCR only; page numbers not checked on the page images, and the footnotes were not matched one by one with these letters. Do not describe these letters as unused.
- **States General copies, not checked.** NL-HaNA 1.01.02 inv. 12588.106 (1676), .107 (1677) and .109 (1678), "Secrete brieven ... betreffende Spanje", list Chièze's letters to the griffier Hendrik Fagel, with the same dates as letters 1, 3, 4, 5, 6, 9, 10 and 12, and one of 5 November 1677 (the date the working list gave to letter 8, which is dated 18 November). They may hold the same news in clear. Inventory only. These three items are **not digitised** (the Nationaal Archief lists them as physical only, checked 27 December 2026); see "Outside check" for the digitised registers.
- **DECODE:** no record for Chieze, Chièze or Chiese (public search, 26 December 2026). Tomokiyo and Lasry: nothing on this correspondence found.
- **Japikse,** *Correspondentie van Willem III en van Hans Willem Bentinck*: only the online correspondent index (Huygens retroboeken) was searched; it lists three letters of Chièze (1674-75), none of these. The text and footnotes of the volumes were not searched.
- **Fagel family code books, NL-HaNA 1.10.29:** not opened. The owner points to inv. 1208 and nearby (code books of these years; inv. 1208 read a letter from Madrid of 1681). Only the inventory titles were pattern-searched, with no key labelled for Chièze or Madrid; no code book was looked at before or after the codes here were taken from the glosses.
- **This repository:** `heemskerck1676` holds the key and two other Chièze pieces (the memorial of 6 April 1676 in inv. 388, the extract of 5 May 1677); its notes say that the other cipher passages of inv. 388 have period decipherments and were not transcribed. Claim issue #4368. No catalogue entry or lead for inv. 388.
- **Contamination:** the period decipherment is on the page over nearly every group, and the transcribing agents read it; the reading follows it. The key itself came from another document (`heemskerck1676`, scan 0048 of inv. 387). This target is a verification of a known key and a transcription, not a test of cryptanalysis.

## Credits

- The key: rebuilt by Brice Dudout with Claude Opus agents from the glossed memoir of 24 March 1676 (inv. 387, scan 0048) in `heemskerck1676`, which also holds the codes 119, 169, 178 and 179 (instruction of 1675). Andrew Beling, with AI agents, added 135 and 186 from Chièze's extract of 5 May 1677 (`heemskerck1676/1677-05-05`).
- The decipherments of the time on the letters: anonymous clerks, 1676-78.
- This folder: transcriptions, merge, decode, reading and translation by Claude agents in sessions of 26-27 December 2026 directed by Nithin Nagarajan (nithinnagarajan, claim issue #4368). No person has checked the figures or the reading.

## Points from the owner (issue #4368, 27 December 2026)

1. **Codes 186, 135 and 227 of `heemskerck1676`**, each resting on one place there (`1677-05-05/codes.tsv`). 135 (Pays Bas) occurs five times here (period gloss "Pays Bas" on 0062L 35; the other four places fit the sense) and 186 (Don Juan) three times, each with the gloss "Don Juan" (`codes.tsv`): both are confirmed by the glosses of these letters. 227 (Italie) does not occur in these twelve letters, so it stays as it was.
2. **Method:** see the sentence under Results ("Method category").
3. **The groups the survey took to be without a decipherment** (0126R, 0127R, 0169R and the 0129L margin; claim #4368): 43 groups, 201 figures, of which 42 groups are read (0127R 21 "[e]t" stays doubtful). On the 5,000 px scans these places do carry period glosses. The first copyist listed 9 of the 43 groups as unglossed or unreadable (`tr_C/gloss.txt`); the drafting agent, reading the image after the freeze, found a gloss over all but one of them: 0127R 22 "inutiles", whose figures are followed by the word written in clear (`reading_C`). So these places are not new readings. By place: 0126R 15 groups, 50 figures, all read; 0127R 3 groups, 18 figures, 2 read; 0169R 7 groups, 34 figures, all read; 0129L margin (M1-M3) 18 groups, 99 figures, all read. The one group with no gloss at all, 0127L 1 "ceux", is on the page next to 0127R.
4. **No held-out letter was chosen before the codes were built.** The letter key came from `heemskerck1676` and was fixed before this work; the codes were taken from the glosses on all twelve letters at once. After the fact (27 December 2026, and not a blind test, since the code values themselves come from the glosses), each letter was decoded with only the codes known before (the six of `heemskerck1676`) or seen in one of the other eleven letters: 33 of the 43 code occurrences would still be decoded, and 10 would stay open, because their code occurs in one letter only (288 and 289 in letter 3; 190 three times in letter 4; 195, 315 and 319 in letter 5; 153 in letter 8; 143 in letter 11). For letter 5, the longest, 14 of its 17 code occurrences. The letter figures are not affected, since the key was not built from these letters. (43 occurrences = the 42 single code groups and 288 in the joined group 288,19,73.)
5. **The Fagel code books (1.10.29, inv. 1208 and nearby) and Japikse's edition** were not checked beyond the inventory titles and the online correspondent index; both are listed under Remaining gaps.

## Outside check: the registers of secret letters (27 December 2026)

The owner suggested inv. 12588.106-.109 as an outside test (#4436); they are not digitised. The registers of secret letters received by the States General, NL-HaNA 1.01.02 inv. 11674 (1676), 11675 (1677) and 11676 (1678), are, and they copy Chièze's letters to the griffier, in clear French. These are his letters to the States, not copies of the letters to Fagel, so they can only retell the same news. 131 scans were surveyed one at a time (Nithin Nagarajan with Claude; images not in the repository).

- **Letter 10 (21 May 1678): a parallel.** The register letter of the same date (inv. 11676, scans 285-287, received 7 June) retells the audiences at Aranjuez, Evertsen's refusal to go to Catalonia, the talk of abandoning the Low Countries and the payments for the squadron, and says that Don Jerónimo de Eguya confirmed "une remise de 100 m écus par ce Courrier" (scan 286 left, checked on the image). The cipher passage of letter 10 reads *cent mille ecus prets pour ce courrier*. The kneeling, Don Manuel de Lyra and England's *affaire commune* are not in the register letter.
- **Letter 9 (6 May 1678): same topics only** (inv. 11676, scans 245-246): the Resolution of 12 April and the doubt whether Evertsen had his orders for Catalonia. The cipher passages (the English ambassador, *faute de resolution*) are not there.
- **Letters 1, 3-6, 8 and 12:** register letters of the same or near dates exist (11674 scan 580; 11675 scans 472-473, 529-530, 556-558, 581-583; 11676 scans 422-423), and none carries the matter of the cipher passages. Letter 1's register copy only points, in a postscript, to the letter to the Pensionary.
- **Letters 2, 7 and 11:** not found in the registers (for letter 2 from the volume's index only).

So one cipher passage (letter 10) is confirmed in substance from a clear text the decipherers did not write; the others are neither confirmed nor contradicted.

## Remaining gaps

- 0060L 03 "M[lle]" - blocker: illegible; the figures say "mr" and the raised gloss is ambiguous; the sense (Mademoiselle d'Orléans) is clear.
- 0127R 21 "[e]t" - blocker: illegible; the first figure is under a blot; the gloss "&" gives the sense.
- Code 153 (0090L 03) - blocker: open-codes; one occurrence, gloss hard to read; a second text with this code would settle it.
- Code 143 (0144R 24) - blocker: open-codes; one occurrence, no gloss of its own.
- Clear copies in 1.01.02 inv. 12588.106-.109 - blocker: needs-physical-access; not digitised (physical only, checked 27 Dec 2026); their EAD lists give letters of the same dates as letters 1, 3-6, 9, 10 and 12.
- Fagel family code books, NL-HaNA 1.10.29 inv. 1208 and nearby - blocker: workable; not opened; one may hold the codes of this correspondence and would test the eleven codes taken from the glosses.
- Japikse, Correspondentie van Willem III en van Hans Willem Bentinck - blocker: workable; only the correspondent index searched, the text and footnotes not.
- Scan 0065 (letter 6) - blocker: workable; not seen; the passage on 0064L runs on to 0066R without a gap in sense, so 0065 is probably an enclosure.

## Escalation

- [x] siblings: the key comes from the sibling glossed memoir in inv. 387 (`heemskerck1676`); the neighbouring leaves of each letter in inv. 388 were opened for datelines and clear text.
- [x] clear-pages: the period decipherments on the letters and the marginal note on 0089R were used; no clear copy in inv. 388 itself.
- [x] known-keys: the heemskerck1676 key and its codes (1675 instruction, 1677 extract) tried and fit; no other key needed.
- [x] print: Krämer 1892 (OCR), Tomokiyo, DECODE public search: no edition of these letters or key. Japikse: correspondent index only; the volumes' text not searched. The Fagel family code books (1.10.29, inv. 1208 and nearby) not opened.
- [x] key-rebuild: values outside the key (25, 28, 76, 77, 94) and 17 codes recorded from the glosses; no rebuild needed.
- [x] retry: every doubtful figure re-checked on the copies, the settlement or a crop of the scan in the merge (`final/merge_log.tsv`); four groups stay open for the reasons above.

## Files

- `transcription.txt` - final merged figures, page and line, with the clear text around them.
- `decode.py` - applies `../heemskerck1676/key.tsv` unchanged, `codes.tsv` and `corrections.tsv`; writes `decryption.txt` and prints the measures (`measure_output.txt`).
- `key.tsv` - every value used, with counts and agreement; `keystats.py` writes it. `codes.tsv` - the three-digit codes. `corrections.tsv` - every reading that is not the plain decode, with its reason.
- `reading_fr.md` (written by `make_reading.py` from `decryption.txt`) and `translation_en.md`.
- Not in the repository: the scans, the separate copies, the settlement crops and the merge log (`private-research/chieze1676/`). No image is copied here.

# Coenraad van Beuningen to Gaspar Fagel, Westminster, February and April 1678

Status: read (since 30 December 2026; the letter of February was read on 25 December 2026). 171 of 173 cipher words with the clerk's words over the numbers (98.8%). By the code book alone 165 of 173 cipher words over three letters (95.4%): 81 of 83 in the letter of February, 48 of 51 and 36 of 39 in the two of April; read after matching with key from external sources: the code book survives in the Fagel family archive.

2 January 2027: added, a resolution of 20 July 1677 **to** Van Beuningen whose words stand in clear beside the numbers: 119 words, 116 by the code book alone. With it the folder has 290 of 292 cipher words (99.3%); the counts above are those of the three letters ([section below](#a-resolution-of-20-july-1677-to-van-beuningen-added-2-january-2027-ajbeling-with-ai-agents)).

30 December 2026: the letters of 16 and 19 April set to read by the rule of issue #4889 (words written over the cipher at the time count).

Nationaal Archief, The Hague, NL-HaNA 3.01.18 (Fagel) inv. 251, scan 0048, right side: a small sheet laid on a letter of 25 February; its back, with the docket, is on scan 0050, left. In the writer's own hand, Dutch, half in clear and half in code: 129 numbers. Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, issue #3900, 25 December 2026, CC BY 4.0.

There is no decipherment on the letter. In a postscript in clear the writer asks Fagel to decipher it himself, so that it goes "door geen andere handen" (through no other hands).

## The code book

Nationaal Archief 1.10.29 (Fagel family) inv. 1208, 35 scans, "Cijffer voor d'Heer van Citters in Engelandt". About 5,300 numbers with the words in alphabetical order: letters 2 to 99 and the commonest words on a loose sheet, the word list from 237 on, with a, b, c, d or f before the number for the second to the sixth thousand, then places and English names. In a letter a comma joins the numbers of one word; a point or colon ends it.

`key.tsv` has the letters and the 50 word codes of this letter, with the scan of the book for each. The rest of the book is not copied. The key of `beuningen1676` (letters of 1675 to 1677) is another code.

**The match.** The contributor compared the book with the words that Fagel's clerk wrote above the numbers in three letters of the same weeks (inv. 251, scans 0022R, 0034R-0035L and 0042R): 82 words, 50 codes, all fit apart from endings. Twelve of the 50 word codes of this letter are among them; the others rest on the book alone. The book also reads Van Heemskerck's letter from Madrid of 24 July 1681 (inv. 397, scans 0087R-0088L), which has a clerk's decipherment.

## What it says

The Portuguese ambassador has talked with him about peace: the King of France wants it, and it could be had if Ypres were given for Tournai. Van Beuningen showed no curiosity and said that neither the matter itself nor the offensive alliance between the King and the States allows such a proposal to be discussed. He would not speak with the King about it either. He takes it for an attempt "om te sien of er kans om vast gestelde te esbranleren", to see whether what is settled can be shaken. The alliance of England and the States had been signed at The Hague on 16/26 January 1678.

## Checks

- `python -I -B decode.py` decodes `transcription.txt` with `key.tsv`, compares every word with `reading_nl.md` and writes `decryption.txt`: 129 numbers, 81 of 83 words.
- The review looked at the sheet and at two places of the code book (d 561 *verhoogd*, d 861 *den Con: van Vrankr:*). The 82 glossed words were not compared.
- Team CIARA (Claude Opus 5.5, no person; issue #4210, 26 Dec 2026) copied the 129 numbers from the scan before opening this folder and looked up every word code in the code book before opening `key.tsv`: 128 of 129 numbers agree (the other is b58, see Transcription doubts); all 98 letters, the 23 codes of the loose sheet and the 27 of the book agree after a second look. The count of 129 was known to that reader. All copies are by Claude models.
- Both copies of the numbers were made by the same reader. The writer's 4 and 9 are much alike. No person has checked them.
- In clear, "jae" (line 12) could be "soo", and "plight" (line 14) is not sure.

## Prior art

- `targets/beuningen1676/evidence/inv_notes.txt` (Feyseel Nur's survey, issue #22) lists the letter as unglossed, in a "new-style key". No reading in the repository, in another issue or in the HCPortal AI register (copy held in the project).
- Print: six web searches and eight searches in Delpher by the contributor, nothing. Roldanus (1931) and Franken (1966) on Van Beuningen not seen.
- DECODE: not searched.

## Transcription doubts

- d 561 (line 2) - read: d 561; checked: image, decode; the book has *verhoogd*, the sense asks for d 861, the King of France
- 62 (line 3, *kond[e]*) - read: 62; checked: image, decode; the key gives *kondi*, 26 would give *konde*
- 4 and 9, much alike in this hand - read: as in `transcription.txt`; checked: image, decode; the words come out with the figures as copied

- b58 (line 4, *Geven*) - read: b58; checked: decode, image (Team CIARA, issue #4210); the sign before 58 has the shape of this writer's 6, not of the six other b's, but 658 is *Behooren*, which gives no sense; b58 stays because of the sense. If it is a slip like d 561, the count is 80 of 83

## Remaining gaps

- 5/15 February, line 2, d 561: the book has *verhoogd* (raised); the sense asks for d 861, the King of France - blocker: no-key-material; a slip of the writer.
- 5/15 February, line 3, 8 22 80 72 62: the book gives *kondi*; the sense asks for *konde* (26 for 62) - blocker: no-key-material; a slip of the writer.
- None in the two letters of April: the six words the code book does not give stand in clear on the letters that Fagel received (section of 30 December 2026).

## Escalation

- [x] siblings: the three glossed letters of the same weeks agree with the book.
- [x] clear-pages: none for this letter.
- [x] known-keys: the code book is the key.
- [x] print: nothing found; two biographies not seen.
- [x] key-rebuild: not needed.
- [x] retry: the two slips compared with the book.

No image is copied here.

## A resolution of 20 July 1677 to Van Beuningen (added 2 January 2027, ajbeling with AI agents)

Status: already solved: the words were written on the same page at the time. No first reading is claimed. New here: the page, its numbers, the comparison with the code book and a date. **The code book was in use by 20 July 1677.** In Feyseel Nur's survey of Van Beuningen's letters ([inv_notes.txt](../beuningen1676/evidence/inv_notes.txt)) the older code still stands on 7 May 1677 and numbers of the new kind first appear on 14/24 August. The book was found and matched to Van Beuningen's letters by Jacob Houtrouw (issue #3900); this section only applies it.

Nationaal Archief, NL-HaNA 1.01.02 (Staten-Generaal) inv. 3967, scans 0069 (right) and 0070 (left): draft of the secret resolution of Tuesday 20 July 1677, answering Van Beuningen's letter from Westminster of the 13th. The clerk underlined what was to go in cipher and set the numbers beside it in the margin: 177 numbers and one line of 16 letters, 119 words. The register copy, inv. 4583 scan 0335, has the whole text in clear.

**What it says.** Charles II has told Van Beuningen that he has sent for Sir William Temple and means to send him to the Prince of Orange about the peace. The States General are very glad: Temple is well disposed to the Republic, and they judge nobody better or fitter for the mission. Van Beuningen is to strengthen the King in this, and to prevent that anyone else, or anyone besides Temple, is given the task. ([Dutch](july1677/reading.md), [English](july1677/translation.md))

**Numbers against words** (`python3 july1677/decode.py`, every word in [july1677/decryption.txt](july1677/decryption.txt)):

| | words |
|---|---:|
| cipher words, all known from the draft | 119 |
| with a value in `key.tsv` and `april1678/key_additions.tsv` as they stood | 53, of which 52 agree with the draft |
| with the 44 words and the letter alphabet now looked up in the code book (`july1677/key_additions.tsv`) | 119, of which **116 agree (97.5%)** |

"Agree" means the same word; the spelling differs often (*aan*, *aen*), and where the draft abbreviates, its first letters must fit. The three others:

- 69R.17, `c i l i t` gives *bener*, the draft has *beter*: the clerk wrote l (N) for p (T). The l is clear.
- 69R.19, `164` is *in*, the draft has *nyet* (184 in the book): one figure wrong. The 6 is clear.
- 69R.10, `159` *Hooght.*, the draft has *hooghgem.* (157 in the book). The last figure is written over another and both of our copies read 9; 7 is possible.

**A second cipher in the same book.** Line 69R.17 is in letters: *l o i k e l p / c i l i t / l u d f*. On the loose sheet of the book (scan 5R) a small letter stands under each capital, above the numbers for it: A = e, B = c, C = d, and so on. With that row the line gives *niemant bener noch* (*niemant beter noch* in the draft). The three letters read so far use only the numbers.

**How it was done.** The numbers were copied from the margin and read with the book, and both were written down and hashed on our own machine, before the words of the draft were read word by word; the page had been seen at small size. A second AI agent copied the numbers from cut-outs of the margin: 177 of 177 the same ([july1677/transcription_second.txt](july1677/transcription_second.txt)). In the line of letters the second copy has n where we read u (*l u d f*) and doubts one c and two of the vowels; the hook over the letter, which this hand sets on its u, and the sense speak for u. No person has compared them with the scans. Searched on 2 January 2027 for an earlier reading: this repository, its issues and pull requests; nothing. Printed editions were not searched.

**Remaining gaps.** None in the text. Whether the three slips stood in the letter that was sent cannot be seen from the draft.

## Two dispatches of April 1678 (added 29 December 2026, ajbeling with AI agents)

Nationaal Archief **NL-HaNA 1.01.02 (Staten-Generaal) inv. 8590** holds two further bare, unglossed dispatches of Coenraad van Beuningen from Westminster to Grand Pensionary Gaspar Fagel in this same code book (**1.10.29 inv. 1208**), copied into the States General's England correspondence register without interlinear decipherments or accompanying clear copies:

- **Westminster, 6/16 and 8/18 April 1678** (`inv. 8590`, scans 0023R–0024R, pp. 1270–1271): **48 of 51 cipher groups read (94.1%)** strictly from the code book (`april1678/1678-04-16_reading.md`, `april1678/1678-04-16_translation.md`).
- **Westminster, 9/19 April 1678** (`inv. 8590`, scans 0037R–0038R, pp. 1285 and 1286): **36 of 39 cipher groups read (92.3%)** strictly from the code book (`april1678/1678-04-19_reading.md`, `april1678/1678-04-19_translation.md`).

Together the two April dispatches add **84 of 90 cipher groups (93.3%)** read directly from `1.10.29 inv. 1208` (bringing the folder total across all three 1678 dispatches to **165 of 173 cipher groups, 95.4%**). No earlier reading or contemporary decipherment of either letter was found.

### How the cipher works

The April dispatches use the same code book as the February sheet (`1.10.29 inv. 1208`): homophonic two-digit letters `2`–`99`, common words `100`–`236` on the loose sheet (scan 5R), and the alphabetical word list from `237` through `f236` (with prefixes `a`, `b`, `c`, `d`, `f`), plus superscript grammatical endings (`c145^n` = *ordren*, `d866^e` = *fransche*, `184^s` = *niets*, `d109^e` = *specifieqe*, `d205^n` = *subsidien*, `450^e` = *geallieerde*, `a101^n` = *conditien*). Example from scan 0038R: `d93` (*Spaigne*) wilde afstaen van `d128` (*steden*) op de `42,38,96,26,88,73,27` (*s-c-h-e-l-d-e*), dat is `f224` (*Valenciennes*), `f151` (*Doornik*) ende `f144` (*Condé*).

`april1678/key_additions.tsv` records the 50 additional code-book entries looked up directly on scans 5R, 8L, 9L, 11L, 13L, 14R, 15L–R, 17L–R, 18R, 19R, 20L, 21L, 22L–R, 23L–R, 24L–R, 26R, 27L, 28R, and 29L of `1.10.29 inv. 1208`.

### What was happening

In April 1678, two months after the Anglo-Dutch treaty of January 1678, the Imperial envoy Count Wallenstein and Spanish envoy Marquis de Borgomanero refused to negotiate in London because Van Beuningen lacked full powers (*pouvoirs*) to bind the States General. On 6/16–8/18 April Van Beuningen warns Fagel that sending powers encumbered by *restrictive orders* regarding *peace, war, and the prohibition of French goods* — permitting only a *project* rather than a *treaty* — will alienate Charles II, Parliament, and the Allies, and jeopardize Parliamentary *subsidies*. On 9/19 April he reports telling Wallenstein and Borgomanero privately that the *Governor of the Spanish Netherlands* (Villa Hermosa) had already consented to a *peace* far *below* the *conditions* to be *stipulated* for *Spain* under the Anglo-Dutch *treaty*, while the French ambassador was telling English peers that *Spain* would yield the Scheldt fortresses (*Valenciennes, Tournai, Condé*) and even claiming that the King himself had floated a peace below the treaty to inflame Parliament. All details come from the dispatches themselves; the January 1678 treaty is noted in the February section above.

### Transcription doubts and remaining gaps (April 1678)

In all six holes of the two April letters the code book gives another word for the written number, and a number that differs in one digit gives the word the sense asks for. Three have 4 for 9, two figures that are much alike in Van Beuningen's hand in the letter of February. Whether the writer or the copyist of the register made the slips cannot be seen from the copy:

- **1678-04-16, 24L.02 `b670`** (*marsch* in the book; sense asks for `b620` *Maken*, "te helpen maken") — blocker: `needs-physical-access`; the register has a clear 7, like the 7 of `72` in the line above (scan 24 and code-book scan 17 compared in the review of PR #4980).

- **1678-04-16, 24L.15 `194:`** (*op* in the book; sense asks for `199:` *syn*, "geslooten syn") — blocker: `needs-physical-access`; copyist slip (`4` for `9`) in the register copy; only the original autograph would settle it.
- **1678-04-16, 24L.19 `b251`** (*illuderen* in the book; sense asks for `b851` *Natie*, "aende geheele Natie") — blocker: `needs-physical-access`; copyist slip (`2` for `8`) in the register copy.
- **1678-04-19, 38L.06 `143`** (*geen* in the book; sense asks for `193` *ontrent*, "te verstaen ontrent de conditie") — blocker: `needs-physical-access`; copyist slip (`4` for `9`) in the register copy.
- **1678-04-19, 38R.04 `114:`** (*buyten* in the book; sense asks for `119:` *Coning*, "dat self dese Coning") — blocker: `needs-physical-access`; copyist slip (`4` for `9`) in the register copy.
- **1678-04-19, 38R.05 `d344`** (*tractabel* in the book; sense asks for `d343` *tractaat*, "beneden het tractaat") — blocker: `needs-physical-access`; copyist slip (`4` for `3`) in the register copy.

### Checks (April 1678)

- `python3 targets/beuningen1678/april1678/decode.py --check` reproduces `1678-04-16_decryption.txt` (48 of 51) and `1678-04-19_decryption.txt` (36 of 39).
- `python3 docs/_replay.py beuningen1678 --check` verifies mechanical replay across all three 1678 dispatches.
- AI agents transcribed the cipher passages from Nationaal Archief scans and looked up every added code on the corresponding `1.10.29 inv. 1208` scans; doubtful digits (`194:`, `b251`, `143`, `114:`, `d344`, and superscript endings) were re-checked on tight crops. No person has checked the images.

## 30 December 2026: the letters Fagel received, with a clerk's decipherment

The two letters of April are not known from the register alone. The letters that Fagel received are in his archive, NL-HaNA **3.01.18 inv. 251**, the volume that
also holds the sheet of February, and a clerk wrote the words over the numbers:

- 6/16 and 8/18 April 1678: scan 157 (right) and scan 158 (left, the last cipher passage);
- 9/19 April 1678: scan 165 (right, the beginning, in clear) and scan 166, signed by Van Beuningen. A second letter of the same day, all in clear on the page we saw, begins on scan 163.

At the six places where the code book gives another word, the clerk wrote the word that the sense asks for (`april1678/original_glosses_2026-12-30.tsv`):

| letter | number | code book | clerk's word | number on the original |
|---|---|---|---|---|
| 6/16 and 8/18 April | b670 | *marsch* | *maeken* | b 670, clear |
| | 194 | *op* | *syn* | last figure gone over in ink, not clear |
| | b251 | *illuderen* | *natie* | b 251, clear |
| 9/19 April | 143 | *geen* | *ontrent* | 143 or 193 |
| | 114 | *buyten* | *coon* (for *coningh*) | 114 or 119 |
| | d344 | *tractabel* | *tractaet* | d 344, the last two figures have the same shape |

- **Count** (rule of PR #4889: a word written over the cipher counts as read): **51 of 51** and **39 of 39**. By the code book alone it stays 48 of 51 and 36 of 39, and
  `decode.py` still prints that. With the letter of February, 171 of 173; by the code book alone, 165 of 173 (`fraction_read`, unchanged).
- **Whose slips.** b670 and b251 already stand in the letter that was sent, so the copyist of the register did not make them. In the letter of 9/19 April the writer's 4 and 9
  look alike, so 143 and 114 may be the copyist's misreading of 193 and 119. This replaces what is said above about copyist slips.
- **The other words.** We compared the rest of the clerk's words with the reading: they agree, apart from spelling and endings. A few numbers have no word over them.
- **Correction.** The section of 29 December says that no contemporary decipherment of either letter was found. There is one.
- **How it was done.** The list of the six holes and the rule for filling them were written and hashed before the pages were read closely; the words the sense asks for were
  already known from this file, so this is not a blind test. AI agents read the glosses on the scans; no person has checked them. No image is copied here.

## Correction of 2 January 2027: clear text of the two letters of April

An AI reader who had not seen our text copied the clear Dutch of both letters again from the register (`inv. 8590`, scans 0023R-0024R and 0037L-0038R). `april1678/1678-04-19_reading.md` began in the middle of the letter and left out 25 lines of clear text that stand before it on scan 0037; they are now given in both languages. Wrong words: *emineren* is *elimineren* on the page; *deze conduite* is *deze ver..... conduite*, where the copyist himself put dots; *geroepen ben* at the end of the first letter: *ben* is not on the scans. *Bourquemaine* is *Bourguemaine*, and *de* was missing before *Secrete besoignes*. The dates, the cipher numbers and the counts are the same. No person has compared the text with the scans. The letter of February was not part of this check.

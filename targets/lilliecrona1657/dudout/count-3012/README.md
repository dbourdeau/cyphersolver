# lilliecrona1657: the 71 holes beside the chancery glosses and the print of 1908 (30 December 2026)

Issue #4889: a word written by the decipherer of the time beside the cipher, for the same passage, counts as read. The chancery wrote its reading beside most runs of these letters.
Viktor Kvant's corpus D (`research/kvant_zenodo_2026-12-05/lilliecrona1657/D_corpus/D/`) holds a transcription of those glosses, made before the key was found. The glosses had been used as a check of the key, not in the word count.

PR #3826 (open, 28 December) changes this folder. It makes 109 words that rest on a number marked `?` holes, takes 48 = y and 52 = null, and counts 817 of 998. So we count on both states of `reading.txt`, and change no file outside this directory.

| Count | On `main` (999 words) | On PR #3826 (998 words) |
|---|---|---|
| Key alone, as filed | 928 (92.9 %) | 817 (81.9 %) |
| Key alone, without *inuurier* (see below) | 927 | 816 |
| **A. Key or gloss, the gloss in agreement with every sure group** | **932 (93.3 %)** | **839 (84.1 %)** |
| B. A, and the words where the gloss puts right one sure group | 940 (94.1 %) | 848 (85.0 %) |
| C. B, and the words from the print of 1908 (a question, not our count) | 975 (97.6 %) | 967 (96.9 %) |

The 95 percent bar is 950 words on `main` and 949 on #3826. A and B stay under it; C passes it.

PR #3826 decided on 28 December that words given by a gloss or by the print stay holes. The answer in #4889 is of 29 December, so we ask again. That PR lists 16 gloss words; ours are fewer because we also ask that the words on both sides agree.

On `main`:

- **A, five words:** *nådigste*, *migh*, *militien*, *strömen*, *emot*. At one group in each the number was already marked unsure (`?` in `transcription.txt`, or a row of `transcription_fixes_B_gloss_or_unclear.tsv`).
  For *migh* and *militien* that mark rests only on the second file, whose candidates were partly suggested by the glosses, so these two are the weakest.
- **B, eight words:** *Racocy*, *att*, *proponerat*, *försäkrat*, *ingalunda*, *frampt*, *expedition*, *conditioner*. The writer's cipher is sure and has one group wrong, left out or added.
- **Taken off:** *inuurier* (101|22), counted as read, has *u* for *i*; the gloss (marked `?`) and the print have *iniurier*. `reading.txt` is not changed. Three more words counted as read have one wrong letter, but do not stand beside a hole and are left in:
  *welligh* (087|9, Wellingh), *zaporovieke* (099|4, Zaporowiske), *pålend* (088|H25, Pålandh).

## The print (count C)

*Архив Юго-Западной России*, part III, vol. 6 (Kiev 1908), archive.org `arhuzr_3_6`, nos. CII (pp. 287-292), CVI (pp. 306-311) and CVII (pp. 318-319), prints three of the letters from the Swedish State Archives. Its note on p. 287 says that
the words in italics are in cipher in the original, and that the royal chancery deciphered them, sometimes not quite exactly. NOTES.md already names the print; a full comparison was open.
Pages 087-092 are a second copy of the letter of 12 June with more words in cipher. Some of these stand in roman type in the print, so they were in clear in the copy that was printed (*choquerat*, *behålla*, *Gesandter*).

The print has 47 of the 71 words at the same place, each at most one group away from the cipher: the 13 of A and B, and 34 more. Without the words of pages 087-092 that rest on B or on the print, the count on `main` would be 961.
On #3826 it also has 102 of the 111 further holes: 100 of the 109 words that rest on a `?` number, *betygat* and *vnderdånigheet*. Page 077 was not found in the print.
The print supports the two key changes of #3826: it has *betygat* where 48 = y gives *behygat* (091|V1), and *fadren wähl vptogh* without the stray *d* of 52 (088|H7).

**Question to the maintainers:** does this edition count as a clear copy of the same message? If it does, 975 of 999 words are read on `main`, or 967 of 998 on #3826.

Twenty-four holes of `main` stay open in every count: two or more groups differ (*thdm*, *hhewe*, *moldawea*), single stray letters, and words cut by a page that is not in the series.

## Control

Thirty words read by the key, drawn at random from the glossed runs (`random.Random(30122026)`), are in `control.tsv`.

| | Same word | Other word | None |
|---|---|---|---|
| Glosses as transcribed in corpus D | 18 | 11 | 1 |
| of these, glosses without `?` | 16 | 1 | |
| Print of 1908 | 28 | 2 | 0 |

The two misses of the print are spellings of names (*Chmielnicki*, *Ungerna*). So most of the wrong glosses are glosses that the transcription marks as unsure; the print reads the same decipherment much better.

## Method and limits

- `RULE.txt` and `HOLES.tsv` were written and hashed before the gloss column was opened; `RULE-PRINT.txt` after A and B were decided and before the print was opened. We had read NOTES.md and `reading.md`, so the expected words were known.
- `RULE.txt` lets a group marked `?` differ. We were stricter once: *eqpedition* is in B, because NOTES.md calls its `14?` clear in ink. *order* beside the gloss *ordre* is taken as the same word.
- One AI agent decided all 71 places, from the transcribed glosses and the page images of the print. The manuscript was not opened. No person has checked this.

SHA-256: `RULE.txt` aa61c0a8e90e8ac296a338c4540e6150948b16409e7363637fa24fd6b81f69ce; `HOLES.tsv` addfeb00bdc005c47f777164116926fbe2ed47b0e29fd894f8aa859d1d3f1656; `RULE-PRINT.txt` 72ef373b0f660089cc44ee19b520d811a6e96dc5b7d3cdb50d2a88256f969bcd.

`decisions.tsv` has the 71 holes of `main` with groups, gloss, printed word, page and decision; `decisions-pr3826.tsv` has the 111 further holes of #3826 (head b9e27d1da63). These were decided with the same rules, but after the glosses and the print had been read.

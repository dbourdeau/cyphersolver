# Coenraad van Beuningen to Johan de Witt, 2 December 1653 (Nationaal Archief 3.01.17, inv. 2011)

Status: read in part (contributed by Chen-Yu Chu, issue #1206, recorded 5 Dec 2026; write-up page owed)

Three lines of number cipher in a letter of Coenraad van Beuningen, Dutch envoy in Sweden, to Johan de Witt, Uppsala,
2 December 1653, with two short comparison passages from letters of 18 October and 16 December 1653. The reading, the
table and the transcription are the contributor's; the review rebuilt the decode from them (`decode.py`) and did not
see an image.

## The document

- **Shelfmark.** Nationaal Archief (The Hague), Archief Johan de Witt, 3.01.17, inv. 2011. Main passage: digital image
  0058 (2 Dec 1653, Uppsala). Comparison passages: image 0041 (18 Oct 1653, Stockholm) and image 0063 (16 Dec 1653,
  Uppsala). The letters are printed in *Brieven geschreven ende gewisselt tusschen den heer Johan de Witt ... en de
  gevolmaghtigden van den staedt der Vereenighde Nederlanden*, deel 5 (1725), pp. 277, 251 and 282 (archive.org
  `brievengeschreve05witt`); the edition prints runs of dots where the manuscript is in cipher, so it carries no
  plaintext of the cipher words.
- **Images.** Not seen in the review: `nationaalarchief.nl` and `archive.org` refused the connection from the review
  environment (HTTP 403 through the proxy). Everything below about the images is the contributor's statement.
- **Language and subject.** Dutch; the letter discusses negotiations with Poland and the likely reaction in Sweden.

## The system and the key

Number groups for single letters (several homophones for the vowels and the common consonants), colons between
enciphered words, and a few three-digit groups for whole words (113 Nederlandt, 127 Denemarcken, 134 Sweden, 144
Polen, 157 Engeland, 170 Vranckrijck). `key.tsv` has 57 groups with their tier:

- **earlier table**: values set from the interlinear readings of letters of 1653 in inv. 2010 (the contributor's
  "earlier table", 19 of the 30 positions of the 2 Dec passage);
- **other letters**: values taken from glosses in the 31 May 1653 postscript (144 = Polen, matched with p. 160 of the
  edition; 49 = r from "contract"), the 4 Oct 1653 letter (Bibliotheecq, cabinet, onlustich, was) and an earlier letter
  (36 = m from "commodi"): 7 of the 30 positions;
- **proposed**: 4, 5, 20, 21, 32, 46, 55, 57, 58, proposed by the contributor in these passages; 4 of the 30 positions
  of the 2 Dec passage (4, 55, 57, 58). Each is fixed by the word it stands in, so it cannot test the reading.

The contributor also notes that 22 in "onlustich" aligns with c where the earlier table gives g, and that the u/v value
of 57 is a normalization of a French loanword.

## Reading

`decode.py` rebuilds the three passages from `key.tsv` and `transcription.txt` (`decode_output.txt`):

| Passage | Groups | Decode |
|---|---|---|
| 2 Dec, image 0058, line 1 | `4,34,33,27,7,37,11,29,15: 35,17,52: 144:` | alliancie met Polen |
| 2 Dec, line 2 | `13,7,52: 48,63,11,31:` | dat Rijck |
| 2 Dec, line 3 | `39,55,57,17,49,52,58,49,15: {soude by} 134:` | ouverture {soude by} Sweden |
| 18 Oct, image 0041 | `37,27,15,52: 16,17,37: 9,17,46,55,6,18,36: {tot} 5,20,21,7,29,48,17,50` | niet een bequaem {tot} affaires |
| 16 Dec, image 0063 (manuscript) | `144 ... 50,15,17,49: 46,54,7,34,63,11,32: 52,17: 22,7,17,38:` | Polen ... seer qvalijck te gaen |
| 16 Dec (1725 edition) | the same, 54 as in the manuscript | Polen ... seer qvalijck te gaen |

Contributor's reading (his spelling, lightly regularized): "De handelinge van eenige [alliancie met Polen] is seer
bedenkelyck, sonderlinge in desen tydt. [Dat Rijck] is in quaedt postuur tegenwoordigh, ende de minste [?ouverture]
soude by [Sweden] byster qualyck opgenomen werden"; in English, negotiating any alliance with Poland calls for great
caution; that kingdom is in a poor position, and the slightest overture would be received very badly by Sweden. The
18 Oct phrase is "no one fit for public business"; the 16 Dec phrase is "seer qualijck te gaen" (going very badly).
The text around the cipher is the contributor's restoration from the edition; it was not checked here.

**Counts.** The 2 Dec passage has 30 groups (checked by `decode.py`: 19 earlier table, 7 other letters, 4 proposed) and 7
cipher words: *alliancie, met, Polen, dat, Rijck, ouverture, Sweden*. Under the 19 Nov rule five are sure (every value from
a gloss or a word code); *alliancie* (4) and *ouverture* (55, 57, 58) contain proposed values and count as probable.
5 of 7 = 71.4%, so the class is **read in part**, below the 95% bar. The comparison passages are not counted.

**Spelling of qualijck.** The manuscript's second group is 54 (v), as in the edition, on the full-size scan (issue #1907,
two AI readers; the contributor first read it as 59 (w)); with the table the literal form is *qv-*. The contributor takes
it for *qu-* (55/58 = u); the last group is read 32 in the manuscript with 82 possible. Not decided here.

## Letter of 10 May 1653, Stockholm (inv. 2010, view 33): added 25 Dec 2026

A fourth passage, read with `key.tsv` **unchanged**. Contributed by Brice Dudout with Claude agents.

**The letter is in print.** *Brieven ... Johan de Witt ... en de gevolmaghtigden*, deel 5 (1725), p. 141, prints most of the
passage in clear without marking it as cipher (archive.org `brievengeschreve05witt`, OCR text; the page image was not
seen). What the print reads at the place:

> welcke sy van hier souden konnen trecken. Want 't geen ick aengaende de saeken van Denemarcken, ende het beswaerlyck
> ende langhsaem inkomen van de Schattingen op den Ryksdag geconsenteert overgeschreven hebbe, is volkomen seeker.

(OCR errors corrected by eye.) The manuscript has 71 cipher groups here (`transcription.txt`, `decode_output.txt`):

| Groups | Table gives | Reading | 1725 print |
|---|---|---|---|
| 26 | waertoe ?il en macht onbreeckt | waertoe {w}il en macht onbreeckt | **absent** |
| 15 | schaersheijt, gelt | schaersheyt van gelt | **saeken van Denemarcken** |
| 30 | rijxdagh, geconsenteert, geschreven | the same | Ryksdag, geconsenteert, overgeschreven |

With the print around it: *... souden konnen trecken, waertoe wil en macht onbreeckt. Want 't geen ick aengaende de
schaersheyt van gelt ende het beswaerlyck ende lancksaem inkomen vande schattinge op de rijxdagh geconsenteert heb
geschreven, is volkomen seecker.* In English: ... could draw from here, for which both the will and the means are lacking.
What I have written about the shortage of money and the difficult, slow collection of the taxes granted at the Diet is
entirely certain.

**Counts.** 10 cipher words: 7 sure (*en, macht, onbreeckt, gelt, rijxdagh, geconsenteert, geschreven*), 3 probable, none unread: 7 of 10 = 70%,
with the 3 probable words counted as holes. Under the read bar, so this letter counts as decoded, not read. No group of the seven sure words has a proposed value.
- **Full-size scan (25 Dec 2026, AI review for the maintainers, not a person).** The copies were made from a 2000 px view. On the archive's
  5000 px image the 4 of the blotted fourth group shows through the blot, so it is 49 (r), and the group first read 33 in *onbreeckt* is 31 (k)
  with its comma run into the figure. The unchanged table then gives *onbreeckt*; the count was 6 of 10 before.
- *waertoe*: still not a sure word: its second group is 5 = a, a value the table marks as proposed (from *affaires*, 18 Oct).
- *wil*: 60 is clear on the scan but not in the table (59 is w); the value is not added to `key.tsv`.
- *schaersheyt*: uses 4 = a, a value the table marks as proposed. This word is an occurrence outside the passages from
  which 4 was proposed.

**What checks the table.** The three words of the last row (30 groups) agree with the clear words printed in 1725. The
contributor's issue does not cite p. 141. No shuffled-key control and no held-out protocol were run.

**Method.** Two AI agents transcribed crops of a 2000 px view without the key, the edition or each other's copy. Both
found 71 groups. They differed on 13/17 (line 1) and 48/28 (line 4), settled by a third look at an enlargement (17, 48).
No person checked the image. Images are not committed.

**Prior art checked (25 Dec 2026).** This repository (targets, ledger, issues and pull requests searched for Beuningen,
Witt and the date): nothing on this letter found. Not consulted: Fruin and Japikse, *Brieven van/aan Johan de Witt*
(1906-1922); DECODE.

## Two letters of January 1654 (vol. V pp. 291 and 294): added 25 Dec 2026

Found by warrofua, with Anthropic Claude (issue #3756, CC BY 4.0 by the statement in issues #3719 and #3726), in the edition of 1725, which prints the
numbers bare. Read with `key.tsv` **unchanged**. The numbers were compared with the page images in the review: no difference.

| Letter | Groups | Table gives | Reading |
|---|---|---|---|
| Uppsala, 9 January 1654, p. 291 | `7,33,34,28,7,37,52,27,15 {met} 144` | alliantie {met} Polen | the same |
| Uppsala, 16 January 1654, p. 294 | `5,34,33,28,8,38,12,29,19,36,15,52,144` | alli?ncie met Polen | alli[a]ncie met Polen |

> Ick kan niet naelaeten te seggen, dat ick met bekommernisse ben over 't handelen van **alliantie** met **Polen** in desen tydt, dat Ryck is tegenwoordig
> soo gesteldt ende gelegen, dat ick niet weet, wat voordeel met het selve is te doen

I cannot but say that I am uneasy about treating of an **alliance** with **Poland** at this time; that kingdom is now in such a state that I do not know what
advantage there is in it.

> Ick verneem gaerne, dat omtrent de **alli[a]ncie met Polen** langhsaem gegaen wordt

I am glad to hear that they are going slowly about the **alliance with Poland**.

**Counts.** 9 January: 2 of 2 cipher words, every value from a gloss. 16 January: 2 of 3; *alli[a]ncie* has 5 = a, a proposed value, and 8, which is not in the
table (8 = a would fit beside 6 and 7). *alliantie* of 9 January is an independent support for *alliancie* of 2 December.

**The same table in print.** Issue #3730 quotes a table which R. Fruin printed in 1906 (Brieven van Johan de Witt I, p. 72) for the letters between De Witt and Beverningk.
It has the same value for every one of the 51 letter numbers of `key.tsv`, the proposed ones included, and gives 1-8 = a and 60 = w (targets/beverningk1653). We have not
seen Fruin's page. If it is confirmed, the values marked "proposed" here have a source and the counts of all the letters can be raised.

## Prior art

None found by the contributor in this repository's ledger, leads or the public issues and PRs; other Van Beuningen
material is `targets/beuningen1676` (1676, another key) and a 1657 letter to De Witt in another repository
(NoAutopilot/cipher-lab PR 11), neither of which this key was taken from. DECODE, Cryptiana, Lasry and the edition were
not searched in the review. The letter is in no catalogue entry or lead of this repository (searched by shelfmark and name on main of 5 Dec 2026).

## Remaining gaps

- 10 May 1653: the proposed values 4 (*schaersheyt*) and 5 (*waertoe*), and the value of 60 (*wil*) - blocker: no-key-material; the figures are clear on the full-size scan, only a gloss or a table can confirm the values
- alliancie and ouverture: the proposed values 4, 55, 57, 58 (and 5, 20, 21 on 18 Oct) - blocker: no-key-material; each is fixed by the word it stands in, only a gloss of these groups in a sibling letter would anchor it
- 16 January 1654, alli[a]ncie: 5 is a proposed value and 8 is not in the table - blocker: no-key-material; Fruin's table (1906, p. 72), if confirmed, gives both
- 16 Dec qualijck: the last group 32 or 82 - blocker: illegible; 59/54 settled as 54 (issue #1907)
- The rest of inv. 2011 and the fourth run of dots on p. 277 of the edition: any further cipher beyond the three lines was not transcribed - blocker: no-key-material; the contributor claims only the passages listed

## Escalation

- [x] siblings: the contributor built the key from the glossed letters of inv. 2010 and 2011 (31 May, 4 Oct 1653 and an earlier letter); 2 Dec has no gloss
- [x] clear-pages: no clear copy of the cipher words; the 1725 edition prints dots at the cipher places
- [x] known-keys: no published key of this series found by the contributor; `targets/beuningen1676` is another decade and was not applied
- [x] print: the 1725 edition gives the clear text around the cipher (dots at the cipher places); one web search of 5 Dec 2026 (Van Beuningen, De Witt, 1653, decipherment, Tomokiyo) found nothing; DECODE, the Cryptiana pages and Lasry's list were not opened (blocked from the review environment)
- [x] key-rebuild: the earlier table and the extensions are the contributor's rebuild from the interlinear readings
- [n/a] retry: no group of the three passages is unread; a held-out test on a glossed 1653 passage not used for the table (frozen first, `tools/holdout`) has not been made, and the table was extended after the passages were read

## Transcription doubts

Source of the checks: the contributor only (issue #1206); no image was seen in the review. Issue #1907 read the three passages on the full-size scans (AI agents; no person checked the images).

- 34 (2 Dec, line 1, second group) - read: 34 (l); checked: image (contributor, by the crop alone), decode; the first reading differed, the contributor settled it on the crop
- 39 (2 Dec, line 3, first group) - read: 39 (o); checked: image (contributor), decode; settled on the crop alone
- 54 (16 Dec, second word) - read: 54; checked: image (issue #1907, two AI readers), print, decode; the contributor read 59. In this hand a closed bowl on 4 looks like 9 (the reporter misread 34 as 39 and 134 as 139 for that reason)
- 32 or 82 (16 Dec, last group of the second word) - read: 32; checked: image (contributor), decode; the handwritten shape may be 82, the print has 32
- 57 (2 Dec, line 3) - read: v (u/v); checked: image (contributor), decode; the value is a normalization of ouverture and not a settled homophone

## Files

- `transcription.txt`: the cipher groups of the three passages, as given in the issue.
- `key.tsv`: group, value, tier, basis.
- `decode.py`, `decode_output.txt`: the mechanical decode and the tier counts.
- `profile.json`: the fixed-field record.

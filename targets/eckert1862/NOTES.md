# Eckert ledgers: War Department cipher telegrams, 1862-1867 (catalogue 648)

Status: in progress

Catalogue 648: the telegram ledgers and cipher books of Thomas T. Eckert, head of the War Department telegraph
office, Huntington Library, Thomas T. Eckert Papers (mssEC). Transcribed by volunteers of the Huntington's
"Decoding the Civil War" project on Zooniverse (2016-17); the planned third phase, deciphering with the cipher
books, has not been reported done (searched 27 Oct 2026). This folder holds that third phase as far as it has gone.

## What the ledgers hold

The Huntington Digital Library (CONTENTdm collection `p16003coll11`) has all 67 Eckert items online, and every
ledger page carries the volunteers' transcription in its `transc` field ("Transcription text provided by the
volunteers of Decoding the Civil War (2016-2017)"). `harvest.py` pulls them through the public dmwebservices API
into `data/items/<pointer>.jsonl` (git-ignored, rebuilt by the script); `corpus.py` splits the pages into telegrams
(`data/telegrams.jsonl`) and writes `ledgers.tsv` and `codewords.tsv`.

The ledgers are **not in route cipher**. Sent and Received ledgers alike give each telegram with the route
transposition already undone, in reading order, with the **code words still in place** and the check or padding
words at the end:

> For Andes Gunboats and Cavalry ordered up the Tenn River to destroy bridges ... almost impassable Alden light snow falling
> (mssEC 01, War Dept Ciphers Received, 7 Feb 1862, Halleck to McClellan)

So the open layer is the code vocabulary, a code, not a cipher. Two kinds of ledger:

- **Coded ledgers** (the operator's copy, code words left in): mssEC 15, 20, 22, 23, 24, 25, 35, and others still
  being harvested. Between 5% and 20% of their words are code words of the printed book.
- **Received ledgers already decoded** (mssEC 08, 09, 12, 13, 32): the texts are in clear; only about 1% of words
  match the code list, and those are false hits (Washington, Winchester, White as ordinary words).

## Source and terms

- **Credit.** Thomas T. Eckert Papers, mssEC (the item number stands with each telegram), The Huntington Library, San Marino, California. "Transcription text provided by the
  volunteers of Decoding the Civil War (2016-2017)" (the catalogue note in the item records).
- **The Library's terms**, "Use of Materials and Reproductions", as shown on the Huntington Digital Library
  (<https://hdl.huntington.org/>, page saved 14 Oct 2026; the notice is dated March 2015). The Library owns the objects, in most
  cases not the copyright, and says that it "cannot grant or deny permission to publish". No permission is needed to quote
  unpublished manuscripts. It asks for credit with the item named, and to be told (reference@huntington.org) when a whole letter
  or a large part of a manuscript is published. It leaves the question of rights to the person who publishes.
- **The volunteers' text.** We found no separate licence for it. The item records send the reader to
  <https://www.huntington.org/library-rights-permissions>; that page refused our request on 22 Dec 2026, so what it says now is not
  checked here.
- No image is in this folder.

## The keys in the Eckert papers

The printed "Cipher for Telegraphic Correspondence" gives route tables (blind words, line indicators, routes for
5 to 10 columns) and pages of printed code words, two per line, with the **meaning written in by hand**. The same
printed words were refilled with new meanings for each issue. What the papers hold:

| item | what it is | fits |
|---|---|---|
| mssEC 41-45 (Cipher Book #1, 5 copies) | one filling: Juno = Lt Gen U. S. Grant, Andes = Fort Donelson, Alden = Indiana, Knox/Knave = Maj Gen B. F. Butler | 1864-65 traffic |
| mssEC 46 (Book #1, 6th copy) | a different 1864 filling (Atlanta campaign places, Rebel generals), pages glued over | Sherman's 1864 traffic (not checked) |
| mssEC 38 (Generals and Places, S. B. Fairchild, New Orleans) | Banks's Department of the Gulf, 1863 (Port Hudson, Brashear, Opelousas) | Gulf 1863 (not checked) |
| mssEC 47-48 (Book #2) | selected 112-entry extraction; two copies checked for Java = Johnston | selected Feb 1864 telegrams U1 and pp9-10 (see 12 Nov addition); catalogue dates alone do not date every entry |
| mssEC 49-66 (Book #5, 16 copies) | copy mssEC 51 transcribed (`addition_2026-12-23/`) | most of mssEC 20 and 21, Dec 1865 - Jul 1867 |
| mssEC 67 (Book #9) | existing verified extraction | T1-T11 of mssEC19 pp1-7 |
| mssEC 37, 39, 40 (handwritten) | post-1866 codes ("Act of Congress of July 1866") | 1866-67 |
| mssEC 36 | Stager's memoranda: who held which key where | index to the keys |

`key_book1_mssEC43.tsv` is copy mssEC 43 transcribed whole (427 vocabulary rows, routes, time code, numerals,
holders: Stager, Eckert, Bruch, G. H. Smith, W. G. Fuller, Beckwith with Grant, Armies of the Cumberland and the
Ohio). Transcribed by a subagent from the page images; readings it marked uncertain carry `?` in the file. Not yet
checked against a second copy line by line.

## Known key applied: Book #1 on the Fort Monroe ledger (mssEC 25)

`decode.py` puts the Book #1 meaning after every code word. On mssEC 25 (Fort Monroe, Ciphers Received and Sent,
3 Feb 1864 - 6 Apr 1865; 924 telegram blocks) it reads:

> for Juno[Lt Gen U. S. Grant] despatches from Flora[Newbern] all quiet at fortune[Newbern] ... poplar[Deserter]
> piloted[Capture +ed] ... whisky[Troops] being forwarded peasant[By the way of] Horace[Weldon] to Galway[Richmond]
> & Welch[Rail Road] seized for that purpose Zebra[Period] ... webster[Signature]
> (Sheldon, Fort Monroe, to Beckwith at Culpeper, 27 Apr 1864)

19.4% of the ledger's words are replaced by the key (14,285 of 73,454). That figure is a count of code words, not
a measure of the reading: it includes false hits on clear words (place names in the headings, ordinary words
that are also code words), and it does not count the code words the book lacks (Harrow, plague, Rowley, Knocks in
the telegrams above). Book #1 also fits mssEC 20 (Sent, Dec 1865-Jul 1867: Galway = Richmond, Frog = New York).
(23 Dec 2026: only a few telegrams of mssEC 20 are in Book #1 or #2; most are in Book #5, see below.)
No telegram has yet been measured against the read bar.

## The 1862 telegrams: the key is not in the papers

mssEC 15 (War Dept Ciphers Sent, Feb-Jul 1862), mssEC 01 and mssEC 24 (Fort Monroe 1862) use the same printed
words with other meanings. "For Andes" is McClellan (Lander's telegrams; "Andes plans as to Twinkle have
succeeded"), "Alden" signs Halleck's St Louis telegrams, "Twinkle" is a place on Lander's front (Romney in the
context), "Whistle" the enemy. Book #1 gives Andes = Fort Donelson, Alden = Indiana, Twinkle = organize: the 1862
filling is a different one, and no surviving Eckert book carries it. mssEC 22 (Army of the Potomac, Aug 1862-Apr
1863) is a third filling again (Adam, Abel, Argyle, Austria are frequent, not as states).

Route for these: rebuild the 1862 meanings from the telegrams that the Official Records print in clear (OR series
1 vols 5, 7, 10, 11, 12 for Feb-Jul 1862), word by word against the ledger copy (key from external plaintext), then
from context for the rest. The Received ledgers of the same months may also hold the decoded form of the same
telegrams (adjacent plaintext). Neither has been done: the archive.org and eHistory OR texts did not come through
from this machine on 27 Oct.

## Read share over cipher words only (16 Nov 2026)

Recount for the rule that the read share counts cipher words only. Each reading file (`reading/mssEC19_p1-7.md`,
`addition_2026-11-12/reading/{U1,U2,U3,McPhail,Grant}.md`) holds the telegram text alone: the ledger's operator heading
and the check words after the signature are already outside the body (see each `_notes.md`), and the heading line
inside a telegram ("Washington, February fifth ... For Colonel McCallum"), the addressee, the forwarded message in
McPhail and the signature are code words read with the keys, so they are cipher. There is no clear text in the
measured body. Recounted by hand: T1-T11 665 words, 0 holes (1.0); U1 34/0 (1.0); U2 25 words, 1 hole [?unity]
(0.962); U3 35 words, 6 holes (0.854); McPhail 261 words, 3 holes (0.989); Grant 58/0 (1.0). Nothing changes: no figure,
no state, no class; `v10_relabel.py` already gives these figures from the whole body ("not split" in its tsv means
there is no marked clear text, not that clear words are counted). The one-line headings the reading gives each
telegram in `reading/mssEC19_p1-7.md` ("To Sheldon, Fort Monroe, twenty-seventh January") are the ledger's own and
carry no hole, so they would not change the figure either way.

## Remaining gaps

- Corpus: harvest of the 67 items still running at the time of writing; telegram counts per ledger in
  `ledgers.tsv` once complete. Blocker: none.
- 1862 coded ledgers (mssEC 15, 01, 24, 22): code meanings not in the papers. Blocker: no key material in the
  papers; workable from the Official Records and the decoded Received ledgers. (22 Dec 2026: mssEC 22 and the No. 10
  part of mssEC 16 now have a rebuilt table, see the last section but one.)
- 1864-65 coded ledgers (mssEC 25, 20): Book #1 applies (27 Dec 2026: mssEC 23 is of 1863 and in Nos. 10 and 9 and a
  field cipher, see the section of 27 Dec) (mssEC 35, the "Dana" ledger, is in `targets/eckertdana1864`:
  twelve telegrams in Book #2, four in Book #1, four in a book not held); code words missing from the book, header and
  signature false hits, and a per-telegram reading measure are still to do. Blocker: none.
- mssEC 46/38 fillings not transcribed (Book #2 is whole in `targets/eckertdana1864`, Book #5 in `addition_2026-12-23/`). Blocker: none.

## Escalation

0a steps tried: sibling and key search in the same papers (done: Book #1 fits 1864-65; the 1862 filling is absent);
clear pages (the decoded Received ledgers, to do); print (Official Records, to do); key rebuild for 1862 (to do).

## Files

- `harvest.py`, `corpus.py`, `decode.py`: harvest, corpus split, key application
- `key_book1_mssEC43.tsv`, `book1_words.txt`: Cipher Book #1 (mssEC 43) transcribed
- `ledgers.tsv`, `codewords.tsv`: per-ledger counts
- `decoded/mssEC25.txt`: Book #1 applied to the Fort Monroe ledger (draft, unchecked)
- `WORKLOG.md`: dated steps

## Contribution by WAINUT (27 Oct 2026)

Contributed by WAINUT (https://github.com/WAINUTAI), a Dutch AI company. The work was done with AI language-model
agents. The ledger pages and the key were checked against the Huntington page images, and a second agent repeated
the decode with its own code from its own reading of the key book. This section adds one more coded ledger and the
key that opens it: **mssEC 19, War Department Ciphers Sent, 27 Jan - 2 Dec 1864, read with Cipher Book No. 9
(mssEC 67)**, pages 1-7 so far. The text above and the files above are unchanged. The new files follow the folder's
layout (listed under Files below).
`profile.json` gains one document, two `outcome.texts` entries, `outcome.key_file`, credits and dated solution steps;
the existing entries are untouched.

What is new here, in short: 9 of the 11 telegrams read on pp. 1-7 are printed in clear in the Official Records, and
the two that are not (T1, T3) are minor staff telegrams. The value of the contribution is identifying Cipher Book
No. 9 as the key of mssEC 19, which carries forward to pp. 8-400 of the ledger.

### The ledger and the key

- **Ledger.** Huntington, Eckert Papers, **mssEC 19** (Huntington Digital Library item 9302,
  <https://hdl.huntington.org/digital/collection/p16003coll11/id/9302>), "War D[epartment] Ciphers Sent Jany 27th
  1864 to Dec 2", about 824 telegrams on 400 pages (catalogue note). The volunteers' transcription is in each page
  record, as for the ledgers above; `ledgers.tsv` now lists it (415 page records, 405 transcribed, 876 telegram
  blocks, 72,530 words, counted as in `corpus.py`). `transcription/mssEC19_p1-7.txt`
  copies pages 1-7 (14 telegrams, Huntington tel001-tel014). We checked pp. 1, 3 and 4 word for word against the page
  images (IIIF canvases 8893, 8895, 8896) and found no difference. Pages 2 and 5-7 rest on the transcription.
- **What the Sent ledger holds.** As said above for the other ledgers, the words are in reading order with the code
  words in place. On p. 3 the telegram is laid out five words to a row, as a grid ready for the route, so this
  ledger copies the message after the code words were put in and before the route transposition. Only the code
  layer is open.
- **Key.** Cipher Book No. 9, **mssEC 67** (item 1750, 37 canvases; "Cipher for Telegraphic Correspondence ...
  [Cipher Book #9]"): printed code words two to a line, with the meaning written in by hand between them, so the
  left and right word of a line share one meaning. The same key is printed in W. R. Plum, *The Military Telegraph
  during the Civil War* (1882), vol. 1, appendix "Cipher Number Nine Complete" (archive.org `cu31924092908742`). A
  first pass used the Plum OCR. Every code word used in pp. 1-7 was then read on the book images (canvases
  1719-1744). `key_book9_mssEC67.tsv` lists them with the canvas, and the time words (canvas 1720).
- **Book #1 does not fit these No.9 telegrams.** In Book #1 (`key_book1_mssEC43.tsv`) Pagan is Battery, Applause is Big Sandy,
  Vernon is Point and Relay is Evacuate. In No. 9 they are Washington, Halleck, Major General and Cavalry, which is
  what these telegrams need. This is message-specific: U2 below instead uses No.1; U1 uses No.2 (12 Nov update).

### Result: pages 1-7

`python decode_book9.py` writes `decoded/mssEC19_p1-7.txt` (T1-T11, line by line) and
`decoded/mssEC19_p1-7_U1-U3_unread.txt` (U1-U3). The sentences are in `reading/mssEC19_p1-7.md`.

| tel. | page | to (for), from | date | in print |
|---|---|---|---|---|
| T1 | 1 | Sheldon, Fort Monroe (Butler), from D. H. Rucker | 27 Jan 1864 | not found in OR I/32/2 or I/33 |
| T2 | 1 | Smith, St Louis (Grant), Halleck | 28 Jan | OR I/32/2 p. 244 |
| T3 | 2 | Sheldon (Butler), from J. H. Taylor, chief of staff | 30 Jan | not found in OR I/33 |
| T4 | 3 | Willard, Chattanooga (Thomas), Halleck | 30 Jan | OR I/32/2 pp. 263-264 |
| T5 | 3 | Baldwin, Baltimore (Lockwood), Halleck | 1 Feb | OR I/33 p. 488 |
| T6 | 4 | Lt W. B. Kelly (Kelley and Sullivan), Halleck | 1 Feb | OR I/33 p. 489 |
| T7 | 4 | Baldwin (Lt Col Chesebrough), Halleck | 1 Feb | OR I/33 p. 488 |
| T8 | 5 | Baldwin (J. W. Garrett, B&O RR), Halleck | 1 Feb | OR I/33 p. 488 |
| T9 | 5 | Baldwin (Lockwood), Halleck | 2 Feb | OR I/33 p. 497 |
| T10 | 6 | Lawrence, Harpers Ferry (Sullivan), Halleck | 3 Feb | OR I/33 p. 503 |
| T11 | 7 | Sheldon, Fort Monroe (Butler), Halleck | 5 Feb | OR I/33 pp. 518-519 |

- **Eleven telegrams read.** Every code word in T1-T11 has a meaning in No. 9, and each telegram reads as English
  sentences (read_share 1.0, 665 words, measured with `research/reading_audit/v10_relabel.py`). The document
  (pp. 1-7, 14 telegrams) remains *read in part*. The original work left U1-U3 unread; the 12 Nov addition reads the U1/U2 bodies with other keys and retains six U3 gaps.
- **Nine are earlier solutions.** OR Series I prints T2 and T4-T11 in clear (`contemporary/mssEC19_p1-7_OR.txt`, from the
  archive.org OCR of vols. 32 pt. 2 and 33). For these the contribution is the pointer and the evidence that No. 9
  is the key of this ledger. T1 (Baker's cavalry on the way to Yorktown) and T3 (Parker's cavalry men and the
  recruits in Maine for Fort Monroe) are staff telegrams that we did not find in print.
- **Where the ledger and the print differ.** Village (= Major) for Brig. Gen. K. Garrard (T4). Vernon/Vermin
  (= Major General) for Kelley and Lockwood, where OR prints "General" (T8, T10); the clerk seems to use them
  loosely. OR adds "and burning" in T4. Antwerp is "Adjutant [General]" in the book and "Assistant Adjutant-General"
  in OR (T2).
- **Controls** (`python decode_book9.py --controls`, `decoded/mssEC19_p1-7_controls.txt`). For 64 of the 68 code-word tokens of
  the nine printed telegrams, the meaning appears in the printed text of the same telegram. With the meanings
  shuffled among the same code words (500 runs) the count is 4 to 24 (median 14). The four misses are the rank words
  above. Time words agree with the printed time in 6 of 8: T2 has Martha (1.30 p.m.) where OR has 1.24 p.m., and T7
  has Harriet (1 p.m.) where OR has 1.15 p.m. The second agent's own decoder and control, on its own reading of the
  key images, gave the same readings, and 39 of 42 hits against 2-19 for shuffled keys (a narrower count).
- **Corrections made in review.** T6 has Vermont (Brig. Gen.), not Vernon: checked on the page image. Hammer is Fort
  Monroe: it stands under the hand-written heading "Forts" (canvas 1735). Palate is the left word of the Yorktown
  line. Antwerp was found in the book (canvas 1729); it had first been inferred from OR. Vernon/Vermin is on page
  [22], not [21].

### Historical failed No.9 application on pages 1-7 (27 October)

`decoded/mssEC19_p1-7_U1-U3_unread.txt` shows these three telegrams with the No. 9 meanings where they exist. They
were not counted as read in that attempt. The old output is retained unchanged; current U1/U2 readings and U3 gaps are in the 12 Nov addition.

- **U1, Caldwell to "Nestor", 1 Feb.** No. 9 gives Nestor = Raleigh, Midas = New York, Bermuda = F. Sigel, Biscay =
  Jno. Pope and Peru = Wilmington. The second agent also read Walnut = Army, Salem = Flotilla, Lady = Galveston and
  Jaunts = Port Hudson in the book. Together these make no sense ("opinion of New York that Early ..."), so another
  word list was probably used.
- **U2, to S. H. Beckwith, 5 Feb.** Grapes, Plaster, Emily and Paradise were not found among the No. 9 meanings
  checked. Unity is a code word whose line has no meaning written in (canvas 1742). The rest is clear: "I leave here
  today and will report to you soon as possible. A. Anderson".
- **U3, Baldwin (for Lockwood), 5 Feb, prisoners of war passing through from Cleveland.** Pauline has no meaning
  written in. Quarrel = Pemberton and Ink = Abingdon do not fit, and Rodneyed, Abel and Viola are not in No. 9 as
  checked. Probably another list.

### Remaining gaps (this contribution)

- Most mssEC19 pp8-400 remain unattempted (22 Dec 2026: searched for No. 10 only; about 800 telegrams, February 1864 to December 1865, at least half in other books, chiefly Nos. 1 and 2; a task of its own). The 12 Nov addition reads the complete selected pp9-10 McPhail wrapper/report (14-15 Feb) and the 16 Feb Grant telegram; this does not promote the rest of the ledger. Blocker for the remaining pages: not attempted; key must be selected per message.
- U3: the heading is 10; six No.10 tokens remain without verified values. The matching key filling has not been located. (Closed 22 Dec 2026: all six read with the rebuilt No. 10 table.) U1 uses No.2 and U2 uses No.1. Their post-signature check wording remains separate and unresolved.
- Pages2 and5 remain unchecked against the transcription in this work. Selected U1/U2/U3 and both pp9-10 telegrams were image-checked for the addition; checking selected lower messages does not certify every other message on pp6-7.
- OR was not searched for T1 and T3 beyond vols. 32 pt. 2 and 33. D. H. Bates, *Lincoln in the Telegraph Office*
  (1907; archive.org `cu31924032766846`, OCR) was searched for T1, T3 and Cipher No. 9: T1 and T3 are not in it, and
  it does not discuss No. 9. It describes the twelve War Department editions in general, refers to Plum for the
  detail, and gives one example from No. 12 (key word "Blonde").
- The target stays in progress: pp. 8-400 are open, so this contribution does not make the target finished.

### The February 1862 filling: eleven code words (William Echols, issue #352, 9 Nov 2026)

William Echols (who worked with OpenAI's GPT-6.1 Sol in Codex) read two McClellan to Halleck telegrams of 14 Feb 1862 (2 PM and 11 PM, mssEC 15 pp. 27 and 28) by matching other ledger telegrams to the printed texts in the Official Records, series I, vol. VII. His values are in `key_1862_echols.tsv`: Alden = Halleck, Alvord = Buell, Saffron = Columbus, Andes = McClellan (already identified above), Myrtle = Cumberland, Mary = Tennessee, widow = reinforcements, Legend = Kentucky, Koran = Ohio, Bremen = Grant, Lonesome = Tennessee. His transcription of the two telegrams agrees with this folder's transcription of mssEC 15 (`transcription/mssEC15.txt`, pp. 26-28), which is the volunteers' text.

Checked here, against that transcription only: applying the eleven values to pp. 26-28 reads as sense. The 2 PM telegram to Alvord (p. 26) is closely parallel to the one to Alden (p. 27) and, with the values, asks Buell what reinforcements have been sent from Kentucky "to the expeditions up the Cumberland and Tennessee" and reports that ten thousand muskets are ordered "to Columbus, Ohio"; the 11 PM pair (p. 27 and p. 28) asks for the position and "intentions in regard to Tennessee", "what have you from Columbus". The parallel wording supports the values, since two telegrams with different names but the same sentences decode with the same words. Not checked here: the printed Official Records pages he cites (archive.org and the Huntington images are not reachable from the project), and the telegrams outside 14-16 Feb 1862. The final words Sarah and Francis are kept as apparent transmission words, as he suggests; they also stand after the signature of the companion telegram.

The class of the target does not change (still in progress; the 1864-65 Book #1 filling above is a different one from this February 1862 filling).

### Files (this contribution)

- `transcription/mssEC19_p1-7.txt`: the volunteers' transcription of pp. 1-7, with page and telegram markers.
- `key_book9_mssEC67.tsv`: the No. 9 code words used, read on the book images, with canvas numbers.
- `decode_book9.py`: applies the key and writes the decodes; `--controls` writes `decoded/mssEC19_p1-7_controls.txt`.
- `decoded/mssEC19_p1-7.txt`, `decoded/mssEC19_p1-7_U1-U3_unread.txt`: line-by-line decodes.
- `reading/mssEC19_p1-7.md`: T1-T11 as sentences.
- `contemporary/mssEC19_p1-7_OR.txt`: the nine printed clear texts (OR I/32/2 and I/33), for comparison.
- `ledgers.tsv`: row for mssEC 19 added.


## 12 November 2026: message-specific keys and a portable selected edition

Andrew Beling (`ajbeling`), with AI agents, adds a bounded update in
[`addition_2026-11-12/README.md`](addition_2026-11-12/README.md). Existing WAINUT/`lccompany` Book9 work,
William Echols's separate 1862 filling, original transcripts and old failed decodes are preserved.
Huntington holds/digitized the sources; Decoding the Civil War volunteers supplied the ledger transcription;
period operators and the printed Official Records supply prior readings. This is source collation, not first
historical plaintext recovery, a blind experiment, or a human scholarly review.

- **U1, p4:** Book2 gives the coherent Sedgwick/Kelley/Early message. Emendation Word -> World (the clerk wrote Word; World = West in No.2); Tobsy is
  treated explicitly as Topsy, half past twelve P.M. in No.2 (not Book1's midnight). OR I/33 p486 is an earlier
  printed clear text, found after the exploratory key reading; the ledger does not encode OR's extra General.
- **U2, p6:** heading1 and four image-verified Book1 mappings recover Washington, fifth, ten A.M., Colonel.
  `unity` stays unresolved. Body was already ordinary English. McCallum and Beckwith repairs are documented;
  no extra as is silently supplied to "soon as possible".
- **McPhail, pp9-10:** complete wrappers/report and forwarding request, with three explicit lexical doubts (whims, Greers, Dusty). Allen = 1 (Book No. 2 p. 26, misread Alton in the first key extract) and plain Provost Marshal were read on 13 Nov 2026.
  No.2 Java = Johnston is checked in two copies. **Two printed versions differ:** OR I/32 II p394 agrees on
  Johnston and has Greer's [?], while OR I/33 p559 has Beauregard and Green's. The ledger says 700 infantry;
  both printed versions say 780 Maryland Line. p394 lacks Hoke, p559 supplies it. All four relevant printed
  pages (including U1 and Grant) have been visually checked. See the three-witness table in
  [`printed_parallels.md`](addition_2026-11-12/printed_parallels.md); no historical accuracy verdict is inferred.
- **Grant, p10:** Book2 reading, source Grant restored. Manuscript Elliotts remains distinct from OR I/32 II
  p407 Ellet's; print also adds by the Government and General before Sherman. Post-signature check wording stays
  outside the body. The old verification JSON's indexed-only p407 limitation is corrected in this portable copy.
- **U3, p7:** actual underlined10 heading and six holes preserved. Plum p52 gives the red/blue/black No.10/9/12
  combined-key trail. Inspected available No.9 and Gulf fillings do not establish No.10; a matching table has
  not been located. [`U3_search.md`](addition_2026-11-12/U3_search.md) distinguishes inspected samples, unsearched
  holdings, contextual prisoner correspondence and the National Cryptologic Museum catalogue lead VF69-62.
  The later complete digitized Stager locality/account sweep found custody trails (Baldwin/Baltimore, Culgan →
  David/Pittsburgh), but no vocabulary table or direct locator. Its 1865–1867 date prevents assigning U3’s 1864
  codeword values from custody alone.

`decode_complete.py` verifies the frozen input hashes, reproduces the 175 earlier Book2 substitution tuples plus Allen = 1 (176),
adds four Book1 mappings, and writes all65 original lines with their literals. The selected key has112 entries,
not a complete No.2 vocabulary. Complete cipher/literal/reading files exist for all five items. Body word shares
are measured with the unmodified `v10_relabel.share` and retain conjectures as holes; the denominator excludes
operator headings and possible post-signature check tails, which remain explicitly documented. These are not
whole-ledger percentages. `profile.json` remains in progress with target-wide fraction unknown.

### Integration check (14 Nov 2026, PR #576)

Verified from the files by the integrating reader (an AI reader, not a person).

- **Reproduced.** `decode_selected.py` (176 substitutions) and `decode_complete.py` (180) re-run and leave every file
  unchanged; `SHA256SUMS` and `INPUT_SHA256SUMS` match; `measure_readings.py` gives the five body counts. A second
  decoder written from the two selected key files, without the contributor's code, gives the same 180 substitutions
  on the same lines.
- **Strict read share per telegram** (body words; headings and check tails outside): U1 34 of 34, U2 25 of 26 (0.962),
  McPhail 261 of 264 (0.989), Halleck to Grant 58 of 58, U3 35 of 41 (0.854). The contributor counted strictly; the
  figures stand. World for the clerk's Word is a one-letter emendation and keeps its word. No pooled figure is given:
  the ledger has about 810 more telegrams that were not attempted.
- **Images** (Huntington, `cdm16003.contentdm.oclc.org` IIIF, no bot check): Book No. 2 page 20, all 13 entries used
  (Pacific, Palmetto, Palmyra, Paxton, Pearl, Pedlar, Pekin, Pigeon, Pike, Pine, Poplar, Queen, Quicken) agree; ledger
  p. 4, the 34 words of U1 agree, and the clerk did write "Word". 47 of 47. The same page shows Pauline = Camp and
  Quarrel = Defeat in Book No. 2, which do not read in U3, as the addition says. Not re-checked: page 26 (Allen = 1),
  the other key pages, pp. 6, 7, 9 and 10 of the ledger, the Official Records pages, the Stager register.
- **What kind of result.** A reading with surviving period books (outcome method: read after matching with key from
  external sources), with the earlier readings visible: U1, the McPhail report and Halleck to Grant are printed in
  clear in the Official Records. No test was declared and none is claimed. The reviews in `REVIEW.md` are the
  contributor's own AI agents'.
- **One key, one entry.** `civilwar1862`, `union1864`, `army1865` and `ammen1864` hold other War Department telegrams;
  none holds mssEC 19 pp. 4-10. The Kanawha telegrams (`kanawha1863`) use a different route and word list.
- **Status.** Still in progress, no page: U3 waits on Cipher Book No. 10 (blocker: no key material), and the rest of
  the ledger is not attempted, which is workable. (22 Dec 2026: U3 is read.)

### Follow-up on the PR #576 notes (15 Nov 2026, Andrew Beling, with AI agents)

Looked at by one AI reader (Claude), not by a person.

- **Page 26 (Allen = 1).** Book No. 2, back fly leaf recto, page numbered 26 and headed "Numerals" (Huntington IIIF
  `p16003coll11:588`, 2000 px; sha256 `2b994137...6bd74`, the file listed in
  `addition_2026-11-12/source_records/SOURCE_URLS.tsv` as `book2_backrecto.jpg`). Read on the whole page and on an
  enlarged crop of the first rows: the first row is "Allen | 1 | Brown", then "Arnold 2 Brooks", "Austin 3 Benton". So
  Allen = 1, as the merged decoder uses. The printed text agrees: Official Records, series I, vol. 32, part 2, p. 394
  (Internet Archive `warofrebellion013202rootrich`), McPhail to Sharpe, Baltimore, 14 February 1864, has "Lee one month
  ago had 46,000", where the ledger has "Lee had Allen month ago had ...".
- **Two stale sentences in hashed files.** `addition_2026-11-12/REVIEW.md` (the "Other numbers" row: "Alton = 1 is clear
  in the key; the source word represented as Allen on p9 is not silently repaired") and
  `addition_2026-11-12/McPhail_reading.md` ("Lee had [one?; ledger Allen] month ago") were written before the 13 Nov
  correction. The counted reading `addition_2026-11-12/reading/McPhail.md` already has "Lee had one month ago", and
  `key_book2_selected.tsv` has Allen = 1. The two files are left unchanged because `SHA256SUMS` covers them; this note
  supersedes those two sentences. No count changes.
- **Cipher Book No. 10 (U3).** Searched further on 12 Nov 2026 (not in the merged folder): the George C. Marshall
  Foundation holds *Federal Army Cipher Books*, William F. Friedman Papers, Item 187 (catalogue record 15289,
  https://library.marshallfoundation.org/Portal/Default/en-US/RecordView/Index/15289), six colour PDF sections, 248 pages,
  public. Sections 1, 3, 4, 5 and 6 carry printed titles No. 1, No. 4, No. 5, No. 9 and No. 12. Section 2 has no title
  page; an attached slip reads "#10" and "I think this must be the 3d of the series No 12, 9, 10." It fails the No. 10
  test from Plum, *The Military Telegraph during the Civil War* (1882), vol. 1 p. 52 (Adam/Asia = McClellan in the red
  No. 10 layer): on section 2 p. 10, the "Rivers" table, read on the page image on 15 Nov 2026, Adam = Arkansas and
  Asia = Alabama, Abel = Aquia Creek and Austria = Big Sandy. (The 12 Nov worksheet had Asia = Havana and Abel = Squirrel
  Creek; the image gives Alabama and Aquia Creek. Neither is McClellan, so the verdict stands.) Its other entries for the
  six U3 words (Pauline, Quarrel, Ink, Rodneyed, Abel, Viola) were recorded as a rejected test and are not entered in any
  key. U3 still has no key: the six words stay holes. (22 Dec 2026: read with the table
  rebuilt from the ledgers.)
- **Official Records pages and the Stager register.** Nothing new beyond the 12-13 Nov checks already recorded above.

## 6 Dec 2026: 1862 code words from the Official Records (Brandon Murphy - zoomequipd, with Claude)

Folder `addition_2026-12-06/`; its README has the method, the tests and the list of printed volumes.

- **Method.** Each telegram of mssEC 01, 02, 03 and 15 (and, after the third test, mssEC 24) is looked up
  in the Official Records (archive.org OCR, 16 volumes) and aligned with its printed text; a ledger word standing against other printed words
  gives a code word and its meaning. Of 999 telegrams of twelve words or more, 643 were found in print;
  they are 518 different printed telegrams, since some were copied into two ledgers.
- **Result.** `addition_2026-12-06/key_1862_with_mssEC24.tsv`: 212 code words, 88 of them on two or more
  telegrams, copies counted once (37 in filling A, 51 in filling E), 124 on one only. Examples:
  Alvord = Buell (24 telegrams), Shylock = Nashville (15), Sermon = Bowling Green (12), Rampant = enemy (15),
  Humming = Richmond (12), Juno = Gordonsville (7). William Echols's eleven values were not fed in and all
  come out again.
- **Two fillings.** February-March, and the western traffic after it, use one filling (A); eastern traffic
  from April uses another (E). Alden = Halleck in A, Banks in E; Camden = Thomas / Banks; widow =
  reinforcements / telegraph. Plum (1882, vol. 1, pp. 47-48) says the eastern departments had their own
  ciphers with other arbitraries; he prints no list for 1862, and none of the words is in Bates (1907).
  Cryptiana and O'Brien were not searched. E may itself be more than one cipher (Arno
  and Camden have two meanings inside it).
- **Tests: the bar was not met.** The key built from the build days was frozen and scored on telegrams set
  aside beforehand. Test 1 (held-out days): 0.67 of 293 places agree with the print, 0.71 for the entries
  on two or more telegrams; shuffled keys reach 0.08 and 0.16; the bar was 0.85. Test 2 (undated telegrams,
  rule fixed beforehand): 0.71 on 17 places, too few to decide. Most misses of test 1 are addresses and
  signatures that the scoring rule could not line up, seen after the fact; that is a diagnosis, not a pass.
  The split also leaks: 16 of the 143 held-out telegrams found in print are copies of telegrams in the
  build part. Test 3 (mssEC 24, a ledger not used before, copies removed, stricter scoring fixed
  beforehand): 0.83 on 47 places for the entries on two or more telegrams, shuffled 0.32; one hit short.
  Across the tests an entry on two or more telegrams agrees in 0.71 to 0.83 of places, an entry on one
  telegram in about one place in three.
- **Applied text.** `addition_2026-12-06/decoded/mssEC15_applied.txt`: mssEC 15 with the meanings in
  brackets after the code words (the format of `decoded/mssEC25.txt`), 306 telegrams, 1,115 words marked
  (930 from entries on two or more telegrams, 185 marked `?`). Not an edited reading: unknown code words, commencement words and nulls stand as they are.
  Every entry therefore stands on its own telegram count, and none is offered as certain.
- **The three 1862 Received ledgers are not twins.** mssEC 01 and 02 hold mostly different telegrams (12
  shared out of 214 on the build days); the one shared pair I read has the same code word in both. I
  found no decoded copy among them.
- **Not done.** mssEC 22, the ledgers from August 1862, an applied text for mssEC 01 and 24, the
  commencement and null words, and edited readings. The method only reaches words that occur in a
  telegram that was printed, so the lists cannot be completed this way.

For the maintainers: `_check_reading.py` scores the texts listed in `profile.json` (`outcome.texts`), which
I do not edit, so the applied text is not scored; whether to list it is yours to decide. The gap "1862
coded ledgers" and the escalation steps "print" and "key rebuild for
1862" above are worked in part by this; I have left those lines as they stand.

## 22 Dec 2026: Cipher No. 10 rebuilt, U3 read, 1862 words closed (Andrew Beling, with AI agents)

Folder [`addition_2026-12-22/`](addition_2026-12-22/README.md); its README has the method, the test and its limits.

- **The table.** No copy of Cipher Book No. 10 was found (`no10_search.tsv`). It was rebuilt from 280 telegrams of
  mssEC 16 and 22 that also stand in clear elsewhere, August 1862 to December 1863: 312 code words, 184 on two or more
  telegrams, 81 on one, 47 only through the partner word of their printed line.
- **The test**, set up beforehand on 31 telegrams kept back whole and run once: a value for 226 of 235 code words
  (96.2%), 213 of the 215 that the scorer could compare right (99.1%); shuffled table 1.6% on average, 11.4% at best.
  The freeze is a hash in our own log, not a registered one. The maker of the table had earlier seen lists of single
  word pairs from all of mssEC 16, though not these telegrams beside their print.
- **Three telegrams found in clear after we had read them** agree in 24 of 24 values that can be compared
  (`later_proofs.tsv`): Banks, 16 October 1862 (OR I/19/2 p. 437); Burnside to Halleck, 9 December (OR I/21 p. 61);
  Burnside to Lincoln, 18 December (Lincoln Papers, Library of Congress, transcribed by the Lincoln Studies Center,
  Knox College).
- **U3 is read**, six words of six: Pauline = Brigadier, Quarrel = General, Ink = Baltimore, Rodneyed = guarded,
  Abel = Halleck, Viola = 12.30 p.m. All values come from other telegrams.
- **66 No. 10 telegrams, U3 among them, with no printed or online text found** in the 277 texts searched: 57 read, 9
  read in part. Among them: Burnside asks Lincoln on 16 December 1862 to make Stahel a major general (Lincoln's answer
  of that day is in print); Governor Curtin tells McClellan of Jackson at Williamsport, 12 September 1862; Hooker's
  defence of Butterfield for the Senate, 12 March 1863; President Johnson has Governor Morton told in secret of the
  commutation for Bowles, Milligan and Horsey, 31 May 1865 (Stanton's own secret order to Hovey of 30 May is in print,
  OR II/8 pp. 583-584).
- **Telling the books apart.** Nos. 9, 10 and 12 share one printed word list and Nos. 9 and 10 were in use at once, so a
  telegram has to be sorted before it is decoded. These lines tell at a glance:

  | line in the book | No. 9 (Plum 1882) | No. 10 (rebuilt) | No. 12 |
  |---|---|---|---|
  | Adam / Asia | President Lincoln | McClellan | Halleck (Plum p. 52) |
  | Abel / Austria | Secretary of State | Halleck | not seen |
  | Bethune / Blanchard | Farragut | the President | Gooding (*) |
  | Mohawk / Monarch | Newbern | Washington | Berwick Bay (*) |
  | Quorum / Quarrel | Pemberton | General | mortar boats (*) |

  (*) From the Friedman scan of a Department of the Gulf filling, taken here for No. 12; the War Department's No. 12 may
  differ. "The enemy" is udder or umber in No. 10, wiley or windham in No. 9.
- **Real disagreements with the print:** "query in chief" for general (mssEC 16 p. 44), umber where the print has troops
  (p. 46; the page does say Umber), adverb where it has Franklin's (mssEC 22 p. 66), volcano where it has "offensive"
  (p. 45), advent where it has Burnside (p. 267; a slip or a doubtful reading), a signature Argyle where it has Parke
  (p. 111). The rest are ordinary words or broken scans; those inside a telegram are in the column `against` of the table.
- **Another book in between.** Halleck to Grant, 16 October 1863 (mssEC 16 p. 331), has Asia for Halleck, Rodney for
  Grant, Harp and Herald for Louisville: not No. 10, perhaps No. 12.
- **1862.** McClellan's telegram books C-10 and C-11 (Library of Congress, McClellan Papers, reel 63), where clerks wrote
  meanings over the code words, and the Official Records close 14 words of the open list (`key_1862_additions.tsv`):
  Baltic = Pope, Barber = Stanton, label = Rappahannock, weigh = volunteers, quack = cannon (25 May), comet = L. Thomas,
  Badger = Sigel, Indus = Stanton (March), and in Pope's telegram of 4 July Quack = Sigel, queen = Banks, quadrons =
  McDowell's, trance = Winchester, virtue = artillery, Sable = Washington. The girls' names at the end are hours
  (`hours_1862.tsv`).
- **Corrections to `addition_2026-12-06/key_1862_with_mssEC24.tsv`** (that file is left as it is): Clifton is G. V. Fox in
  April, not McClellan; Carthage is P. H. Watson on 11 May, not cavalry; Baden cannot be Heintzelman on 6 March, since
  the telegram is addressed to him; Danube cannot be McDowell on 14 March (inferred).
- **mssEC 19** runs to 2 December 1865, not 1864 as the 27 October entry above and the profile had it.
- **Dates.** Glosses in the same books show No. 9 in use from late July 1862, and the ledgers No. 10 from 14 August 1862.
  Plum (vol. 1, p. 52) dates No. 9 to January 1863, for the Western Departments at least, and No. 10 a few months later.

### Remaining gaps (22 Dec 2026)

- **Words the table does not give, in nine telegrams:** Opal (mssEC 22, 12 March 1863), Roland (mssEC 16, 17 June 1863),
  lamb and lady (mssEC 16, 9 May 1863; one line, a place), white (mssEC 19, 26 April 1865; "arrest" by the sense), irving
  (Beaufort?), growl (Ohio?), reward and romance (Lieutenant?), topple (cipher?) and youth (26 September 1863; "Troops" in
  No. 9). Blocker: no printed text of a No. 10 telegram that uses them was found in the 277 texts searched. In other
  Union books Opal is Winchester or army, Roland infantry. A copy of No. 10 would settle them.
- **A copy of No. 10.** Best lead: the Union code book at the National Cryptologic Museum. The museum's page (opened
  22 Dec 2026) says General Hooker's code clerk used the book, but shows no picture. Blocker: the book has to be seen at
  the museum. If Adam stands beside McClellan it is No. 10. Hooker's headquarters used No. 9 as well.
- **81 words on one telegram and 47 by the printed line only** wait for a second telegram. Blocker: none was found in the
  277 texts. Army volumes I/9, I/30 parts 1 and 2 and I/36 part 2 were not among them, and 4,130 pages of the others are
  short or missing in our scans (`or_pages_covered.tsv`).
- **Clear copies among the presidents' papers.** Burnside's two telegrams to Lincoln of 16 December 1862 may stand in the
  Lincoln Papers near item 20219, and the telegram of 31 May 1865 in the Andrew Johnson Papers (Library of Congress).
  Blocker: the site asks for a check that a person has to pass.

(26 Dec 2026: Roland, lamb, lady, white, reward and youth now have a clear text, and romance follows from reward; Opal followed on 27 Dec, and Sutton = front and Indus = Culpeper have a second telegram, of 13 Aug 1862; Irving, Growl and Topple stay
open. See the section of 26 Dec below.)

## 26 Dec 2026: values of No. 10 from the War Department's drafts, and how Book No. 9 was corrected (Joshua Farrow, with Claude)

Folder [`addition_2026-12-26/`](addition_2026-12-26/README.md); issues #4227, #4229 and #4249.

- **Drafts on National Archives film M473** prove fifteen words of Cipher No. 10. New: Opal = General Martindale (27 Dec 2026, Hooker's telegram of 12 March 1863, roll 52 frame 330), Roland = Paymaster, Snow = steamers, Lamb and Lady = Norfolk, Reward = Lieutenant, White = arrest.
  Now with a further text: Flint, Madrid, Rusty, Ruffle, Quitman, Springs, Abner, and Youth (a word of No. 9). Romance follows from Reward by the printed pair.
- **Nine of the twelve holes** in the nine telegrams "read in part" of 22 December are closed, and six of the nine have every code word (`addition_2026-12-26/readings.md`).
  The counts in `profile.json` are those of 22 December.
- **Three more telegrams in No. 10**: Burnside on the wharf at Aquia Creek, 5 September 1862; Halleck sends Burnside to Indianapolis, 21 March 1863; Halleck asks for steamers for Grant, 7 December 1862.
- **Book No. 9.** Eight telegrams of July 1862 to June 1863 show words being given out by wire and a printing error, Jasper for both Culpeper and Chattanooga, that was never corrected in the surviving copy (mssEC 67).
- Telegrams in Book No. 9 from the same issues are in `../eckertno9`; those in the books of May and autumn 1863 in `../eckertdana1864`.

## 27 Dec 2026: mssEC 23, and a table for the field cipher of June 1863 (Brice Dudout, with Claude agents)

Folder [`addition_2026-12-27/`](addition_2026-12-27/README.md); its README has the two measurements, the first of which failed, and the limits.

- **mssEC 23 is in three keys**: No. 10, No. 9, and from 5 June 1863 a field cipher between Hooker's headquarters and Pleasonton, Buford, Reynolds and Howard. Book No. 1 does not fit it.
- **Field cipher**: 29 words from telegrams that the Official Records print (Wreathe = General, Whist = enemy, Wharf = cavalry, Watchman = Pleasonton). On pages opened after the table was fixed, 43 of 45 places agree with the print; all three keys together 156 of 161.
- **24 entries with no printed text found**: 17 telegrams read, 5 read in part, one in clear, one note of the operators. Most of the ledger is in print.
- Open: the 12 unprinted telegrams on the pages used to set up the method, the War Department's received ledgers as a source of clear copies, and Official Records I/27 part 2.

## 23 Dec 2026: Cipher Book No. 5 (Brice Dudout, with Claude agents)

Folder `addition_2026-12-23/`; its README has the test, the two readers and the limits. Book No. 5 (copy mssEC 51) is
transcribed and opens 133 telegrams of mssEC 21 and mssEC 20. On held-out pages its day and month words agree with the
clear heading date in 117 of 120 places (random reassignments: at most 17). 2,736 code words, 2 holes.

Claude agents compared 72 telegrams (the 47 that the sampling rule took as signed by or addressed to Grant, and 25 others drawn at
random) with congressional documents of 1866-1868 and a few memoirs: 16 are in print there, all from the group of 47. Six more,
outside the sample, are printed in whole or in part.
The other 56 were not found in the texts listed in `SOURCES.tsv`, which does not mean unpublished. *The Papers of Ulysses S. Grant* could
not be checked, so no telegram is called new. References: `addition_2026-12-23/COLLATION.md`. The telegrams to Baldwin (Dec 1865) and Dealy (Fort Monroe) need another key.

## 30 Dec 2026: Three Fort Monroe route-cipher telegrams in Cipher Book No. 1, NARA M504 roll 415 (Andrew Beling, with AI agents)

Folder [`addition_2026-12-30/`](addition_2026-12-30/README.md). Method: **read with known key** (Union Cipher Book No. 1, Huntington `mssEC 43`, via `key_book1_mssEC43.tsv`).

- **Three Fort Monroe telegrams** sent or relayed by operator Geo. D. Sheldon on NARA RG 107 M504 roll 415 (`NAID 295701063`, frames 0403-0404, 0363, 0362), transcribed twice from public NARA scans (second reader blind; `addition_2026-12-30/work/readers.tsv`). All **198 of 198 cipher words (100%)** and all **50 of 50 Book No. 1 code-word occurrences** are placed and decoded (`python3 targets/eckert1862/addition_2026-12-30/decode.py --check`; route control `control.py` beats 1,000 random routes, combined word-bigram `z = 5.00`, `0/1000`). Counting `banden`, `pesant`, overwritten `unity`, and initial slip `V` strictly as unnormalized gives **194 of 198 (98.0%)** from blind first-choice shapes alone (`415-0403` 89/90, `415-0363` 69/72, `415-0362` 36/36).
- **`415-0363` (6-7 Apr 1865, Bvt. Brig. Gen. D. C. McCallum to Grant, `Local` 9x7, 72 cipher words) and `415-0362` (15 May 1865, Col. Henry Brewerton to Halleck, `Kind` 9x3, 36 cipher words):** newly read (credited `"new cipher with solution"` for these two only). McCallum asks Grant whether to proceed with Sherman's 3 April order to restore the Seaboard and Roanoke Railroad to Weldon after Richmond's fall; Brewerton reports four days before Jefferson Davis's arrival that ten casemates at Fort Monroe will be prepared without delay.
- **`415-0403` (16 Jan 1865, Capt. H. C. Robinett to Lt. Col. T. S. Bowers, `Native` 10x8, 90 cipher words):** the NARA M504 received route-cipher witness of the ledger telegram already decoded in `decoded/mssEC25.txt` (`mssEC 25`, p. 329 no. 3), retained as the route-transposed witness without claiming a new reading.
- **Remaining gaps (30 Dec 2026):** clipped header date on frame 0403 (confirmed as `Jan 16 / 65` by `mssEC 25` p. 329 no. 3) and overwritten tens digit on frame 0362 (`May 15`; blocker: `illegible`); minor clerk spellings `banden`/`pesant` in `415-0363` (blocker: `needs-physical-access`, receiving office fair copy not filed on roll 415); no person has collated the scans yet (`needs-human-review`).

## Transcription doubts

- whole (mssEC 01 p. 83, 23 Feb 1862; also mssEC 01 pp. 117-118 and its copy mssEC 02 p. 17, 21 Mar) - read: Whole [?Whale]; checked: image (p. 83 only), decode, print; the image has a capitalised pencil word W-h-?-l-e, third letter o or a, in "one Company of Whole & two companies of sixteenth United States Infty", where "whole" makes no sense; the Official Records have "cavalry" at all three places and Whale = cavalry in 7 telegrams. Stays doubtful. (6 Dec 2026)
- Borman, Bormen (mssEC 15 p. [36] lines 3 and 8, 16 Feb 1862) - read: Bremen, both; checked: image, decode, print; on the image the two words are written alike, B-r-e-m-e-n with a cramped "re"; the print has Grant at both places and Bremen = Grant in 6 telegrams. The applied text keeps the transcription's spellings, being the key's unedited output. (6 Dec 2026)
- rampart, ramparts (mssEC 24 p. [6] line 12 and p. [7] line 5) - read: rampants, rampant; checked: image (these two places), decode, print, and for p. [6] the copy of the same telegram in mssEC 15 p. [103], which reads "rampant" in ink; the pencil word has n before t at both places. Rampant and Rampart in `key_1862_with_mssEC24.tsv` (15 and 11 telegrams, = enemy) are one code word; the other places in mssEC 24 were not looked at. (6 Dec 2026)
- Humphrey, adorn, austria (mssEC 16 pp. 368-369, 21 Dec 1863) - read: as written; checked: image, decode; in No. 10 the last two would be Schenck and Halleck, in No. 9 all three fit (Fort Warren, Dix, Secretary of State), so the telegram is No. 9. (22 Dec 2026)
- Numbers, number(s) (mssEC 16 pp. 27, 120, 126, 135, 217, 237; mssEC 22 p. 54) - read: Umber(s), the enemy in No. 10; checked: image, decode, print. (22 Dec 2026)
- youth (mssEC 16, 26 Sept 1863, Halleck to Meade) - read: youth; checked: image, decode; a No. 9 word ("Troops") in a No. 10 telegram, probably the clerk's slip. Stays a hole. (22 Dec 2026)
- personnel (mssEC 16 p. 156, 18 Mar 1863, Meigs to Garrett; 16-8226-3) - read: personnel; checked: image; written over another word and blotted. Stays doubtful. (22 Dec 2026)
- Adam (mssEC 16 pp. 127, 174, 177) and Advent (mssEC 22 p. 279) - read: Adorn, Adorn, Adorn (Schenck) and Adverb (Burnside); checked: image, print. (22 Dec 2026)
- Advent (mssEC 22 p. 267, 11 Nov 1862) - read: Advent; checked: image, print, copy in mssEC 16 p. 88 (Adverb); the ending is poor. Stays doubtful. (22 Dec 2026)
- wently (mssEC 22 p. 295, 21 Jan 1863, Sigel to Parke) - read: wently P O, a post office in clear; checked: image; the place was not identified. (22 Dec 2026)
- ans (mssEC 16 p. 188, 23 May 1863, Butterfield to Ingalls) - read: ans (answer), where the volunteers have "and"; checked: image. (22 Dec 2026)
- gander (mssEC 21 p. [31], 17 May 1867) - read: Gender; checked: image, decode. (23 Dec 2026)
- Foster (mssEC 20 p. [10], "act of Wagner Foster", 17 May 1866) - read: Fowler; checked: image, decode. (23 Dec 2026)
- Mar 30 1866 (mssEC 21 p. [24], heading of 21-56) - read: Nov 30 1866; checked: image, print; the month is a hasty pencil word that can be read Nov, the entry stands between 20 Oct and 17 Dec 1866, and H. Ex. Doc. 39-8 p. 3 prints the telegram under 30 Nov 1866, 4 p.m. The image was read knowing the print. (23 Dec 2026)
- 2 grieve (mssEC 21 p. [40], 13 Jul 1867) - read: V grieve; checked: image, decode. (23 Dec 2026)
- visions (mssEC 21 p. [31], 15 May 1867) - read: views; checked: image, sense. (23 Dec 2026)
- unity (NARA M504 roll 415, frame 0363, L5 W8, 6-7 Apr 1865) - read: unity (Book No. 1 Period); checked: image, decode, transcription; baseline word crossed out and replaced interlinearly; blind second reader listed unity/upity/urity/usity/wity, only unity is in Book No. 1. (30 Dec 2026)
- banden, pesant (NARA M504 roll 415, frame 0363, L7 W5 and L8 W2) - read: Baden (Roanoke) and Peasant (By the way of); checked: image, decode, transcription; single-letter clerk spellings. (30 Dec 2026)
- V in H. V. Robinett (NARA M504 roll 415, frame 0403, P1 L10 W6, 16 Jan 1865) - read: V (telegraphic slip for H. C. Robinett); checked: image, decode, mssEC 25 p. 329 no. 3 (which also reads H V. Robinett). (30 Dec 2026)

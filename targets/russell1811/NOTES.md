# Jonathan Russell, Paris, to the Secretary of State, March and September 1811: two despatches in the State Department code (972 = the)

Status: read in part (state left to the maintainers). With the State Department clerks' 1811 clear copies filed with the two despatches, all 499 of 499 cipher words count as read (1.000; 357 of 357 and 142 of 142; see "Recount of 30 December 2026"). From code values alone 406 of 499 cipher words are read (0.814; 296 of 357 and 110 of 142); no value is counted on the letter it was learned from, so neither letter reaches 95% by code values alone. Not a first reading: State Department clerks decoded both letters in 1811, and their clear copies, filed with the letters, supply the other 93 words.

**Result.** Jonathan Russell was the American chargé d'affaires in Paris. He put two passages into the numbered code that the
Paris legation shared with the State Department, 785 numbers in all:

- **2 September 1811, to James Monroe, "Confidential".** The Duke of Bassano, Napoleon's foreign minister, tells Russell that the
  Emperor means to acknowledge the independence of Spanish America and to aid it, but only through the United States. Russell
  uses the opening to ask for French consent to the American possession of Amelia Island and the Floridas. Bassano agrees
  that annexing them would "entirely accord with the policy of His Majesty".
- **26 March 1811, to Robert Smith.** American affairs in Paris "do not wear a promising aspect": no ship may enter or clear
  without the Emperor's permission, and nothing has been admitted for a month. Russell expects "the entire destruction of
  external commerce".

The full text, with every word that the code does not give in brackets, is in `sep02_reading.md` and `mar26_reading.md`.

## The count

| | 2 September, 357 words | 26 March, 142 words |
|---|---|---|
| published sheet alone (`../armstrong/key972.js`, unchanged) | 264 (0.739) | 93 (0.655) |
| **sheet and values from other letters** | **296 (0.829)** | **110 (0.775)** |
| 500 shuffled sheets, best (mean) | 33 (0.47) | 12 (0.18) |

- "Other letters" are the other Russell letter, `../adams1811`, and the texts of 1806, 1807 and 1810 in `../armstrong`. The columns
  `key_sep02` and `key_mar26` of `values_972.tsv` hold exactly the values used for each letter.
- Two words of September, *aid* (698) and the first *entirely* (1280 1163 772 860), hold a number whose last figure is half lost
  in the dark edge of the film. Two readers read both numbers the same way before decoding, and the words are counted in both rows.
  Without them the figures are 262 and 294.
- *Agency* (1209 460) is counted with the small mark under 1209 taken to drop the last letter: agen(t)-cy.
- *Collonial* is the spelling of the code and of the clerk's copy, and is counted.
- With the values that each letter supplies for itself, 350 and 139 words come out. That shows only that the table is
  consistent, and is not a reading.

## Recount of 30 December 2026

Daniel Bourdeau decided in PR #4889 that a cipher word whose value is not given by the key alone counts as read when it stands in a clear copy of the same message. Here both despatches are filed with their 1811 State Department clerk decipherments (`sep02_clerk_copy.txt`, NARA M34 roll 15 frames 0310–0312; `mar26_clerk_copy.txt`, frame 0171 right), which run beside the coded passages word for word (apart from the three small clerk differences noted under "What the code corrects in the clerk's copies", none of which removes a counted word). All 93 open words (61 in 2 September, 32 in 26 March) stand in the clerks' clear copies ([clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv); *negotiate* is spelt *negociate*, *November* and *February* are written *Novr* and *Feby*, and *officers* stands in parentheses in the clerk's copy).

| Letter | Cipher words | Published sheet alone | Sheet + other letters | With the 1811 clerk clear copy |
|---|---:|---:|---:|---:|
| 2 September 1811 (`sep02`) | 357 | 264 (0.739) | 296 (0.829) | **357 (1.000)** |
| 26 March 1811 (`mar26`) | 142 | 93 (0.655) | 110 (0.775) | **142 (1.000)** |
| **Both letters** | **499** | **357 (0.715)** | **406 (0.814)** | **499 (1.000)** |

No image was opened for this recount; every word is verified against `count.py` and the two `*_clerk_copy.txt` files by `python3 targets/russell1811/recount.py --check`. `decode.py --check`, `count.py --check`, and `docs/_replay.py russell1811 --check` stay unchanged and pass. The states (`read in part`) and `reading_review` entries are left as they were. No person has checked this recount.

## The code

The State Department's code of about 1,600 numbers for words, syllables and letters, in which 972 is *the*. No key sheet is
known. The published table was rebuilt by Daniel Bourdeau from the pencil decodings of State Department clerks. Line 1 of the September
passage (frame 0313), with the values used in the count:

| written | value | word |
|---|---|---|
| 1179 460 | poli - cy | policy |
| 945 395 972 32 | on, which, the, Emperor | on which the Emperor |
| 916 | had | had |
| 1005 1241 1268 | de - ci - ed | *decided*, a syllable short: Russell's slip, a hole |
| 1090 | in | in |
| 874 432 | (no value) - ation | *relation*, a hole |

Marks: a small x after a number makes a plural. A small hooked mark under the last figure means that the value is used short, usually
by its last letter: 1209 *agent* in agen-cy, 1250 *court* in en-cour-aged, 1503 *ever* in be-li-eve, where the full
values stand unmarked elsewhere in the same letter. This is likely, not proved. In `../adams1811` two cases do not fit
(1428 *but* gives only b, 1325 *long* gives log), and the mark under 1088 in *skill* has another shape.

## The values (`values_972.tsv`)

Set against the clerks' copies, the two letters give 134 values that the published table lacks or has otherwise. The table lists each with
its uses, words and evidence:

- **grade 1, two or more independent uses:** 53
- **grade 2, one word, forced by its neighbours or a whole word:** 75
- **grade 3, doubtful:** 6 (388, 490, 592, 877, 955, 1483)

They are offered for checking. `../armstrong/key972.js` is not changed.

**432 is *ation*, not *tion*:** rel-ation, annex-ation, declar-ation and expect-ation in September, and manifest-ation in
`../adams1811`. *Tion* is 352. The place fits the alphabetical order: 430 *appear*, 432, 435 *August*. The neighbouring number **431** occurs
in neither Russell letter nor in `../adams1811`, so nothing here tests it. It stays open.

## Source

NARA, RG 59, Despatches from U.S. Ministers to France, microfilm M34 roll 15, catalogue item
[188672232](https://catalog.archives.gov/id/188672232). Both letters are marked "Duplicate".

| frame | what is on it |
|---|---|
| 0170 right | 26 March: opening, in clear |
| 0171 left | 26 March: the code, 16 lines, 214 numbers |
| 0171 right | the clerk's clear copy, on a slip |
| 0172 right | 26 March: end and signature, in clear; no endorsement |
| 0310 right, 0311, 0312 left | the "Decyphered copy" of 2 September |
| 0313 right, 0314 left | 2 September: the code, 47 lines, 571 numbers |

**The date of the March letter** is read as 26 March 1811. The second figure is a 6 written over another figure that cannot be read.

The clear parts of the March letter deal with the frigate *Essex*, held in England, and with Russell's wish to go home because of
Mrs. Russell's health.

## Who read it before

- **2 September 1811:** decoded at the State Department on arrival, by John Graham according to the editors of *The Papers of James
  Madison*, Presidential Series 4:19-23, note 6 to
  [Madison to Barlow, 17 November 1811](https://founders.archives.gov/documents/Madison/03-04-02-0021). They summarise the letter
  and quote phrases from it. No full printing was found.
- **26 March 1811:** decoded at the time by a clerk who is not named. No printing was found.
- *American State Papers, Foreign Relations* vol. 3 prints other letters of Russell from Paris in 1811, but neither of these. The machine text of
  the whole volume was searched.
- The clear copies are transcribed in `sep02_clerk_copy.txt` and `mar26_clerk_copy.txt`. They decided which word each number stands
  for, so they were used throughout; they are never counted as a reading by the code.

## What the code corrects in the clerk's copies

- September: the copy seems to have *distant districts* (the first word is unclear and may be struck out). The code has only *districts*.
- September: the copy has *He reminded me*, with *He* written in later. There is no *he* in the code.
- September: Russell wrote *incontrovertably* in clear; the copy has *incontrovertibly*.

## What was checked

- One AI reader transcribed the 63 lines of code from the film before decoding them. For March the clear copy on the same frame was in view.
- A second AI reader transcribed all 63 lines again without opening the first transcription: 785 of 785 numbers and all marks agree.
  A list of numbers with proposed values had been on that reader's screen beforehand, but no transcription.
- The second reader recounted both letters with a separate program, with the same results, and graded the values.
- `python targets/russell1811/decode.py --check` reproduces the decryptions, and `count.py --check` confirms that the readings
  bracket exactly the words that the count leaves open.
- `python docs/_replay.py russell1811`: 406 words exact, 15 marked, none unmarked. It sets aside 78 words that hold a number
  without a value, so its percentage is not the share read.
- No person has checked the transcription or the reading.
- 25 December 2026: the AI agent that wrote the page compared lines 1 to 9 of frame 0313 with the film, with the transcription in
  view: no difference.

## Remaining gaps

- 78 single-letter code numbers without an outside occurrence (such as the numbers behind *possessions*, *skill*, *February*, *Congress*) - blocker: no-key-material; no sheet of this code is known, so although the clerks' copies give every word of the reading, those code values themselves remain unconfirmed outside these letters
- 14 words whose published table values need confirmation against another letter or a key sheet (and Russell's slip *de-ci-ed* for *decided*) - blocker: no-key-material
- 288 in *propositions* and the last figures of 124, 279, 1480 and 1284 in March (*clear*, *produce*, *execution*, *amendment*), in the dark edge - blocker: illegible; the bound volume at the National Archives would show them
- the first copy of each letter, and Russell's own retained copies - blocker: needs-physical-access; both letters here are duplicates, and no other copy was seen
- the value of 431, and whether the hooked mark always drops one letter - blocker: too-short; these letters do not settle either

Not gaps in the reading: the 93 words bracketed in `sep02_reading.md` and `mar26_reading.md`, all of which stand in the 1811 State Department clerks' clear copies (`clear_words_2026-12-30.tsv`).

## Escalation

- [x] siblings: the values were tested between the two letters, against `../adams1811` and against the texts of 1806, 1807 and 1810 in `../armstrong`
- [x] clear-pages: both clear copies found on the film and transcribed; frame 0172 read for the end of the March letter
- [x] known-keys: the published table for 972 = the, used unchanged
- [x] print: the Madison papers, *American State Papers, Foreign Relations* 3, and web searches
- [x] key-rebuild: 134 values with their evidence in `values_972.tsv`; only those with a use in another letter are counted
- [x] retry: every line transcribed a second time

## Transcription doubts

- 288 with the hooked mark (0313 line 11) - read: 288; checked: image, decode, transcription (last figure half in the dark edge; 283, *propose* in March, would fit the word, 288 does not; left as read and counted as a hole)
- 698 (0313 line 12) - read: 698; checked: image, decode, transcription (last figure half in the dark edge)
- 1280 (0313 line 15) - read: 1280; checked: image, decode, transcription (last figure half in the dark edge)
- 124 (0171 line 2), 279 (0171 line 4), 1480 (0171 line 10), 1284 (0171 line 11) - read: as given; checked: image, decode, transcription (last figure in the dark edge; each fits its word in the clear copy; the four words are holes in the count)

## Related

`../adams1811`: John Quincy Adams to Russell, May 1811, in the same code. `../armstrong`: the published table and earlier letters in it.

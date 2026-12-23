# Cipher Book No. 5 and the 1865-67 ledgers (23 Dec 2026)

Prepared with Claude agents, for Brice Dudout. Earlier files of this target are unchanged except `NOTES.md`,
`WORKLOG.md` and `profile.json`.

## What this adds

- **The key.** Cipher Book No. 5 (mssEC 49-66) was listed in `NOTES.md` as not transcribed and not assessed.
  `cle/key_book5_mssEC51.tsv` is copy mssEC 51, pp. 1-4 and 17-40, read from the Huntington page images: 834 lines,
  1,668 printed words (hours, days, numbers, months, punctuation, generals, common words, governors, cabinet, states,
  places, telegraph staff). The route pages (5-16) are not transcribed: the ledgers have the route already undone.
- **What it opens.** Most telegrams of mssEC 21 (War Department, Sent, Dec 1865 - Jul 1867) and of its companion
  register mssEC 20. Many are headed "No. 5" or "5" by the clerk.
- **The text.** `lecture/reading.md`: 133 telegrams (82 in mssEC 21, 51 in mssEC 20), meanings in bold;
  `lecture/reading_plain.md` is the same text with suffixes joined and most of the clerks' split words written out.

## Test (rule hashed before the held-out pages were opened)

`PROTOCOL.md`, `PROTOCOL-ADDENDUM.md`, hashes in `GEL.sha256`. The freeze is local only, not in the project's registry.
Key taken from the book alone. Development pages: mssEC 21 pp. 1-15, mssEC 20 pp. 1-2. Held out: mssEC 21 pp. 16-44,
mssEC 20 pp. 3-34; 123 telegrams, 101 of them put in Book No. 5 by the rule. One run (`mesure-holdout.txt`):

| test | result | 200 random reassignments | pass mark |
|---|---|---|---|
| day and month words against the clear date in the heading | **117 of 120** (mssEC 21: 63 of 65; mssEC 20: 54 of 55) | at most 17, mean 5.8 | 0.80 and above all 200: met |
| word-pair score where a decoded meaning meets its neighbour | **-8.366** on 2,506 borders | at most -9.437, mean -9.578 | above all 200: met |

The three date misses are kept as misses. The word-pair model is built from Grant's and Sherman's memoirs
(Gutenberg 4367, 4361; put `pg4367.txt` and `pg4361.txt` in `lm-dl/` to rerun `outils/test.py`).

## Two readers

Book words are also ordinary words and surnames (Knox, Senate, witness). For each of the 2,990 such words two readers
decided separately: code, plain or hole. The second reader, an AI agent, had only the ledger text and the key. They agree on 2,925
(97.8 %, kappa 0.87; `lecture/accord.txt`). The first reader partly used a word list, and the second was right in most
of the differences, so `lecture/final.tsv` follows the second reader, with one change (*abolishing*, plain) and one
added hole (*Anchor*).

Five ledger pages were then checked on the images. Both readers had marked *gander* (mssEC 21 p. 31) and *Foster*
(mssEC 20 p. 10) as holes. The pages have **Gender** (= has not) and **Fowler** (= 17th). On p. 40 the page
has "V grieve" (vindicate) where the transcription has "2 grieve"; on p. 31 "views", not "visions".

Result: 2,736 code words, 2 holes. *Ravish* (Assistant Secretary of War, after Stanton's name) is clear on the page and
looks like a clerk's slip; *Anchor* closes a one-line service telegram. That telegram alone is under 0.95, with six code words.
The other ledger pages rest on the volunteers' transcription. `_check_reading.py` scores the plain text "marginal" (surnames, initials and hours are not in its word list).

## Independent checks

- **Same message in two books.** On 17 Mar 1866 the order about Blincoe went out in Book No. 1 and in Book No. 5
  (mssEC 21 p. 6): *twinkling whist ... oakumed ... wick* and *kicking Niagara ... celebrated ... loath* both give
  organizing troops, arrested, report. Grant's circular on outrages, 25-26 Dec 1865, is in Book No. 5 in mssEC 20 p. 3
  and in Book No. 2 in mssEC 21 p. 2, with the same meanings (Head Quarters, report, command, surrender, information).
- **Print.** Seward to Tassara, 8 May 1866 (*Foreign Relations* 1866, part 1,
  <https://history.state.gov/historicaldocuments/frus1866p1/d457>), gives the facts of the telegrams of 8-10 May: the
  steamer *Virgin*, New Orleans, Pensacola, Friday, Cuba, a former blockade-runner.

## Comparison with print

Claude agents compared 72 telegrams (the 47 that the sampling rule took as signed by or addressed to Grant, and 25 others drawn at
random) with congressional documents of 1866-1868 and a few memoirs: 16 are in print there, all from the group of 47. Six more,
outside the sample, are printed in whole or in part.
The other 56 were not found in the texts listed in `SOURCES.tsv`, which does not mean unpublished. *The Papers of Ulysses S. Grant* could
not be checked: the free Mississippi State copy refused automated access, and the archive.org copies need an account.

On the 21 telegrams printed whole, 927 of the 1,009 printed words (coded and clear alike) are in our plain text in the same order.
This word count was not in the rule. `COLLATION.md` has the references, the definition and the 82 differences.

The comparison corrected one date: 21-56 (mssEC 21 p. 24) is of 30 November 1866, not 30 March. `lecture/ledger_text.txt` keeps
the volunteers' heading; `lecture/reading.md` and `reading_plain.md` have the correction.

## Not claimed

- No telegram is called new. *The Papers of Ulysses S. Grant* could not be checked (see "Comparison with print"), and it probably has
  more of Grant's telegrams.
- The key is one copy, read once; three doubted entries (Mellow, Local, Ravish) were looked at again and stand. No second copy was compared.
- Still open: the telegrams to G. W. Baldwin of Dec 1865 (one headed No. 4) and to W. J. Dealy, Fort Monroe, use
  the same printed words with other meanings. The rule put several of them in Book No. 5; they are left out of the reading
  (`OTHER` and `CUT` in `outils/jetons.py`). The Book No. 1 and No. 2 telegrams of these ledgers are not edited here.

## Files

`COLLATION.md` comparison with print; `SOURCES.tsv` texts searched, with hashes; `cle/` key and page files; `entree/` volunteers' transcriptions of mssEC 21 and 20, and the Book No. 1 and 2 word lists
used for choosing the book; `outils/` scripts (standard library); `lecture/` readings. Run order: `test.py holdout`,
`jetons.py`, `accord.py`, `final.py`, `plain.py`.

Transcriptions of the ledgers: volunteers of Decoding the Civil War (Zooniverse, 2016-17), Huntington Digital Library,
items 10136 and 6362. Key images: the Huntington Library, mssEC 51. No image is included. The site's robots file allows
these addresses; the library's rights page refused an automated request and has not been read.

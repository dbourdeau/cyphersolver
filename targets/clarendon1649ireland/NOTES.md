# A relation from Ireland, 13 April 1649 (not in the catalogue): corrections to the printed decipherment

Status: no write-up. 290 of 297 cipher words come whole from the key (97.6%). The text was printed with a decipherment in 1880. This folder corrects the name of the informant's rank and some slips.

Contributed by warrofua (issue #4126; CC BY 4.0 as stated there).

## What it is

"A Relation taken at Havre de Grace the 13th of Aprill, 1649" from a gentleman newly come out of Ireland. Gilbert prints it from the Clarendon Papers (1649, no. 40), with 856 numbers and a decipherment above them.

The endorsement is in cipher. Gilbert prints "coppy Traffords relation". The numbers 21 24 6 4 are c, o, l, l: 6 and 4 are l everywhere else in the text and never p, and 80 is a null. So it is "coll traffords relation concerning the affaires of ireland".

**This was half known.** The Calendar of the Clarendon State Papers, II, no. 40 (13 April 1649), already gives the endorsement as "Col. Traford's". What is new is that the cipher itself says so.

Probably Colonel Francis Trafford. Gilbert, II, p. 451, prints a letter of Ormonde of 20 August 1649 in which Colonel Francis Trafford needs to go to France for his health. The text gives no first name.

## The key

Numbers 1 to 72 are letters, two to four numbers for each. 76 to 86, and 390 and higher, are nulls. Between them stand words, syllables and names in alphabetical order. All values come from the printed decipherment (`key.tsv`).

| document | words whole / all | share | state |
|---|---|---|---|
| relation1649: A relation taken at Havre de Grace, 13 April 1649 | 290/297 | 97.6% | read |

## Checks

- The 856 numbers were compared with images of pp. 205-208. 10 and 20 at the inner margin of p. 207 are cut off in the Toronto copy; the contributor read them in the Michigan copy, which was not opened in the review.
- `python replay.py` gives the text from the key.
- 481 78 at the end has no decipherment in print. 78 is a null elsewhere, and all other numbers from 390 up are nulls.
- 130 is "ful" and 72 is y, so "fully" is written "fuly".

## Transcription doubts

- the manuscript was not seen; the numbers are those of the edition.

## Remaining gaps

- relation1649.g034 `92` (a[s]) - blocker: needs-physical-access: the key gives "at"; 93 is as
- relation1649.g196 `22 40 54 21 48 10 37 77` (c[h]urches) - blocker: needs-physical-access: the key gives "curches"; the h is not written
- relation1649.g237 `189 38` ([minds]) - blocker: needs-physical-access: the key gives "mays"; the edition prints minds
- relation1649.g253 `284 49` (bishop[s]) - blocker: needs-physical-access: the key gives "bishoph"; 39 is s
- relation1649.g266 `1 31 66 24 59 57 76` (bigo[t]t) - blocker: needs-physical-access: the key gives "bigowt"; 58 is t
- relation1649.g267 `28 26 27 160 57 37` (p[a]pists) - blocker: needs-physical-access: the key gives "popists"; 46 is a
- relation1649.g286 `20 23 41 19 58 54 10` (countr[y]) - blocker: needs-physical-access: the key gives "countre"; 70 is y

## Escalation

- [x] siblings: none in this key found; the Clarendon calendar was searched for the endorsement.
- [x] clear-pages: the decipherment printed above the numbers.
- [x] known-keys: this key was compared by script with the key tables in this repository; none agrees.
- [x] print: Gilbert; the Calendar of the Clarendon State Papers, II, no. 40.
- [x] key-rebuild: complete for the numbers used.
- [x] retry: done for the open words.
- [ ] physical: Clarendon Papers, 1649, no. 40, Bodleian Library.

## Who

warrofua, with Anthropic Claude: key put together from the printed decipherment; "Coll. Traffords" for the printed "coppy"; slips and nulls sorted out (issue #4126). Reviewed for the maintainers by an AI agent. No person has checked it.

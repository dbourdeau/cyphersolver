# Charles II as "J. Westrope" to "Mr. Roles", 4 January 1655: which places will rise (Thurloe State Papers III, p. 76)

Status: read (1 Jan 2027). 19 of 22 cipher words (86.4%) in 1 letter are exactly what the key gives; 58 cipher signs. Key state: known for the spelled words; eight word codes added here.

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5945](https://github.com/dbourdeau/cyphersolver/issues/5945).

## The letter

*A Collection of the State Papers of John Thurloe*, [vol. III](https://archive.org/details/collectionofstat03thur) (1742), p. 76 (leaf n83): "An intercepted letter of king Charles II". Another copy, by Hyde, is summarised in the [*Calendar of the Clarendon State Papers* III](https://archive.org/details/calendarofclaren03bodluoft), no. 8, pp. 3-4, with the note "The names of places are in cipher, deciphered in the margin."

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| Thurloe III, p. 76 (`1655-01-04`) | 4 January 1655 (the Clarendon calendar has 5 January) | 22 | 19 | 3 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

Letters have one or more numbers between 20 and 80, some numbers stand for two letters, and numbers from 97 upwards are words and places in the order of the alphabet.

## What it says

The letter speaks of debts and creditors. The "debts" are the places expected to rise for the King, two months before the rising of March 1655.

## What is new

The spelled words are the work of Sams and Moore and of S. Tomokiyo: Kent, Shrewsbury, Ludlow, Gloster, Isle of Ely, "by a discreete key". Tomokiyo left 215, 366, 352, 269 and 356 97 339 357 open and thought that the calendar had other places. They agree, in the same order: Hull, York, Worcester, Newcastle, "Wales, and the West".

## The three open numbers

150 comes before "something"; *doe* is a guess of the contributor. 239 stands before "Isle of Ely". Tomokiyo gives *the*, from this place alone; but 339 is *the*, and 239 lies between Hull (215) and Newcastle (269), too early for it. 27 stands between Shrewsbury and Ludlow. All three are holes.

## Other keys

The key was tried on `copinger1656` and `dugard1656` and does not fit them.

## Transcription doubts

- none: all numbers agree with the page image. The manuscripts were not seen.

## Verification

- The table applied by script; Thurloe III, p. 76, and the Calendar, pp. 3-4, compared on the page images.
- Not checked: Hyde's copy in the Bodleian; Underdown, Royalist Conspiracy in England; the article of Sams and Moore itself.
- `python decode.py --check`: 19 of 22 words, no unmarked difference. `docs/_replay.py westrope1655 --check` reproduces.

## Remaining gaps

- 27, 150 and 239 - blocker: needs-physical-access; Hyde's copy in the Bodleian Library has the names in the margin

## Escalation

- [x] siblings: no other letter in this key is held here; S. Tomokiyo's page lists the letters he used.
- [x] clear-pages: the calendar of the other copy gave eight values.
- [x] known-keys: the alphabet of Sams and Moore fits.
- [x] print: Thurloe and the Calendar compared; Underdown not seen.
- [x] key-rebuild: eight word codes added.
- [x] retry: 27, 150 and 239 were tried by the order of the alphabet and by the sense; not settled.

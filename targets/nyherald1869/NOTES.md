# New York Herald, 24 February 1869: "Read this", a ball at Central Park Garden, every word written backwards

Status: read (1 Jan 2027). 12 of 12 cipher words (100.0%) in 1 notice are exactly what the key gives; 48 cipher signs. Key state: the rule was recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5855](https://github.com/dbourdeau/cyphersolver/issues/5855), CC BY 4.0.

## The notice

The New York Herald, Wednesday 24 February 1869, p. 11, among the theatre advertisements, between the Brooklyn Academy of Music and a theatre ticket office. Library of Congress, Chronicling America, LCCN sn83030313.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 24 February 1869, p. 11 (`1869-02-24`) | 24 February 1869 | 12 | 12 | 0 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

Every word is written backwards. "Read this" is in clear.

## What it is

An advertisement that everybody was meant to read, more to catch the eye than to hide anything. The same page advertises for that evening the "Second Grand Theatrical Bal Masque, Central Park Garden". So it comes most likely from the people who gave the ball or from a friend of theirs; that is a guess.

## How the rule was found

The contributor's account (issue #5855, quoted):

> From the letters alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a search of the machine text of the Library of Congress's newspapers (2,657 files) for lines whose words are dictionary words only when read backwards.
> 2. **Is it the only text?** There are 104 simple ways of writing: 26 shifts and 26 backward alphabets, each with the words forwards or backwards. Words backwards gives 12 dictionary words out of 12; the best of the others gives 5.
> 3. **Control.** 200 passages of 12 words and about as many letters, taken from the New York Herald of 1872 to 1875, each put by lot into one of the 104 ways. Taking the way that gives the most dictionary words named the right one in all 200.
> 4. **The page confirms it:** the ball at that place, on that evening, is advertised on it.
> 5. **Two copies.** Both from the page picture, the second by a helper of the same model who saw only the cut-out picture, without key or text. They agree in all 56 letters, the two clear words included.
>
> This is the lightest of all ciphers, meant to catch the eye more than to hide anything, and most readers will have seen through it. **Printed before?** I know of no solution in print, and a web search found none.

## Other keys

Other people and other ciphers than `nyherald1873alixe`, `nyherald1874dc`, `nyherald1875` and `nyherald1879`.

## Transcription doubts

- none: the two copies of the contributor and the scan agree in every letter.

## Verification

- The review compared the copy with the scan: no difference.
- Not checked: the other advertisement for the ball on the same page, the contributor's control.
- `python decode.py --check`: 12 of 12 words, no unmarked difference. `docs/_replay.py nyherald1869 --check` reproduces.

## Remaining gaps

- none: every cipher word is what the key gives.

## Escalation

- [x] siblings: none found by the contributor.
- [n/a] clear-pages: an advertisement, read as it stands.
- [n/a] known-keys: a rule anybody can see.
- [x] print: no solution found in print or on the web (contributor).
- [n/a] key-rebuild: a rule, complete.
- [n/a] retry: nothing is open.

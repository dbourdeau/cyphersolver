# The Birmingham Age-Herald, 18 May 1919: Boy Scout Troop 50 prints its news in code

Status: read (1 Jan 2027). 55 of 59 cipher words (93.2%) in 1 notice are exactly what the key gives; 268 cipher signs. Key state: the rule was recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5854](https://github.com/dbourdeau/cyphersolver/issues/5854), CC BY 4.0.

## The notice

The Birmingham Age-Herald (Birmingham, Alabama), Sunday 18 May 1919, p. 9, in the reports of the Boy Scout troops. Library of Congress, Chronicling America, LCCN sn85038485.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 18 May 1919, p. 9 (`1919-05-18`) | 18 May 1919 | 59 | 55 | 4 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

Each letter is moved by thirteen places: n = a, o = b, and so on. The table is in `key.tsv`.

## What it is

An open challenge, with real news in it. Under the code the troop says in clear that it will write its news in code "until someone finds it out", and that the scout who finds out will get a prize. The paper has left out two words: the office to which Handen was elected, and most likely *no* before *name*. *Bycycle* and *corp* are the paper's own spellings. The contributor searched the machine text of the paper up to June 1920 and found no second report in code, no winner and no solution.

## How the key was found

The contributor's account (issue #5854, quoted):

> From the letters alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a search of the machine text of the Library of Congress's newspapers (2,657 files) for lines whose words are dictionary words only in one of the simplest alphabets.
> 2. **Is it the only text?** There are 104 simple ways of writing: 26 shifts and 26 backward alphabets, each with the words forwards or backwards. This one gives 48 dictionary words out of 59 (most of the others are names); the best of the rest gives 13.
> 3. **Control.** 200 passages of 59 words and about as many letters, taken from the New York Herald of 1872 to 1875, each put by lot into one of the 104 ways. Taking the way that gives the most dictionary words named the right one in all 200.
> 4. **Two copies.** Both from the page picture, the second by a helper of the same model who saw only the cut-out picture, without key or text. They agree in all 275 signs, so the misprints are the paper's.
>
> **Printed before?** The troop announced its "surprise" on 11 May 1919 (p. 25). I searched the machine text of the paper up to June 1920: there is no second report in code, no winner of the prize and no solution. A web search found none either.

## Other keys

Other notices here are written with a shift (`karlshamn1881`, `nyherald1874dc`, `nyherald1875`); other writers, no link.

## Transcription doubts

- none: the two copies of the contributor agree, and so does the scan; the misprints are in the paper.

## Verification

- The review compared the copy with the scan line by line: no difference.
- Not checked: the issue of 11 May 1919 (p. 25), the later issues, the contributor's control.
- `python decode.py --check`: 55 of 59 words, no unmarked difference. `docs/_replay.py ageherald1919 --check` reproduces.

## Remaining gaps

- four misprinted words - blocker: illegible; canrles, cwas, leades, ratrol: the misprints are in the paper; no second printing is known

## Escalation

- [x] siblings: the contributor searched the paper up to June 1920: no second report in code.
- [x] clear-pages: the clear paragraph under the code says what it is; it gives no solution.
- [x] known-keys: a shift of 13; no link with another folder.
- [x] print: no solution found in the paper or on the web (contributor; one web search by the review).
- [n/a] key-rebuild: a rule, complete.
- [x] retry: the four misprinted words were tried with the whole key.

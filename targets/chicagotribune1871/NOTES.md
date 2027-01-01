# Chicago Tribune, 30 April and 7 May 1871: two personals signed "Prince Dog"

Status: read in part (1 Jan 2027). 16 of 25 cipher words (64.0%) in 2 notices are exactly what the key gives; 99 cipher signs. Key state: the rule was recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5858](https://github.com/dbourdeau/cyphersolver/issues/5858), CC BY 4.0.

## The notices

The Chicago Tribune, Sunday 30 April 1871, printed twice, on p. 4 and p. 6, and Sunday 7 May 1871, p. 1. Library of Congress, Chronicling America, LCCN sn82014064. 653 is most likely the writer's own box or address; who the two were is not known.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 30 April 1871, pp. 4 and 6 (printed twice) (`1871-04-30`) | 30 April 1871 | 23 | 15 | 8 | read in part | B |
| 7 May 1871, p. 1 (`1871-05-07`) | 7 May 1871 | 2 | 1 | 1 | read in part | B |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

Each letter stands for the one before it: b = a, c = b, and so on. The table is in `key.tsv`.

## How the key was found

The contributor's account (issue #5858, quoted):

> From the letters alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a search of the machine text of the Library of Congress's newspapers (2,657 files) for lines whose words are dictionary words only in one of the simplest alphabets. The second notice came from reading the paper's personals of the following weeks.
> 2. **Is it the only text?** There are 104 simple ways of writing: 26 shifts and 26 backward alphabets, each with the words forwards or backwards. This one gives 17 dictionary words out of 23 on 30 April; the best of the others gives 7.
> 3. **Control.** 200 passages of 23 words and about as many letters, taken from the New York Herald of 1872 to 1875, each put by lot into one of the 104 ways. Taking the way that gives the most dictionary words named the right one in all 200.
> 4. **Two copies.** Both from the page pictures, the second by a helper of the same model who saw only the cut-out pictures, without key or text. On these scans they differ in 8 of 101 letters on p. 4, in 9 of 101 on p. 6 and in 4 of 62 on 7 May. Where they differ and neither print decides, the word is a hole.
>
> **Printed before?** I know of no solution in print, and a web search found none. Who they were I don't know, and I have not tried to find out.

## The count

On 1 January 2027 the contributor took the notice of 7 May out of the count, by the older 60% rule. By the rule of that day (read in part from 40%) it is counted again.

## Other keys

The same rule as `nyherald1875`, `nyherald1879` and `karlshamn1881`. It is the simplest letter shift; no link is shown.

## Transcription doubts

- n in npofz (money) - read: n; checked: image, decode, transcription; n and u look alike on this scan, as in nf (me), which is kept as a hole. If it is a hole too, the notice has 14 of 23 (60.9%), the same state.
- n in nf (me) - read: n or u, kept as a hole; checked: image, decode, transcription; the two printings do not decide.
- fourth letter of xfbsz (weary) - read: s, kept as a hole; checked: image, decode, transcription; it may be an a.
- first letter of hftn (best) - read: h, kept as a hole; checked: image, decode, transcription; h or k.

## Verification

- The review looked at the scans of all three printings, enlarged. They are coarse: nothing speaks against the copy, but single letters such as n and u could not be confirmed.
- Not checked: a better scan, the contributor's control.
- `python decode.py --check`: 16 of 25 words, no unmarked difference. `docs/_replay.py chicagotribune1871 --check` reproduces.

## Remaining gaps

- nine words with a doubtful, wrong or missing letter - blocker: illegible; the scans are coarse and the print has mistakes; a better scan or the paper itself could settle some of them

## Escalation

- [x] siblings: the contributor read the personals of the following weeks: one more notice, included.
- [x] clear-pages: the clear words of the second notice were used.
- [x] known-keys: the same shift stands in other folders; no link.
- [x] print: no solution found in print or on the web (contributor).
- [n/a] key-rebuild: a rule, complete.
- [x] retry: both printings of 30 April were compared for every open word (contributor).

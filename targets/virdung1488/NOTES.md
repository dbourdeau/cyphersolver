# Latin notes in Glagolitic letters in Johannes Virdung's notebook, Pal. lat. 1375

Status: read. 11 of 12 words (short-text rule: one hole).
Key state: known (the writer's own table).

Not in the catalogue; sent as a new cipher with its solution by Tarruck Wheeler (issue #3643, 24 Dec 2026, 21:29 UTC).

Vatican Library, [Pal. lat. 1375](https://digi.vatlib.it/view/MSS_Pal.lat.1375), ff. 1r, 20r and 44r. Johannes Virdung of Haßfurt wrote the notebook in Kraków in the 1480s; the text on f. 1r is dated 1488. The library catalogue says that the three leaves have secret writing.

## What they say

- F. 1r, in red: *(I)ohannes Blankinus*, the author Giovanni Bianchini.
- F. 20r, in the margin: *item si vis dirigere alikuem it*, "also, if you want to direct someone", and there it stops.
- F. 44r: *dec est operacio ciromancie*, "this is the working of palm reading". *Dec* is a slip for *hec*.

## The key

The signs are Glagolitic letters in their Croatian form. Virdung wrote the same letters above the Cyrillic alphabet in 1487 in another notebook, [Pal. lat. 1439](https://digi.vatlib.it/view/MSS_Pal.lat.1439), f. 39r. Two signs are not Glagolitic: a Latin k (f. 20r) and a dotted circle for o (f. 1r).

## The slip, f. 284r (another alphabet, solved on the page)

A paper slip with an invented alphabet, the plain Latin under each word and the alphabet below. It is a second key, already solved by its writer, so it is noted here and not counted:

*Primo persuadetur michi quod debeam rogare principem ut propinare possem vina in Heydelberga absque solvendo dz ungelt. Queritur si proderit vel ne, etc.(?), ut indulgeret mi° biennio vel triennio.*

"First, I am urged to ask the prince to let me sell wine in Heidelberg without paying the wine tax. The question is whether it will do any good or not, etc.(?), that he grant it ... for two or three years."

Signs, typed with letters that look like them (' is an abbreviation mark):

| Cipher | Letters | Note |
|---|---|---|
| ψ' Ǝ ɘ | p(ri)mo |  |
| ψ' 3 U H 8 ε T' | p(er)suadet(ur) |  |
| Ǝ 2 c Λ 2 | michi |  |
| | (quod) | no clear cipher sign, a smudge at the start of line 2. The plain row has the short sign for quod |
| 8 ε h ε H' | debea(m) |  |
| R ɘ q H R ε | rogare |  |
| ψ' Π c 2 ψ ε' | p(ri)ncipe(m) |  |
| U T | ut |  |
| ψ' ψ 2 Π H R ε | p(ro)pinare |  |
| ψ ɘ 3 3 ε' | posse(m) |  |
| V 2 Π H | vina |  |
| 2' | i(n) |  |
| Λ ε y 8 ε d h' q H | heydelb(er)ga | the plain row has i for y |
| H h 3 □' | absq(ue) |  |
| Q U ε R 2 T' | querit(ur) |  |
| 3 2 | si |  |
| ψ' 8 ε R 2 T | p(ro)derit |  |
| U' d | u(e)l |  |
| Π ε | ne |  |
| | (etc.?) | not cipher, a small sign in thin ink |
| U T | ut |  |
| 2' 8 U d q ε R ε T | i(n)dulgeret |  |
| Ǝ 2' | mi(°) | both rows have a small ring above |
| h 2 ε Π Π 2 ɘ | biennio |  |
| U' d | u(e)l |  |
| T R 2 ε' Π 2 ɘ | trie(n)nio |  |
| 3 ɘ d U ε' 8 ɘ | solue(n)do | this word and the next two stand below the alphabet |
| 8 3 | ds | the plain row has dz, short for das, "the" |
| V Π q ε d T | vngelt |  |

## Checks

- `python decode.py --check`: 12 words, 66 signs.
- We opened all five leaves on digi.vatlib.it. The table, the three notes, the slip and the plain words under it agree with the issue.

## Who read it before

Ludwig Schuba (1992, from p. 88) reads the title of f. 44r and the name on f. 1r, and prints three words of the slip. He does not name the script and gives nothing for f. 20r (as reported). Benedek Láng, *Unlocked Books* (2008), pp. 130-132, shows f. 44r; neither the contributor nor we have read those pages, so he may have named the script.

## Transcription doubts

- f. 44r, first letter - read: d; checked: image, decode, transcription; *hec* is meant
- f. 20r, last word - read: it; checked: image, decode; the note stops there
- letter a - read: a cross form in the words, a form with two stems in the table; checked: image, decode

## Remaining gaps

- f. 20r, "it" - blocker: too-short; the note breaks off

## Escalation

- [x] siblings: the alphabets on ff. 19v and 285r come with their plain letters; no text in them was found (contributor)
- [x] clear-pages: the clear line on f. 1r goes on from the name
- [x] known-keys: Pal. lat. 1439, f. 39r
- [x] print: Schuba 1992 and the Jordanus database (contributor); Láng 2008 not seen
- [n/a] key-rebuild: the alphabet is known
- [x] retry: replayed in the review

## Provenance and licence

Tarruck Wheeler with Claude (Anthropic). The transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3643. The images are copyright of the Biblioteca Apostolica Vaticana and must not be copied here. No person who works with Glagolitic has checked the signs.

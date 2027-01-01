# A Ku Klux Klan telegram of 1923, Jewett to Evans, printed in The Indianapolis Times of 29 January 1924

Status: read (1 Jan 2027). 53 of 66 cipher words (80.3%) in 1 telegram are exactly what the key gives; 340 cipher signs. Key state: recovered for 108 letter values of the five alphabets, from this telegram and another one in the same key.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5849](https://github.com/dbourdeau/cyphersolver/issues/5849), CC BY 4.0.

## The telegram

The Indianapolis Times (Indianapolis, Indiana), Tuesday 29 January 1924, p. 4, in the editorial "Ain't it awful, Mabel?". Library of Congress, Chronicling America, LCCN sn82015313. The paper prints the cipher text only. The telegram is addressed to Evans, the head of the Klan, and signed Jewett. The date, about 1 November 1923, is inferred from the text.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| The Indianapolis Times, 29 January 1924, p. 4 (`1923-jewett`) | 1923, about 1 November (inferred from the text); printed 29 Jan 1924 | 66 | 53 | 13 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

Five alphabets that have nothing to do with each other. The first group of five letters goes by alphabet 1, the next by alphabet 2, and so on; the sixth goes by alphabet 1 again. `key.tsv` has 108 values, written as alphabet:letter.

## What it says

"Extra edition papers" are the evening papers. They tell of money sent to Oklahoma, and that Evans "stated Walton had been obligated". Governor Walton of Oklahoma was on trial before the state senate. The contributor takes *obligated* in the lodge sense, sworn in, and *anti Klan registration* as a law to make the Klan register. Both are his view, not in the telegram.

## The other telegram in the same key

A telegram of 395 letters (XGQIP ZWWLJ YKOLC ...) has been known since C. A. Deavours, "A Ku Klux Klan Cipher", *Cryptologia* 13 (1989), no. 3, and is a challenge at [MysteryTwister](https://mysterytwister.org/challenges/level-x/ku-klux-klan) set by Klaus Schmeh. The same table reads it (69 of 83 words by the contributor's count). It is evidence for the key here and is not counted. Its text was not compared with a source. Files: `known_telegram_transcription.txt`, `known_telegram_decryption.txt`.

## How the key was found

The contributor's account (issue #5849, quoted):

> From the letters. No decipherment of either telegram was seen before.
>
> 1. **Found** by a machine search of the machine text of American newspapers from the Library of Congress (as published on Hugging Face, PleIAs/US-PD-Newspapers), pages of 1840 to 1935, for long runs of words that no English word list knows.
> 2. **The system** I didn't have to find. A web search for Klan ciphers led to MysteryTwister's sheet on the known telegram, which gives what Deavours had worked out: five simple alphabets, a new one after every five letters. It prints the 395 letters of that telegram, says that its last part was left to the reader, and gives a few letters as hints. I haven't been able to read the article, nor the solution that MysteryTwister published on 26 March 2026.
> 3. **The same key.** Set side by side alphabet by alphabet, the two telegrams use their letters alike. In the newspaper that holds only up to the 37th group; from there on every group fits the alphabet after the one whose turn it is. So one group has dropped out at that place, and there the text runs "at the legi | ure to force".
> 4. **The break.** In the known telegram five groups come back twenty groups later, moved by one letter: IFLJH UFXFL RGWZY WLLAY DHUYL, then TIFLJ FUFXF MRGWG QWLLA DDHUY. That is one phrase twice. My first guess for it, "eleven hundred dollars", was half wrong; "thousand nine hundred dollars" opened both telegrams. As a check I then gave my solver (annealing on five-letter sequences of English newspapers) nothing but the letters of both telegrams and the place of the gap: 7 of 12 runs end in the text above, the best of them with 103 of the 108 values of the table. The other five are letters that occur once or twice, and there the sense decides.
> 5. **Control.** Twelve pairs of passages from the New York Herald, of the same lengths, each with five alphabets drawn by lot, three letters in a hundred spoiled and one group left out: the solver read all twelve, with 692 to 711 of 730 letters right.
> 6. **Held back.** The key taken from the known telegram alone, put on this one unchanged, has a value for 319 of its 335 letters, and 308 of them are right (96.6%); 43 of the 66 words come out whole. The other way round it is 349 of 368 (94.8%).
> 7. **Two copies.** Both from the page picture, the second by a helper of the same model who saw only strips of it in mixed order, without key or text. They differ in two of 335 letters. In flfif the enlarged print gives the second copy right. In xeedq the second letter is weak on its left side; laid over the whole column, it matches 23 e's best and no other letter.
>
> **Printed before?** I know of no reading of this telegram. The Library of Congress's own full-text search has it in this paper only, and the known one in none. The Oklahoma papers of January 1924 I couldn't search, because the state's newspaper site lets no program in; a better print, or a reading, may stand there. The holes could be closed from one.

## Transcription doubts

- e in xeedq (second letter) - read: e; checked: image, decode, transcription; worn on the left side; an a has no value in alphabet 1.
- flfif (second letter) - read: l as printed (i would give s), kept as a hole; checked: image, decode, transcription; the two copies differed and the enlarged print has l.

## Verification

- The table applied by script gives the contributor's output for this telegram (335 letters) and for the known one (395 letters).
- The review compared all groups with the scan (address in the transcription file).
- Not checked: Deavours's article, the MysteryTwister solution of March 2026, the text of the known telegram against its source, the contributor's solver and control runs, the newspapers of Oklahoma.
- `python decode.py --check`: 53 of 66 words, no unmarked difference. `docs/_replay.py klan1923 --check` reproduces.

## Remaining gaps

- 13 words with a wrong or missing letter - blocker: illegible; misprints of the newspaper; a better print may stand in an Oklahoma paper of January 1924, not searched

## Escalation

- [x] siblings: the known Klan telegram of 1923 is in the same key and was used.
- [x] clear-pages: the editorial around the telegram was read by the contributor; no plain text.
- [x] known-keys: no other Klan cipher in this repository.
- [x] print: Deavours 1989 and the MysteryTwister solution are known by title only, not seen; the full-text search of the Library of Congress has the telegram in this paper only (contributor).
- [x] key-rebuild: 108 values from both telegrams; the others do not occur.
- [x] retry: every spoiled word was tried again with the whole key.

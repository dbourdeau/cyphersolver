# Two later postcards to Mrs S. J. Briggs

The nine digit values that **Youngwoo Yoon** (yyw0220-rgb, with OpenAI ChatGPT GPT-6) recovered from the 1905 Great Barrington card also read these two postcards. Their shared address is Mrs S. J. Briggs, Box 275, Canaan, Connecticut. The names of the writers remain uncertain. Nicholas Gessler’s Duke-hosted collection supplies the two images of each card, items N and O. The local collection screen found the pair and first transferred Yoon’s key. Two independent image transcriptions per card were checked against that transfer on 12 December 2026. [Yoon’s solution, issue #1737](https://github.com/dbourdeau/cyphersolver/issues/1737) · [Source collection](https://people.duke.edu/~ng46/collections/crypto-paper.htm)

## Ormond Beach, 24 January 1907

> Your letter received with one inclosed. Sorry you are not improving faster. If the weather was pleasant perhaps you would feel better.

Four manuscript lines run below the photograph of the Bostrom Oaks. The handwritten date reads `1-24-’07` and the mailing mark appears to read `JAN 25 1907 A.M.`. The middle initial in `C.[7/T].R.` is angular. [Message and photograph](https://people.duke.edu/~ng46/collections/crypto-pc-ormond-beach-front.jpg) · [Address and mailing mark](https://people.duke.edu/~ng46/collections/crypto-pc-ormond-beach-back.jpg)

Both reviewed transcriptions give that 22-word sequence. Some letters rely partly on comparison and context. Both first passes saw a d-like join where the preferred *pleasant* needs `pl`, and f-like descenders where *perhaps* needs two p’s. The terminal 8 of *perhaps* looks s-like. The joins in *inclosed* and *improving*, the retraced 2 in *weather* and the final digit of *better* also have weaker image support. The address and date are in clear. The transcription retains the dot after *one*, the comma-like stop after *faster* and the possible dot after the last *you*. The prose above uses sentence punctuation.

## Paso Robles, 31 May 1908

> Your letter came / to-day. No hurry / about the interest, / am here in Hotel / doing chamber work / am (286) miles north / of Los angles. And nearly / that distance [south?] from / San Francisco [context]. ▽ki[p?]
>
> May 31-1908.

Slashes mark manuscript line breaks. The date is in clear. The reverse carries the message and address. The front shows a tree-lined path in the city park. [Message and address](https://people.duke.edu/~ng46/collections/crypto-pc-paso-robles-back.jpg) · [City park photograph](https://people.duke.edu/~ng46/collections/crypto-pc-paso-robles-front.jpg)

- `(286)` is legible as written. Its mechanical output is `(est)`. Reading it as a literal distance is plausible from *miles north*. This distance is unverified.
- The key gives *Los angles*. The interlinear group reads `8466h` in both first passes, giving *sotth*. The earlier transfer and both later reviews favor `8456h`, giving *south*. The caret under the gap after *distance* favors that insertion point.
- Both first passes start the group for the second city with a 7-like sign, and a later sign is heavily inked. The mechanical result is `san nrancis?o`. *San Francisco* is the context-supported reading with an f and a second c.
- The opening sign of the closing group is an inverted triangle with a short stem. The key gives `▽ki?`, or `▽kip` if the final stroke is p. The value of the drawing and the signature remain open.

## Replay

From this directory in the target, run `python3 -B replay.py`. The script checks the original 1905 decryption and prints the two later transcriptions with the same key. [Transcriptions and sign alternatives](transcriptions.tsv) · [Saved replay](replay.tsv)

## Strict counts and article

The 22-word Ormond Beach sequence and the 30-word Paso Robles sequence include six and two context-assisted words respectively. The [word-count record](word_counts.tsv) lists those eight holes. Brackets mark them in the [Ormond Beach reading](ormond1907/reading.md) and the [Paso Robles reading](paso1908/reading.md). Paso Robles counts the hyphenated *to-day* once and leaves the provisionally literal `(286)` outside the count. Dates, Ormond Beach initials and the uncertain Paso Robles sign-off are outside the count. The transcription table and replay preserve all of these fields.

[Two later postcards to Mrs S. J. Briggs](WRITEUP.md)

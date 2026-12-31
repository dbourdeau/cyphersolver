# Protocol: five code words of the Genoa 1577 table (pam, som, fom, Tam, ril)

Written on 31 December 2026, before any answer of the readers described below, and hashed in `PROTOCOL-HASH.txt` (local hash, no outside time stamp).

**What was already known when this was written.** The attestations in `clear_places.tsv` and the contexts in `items.tsv` had been collected and read by the author of this protocol. So the clear-text places are a list, not a blind test. Only the answers of the readers are new. The hypotheses come from coforfe (issues #5492, #5498, #5632), who also found the alphabetical order of the code words.

## Values compared

| Sign | Value in `donjuan/key_frozen.json` | Value proposed by coforfe |
|---|---|---|
| `pam` | nuestro | mucho |
| `som` | luego | ninguno |
| `fom` | none | luego |
| `Tam` | none | nuestro |
| `ril` | none (`vil` and `xil` are gente) | gente |

With `+` the word ends in -a, with `_` in -s.

## Part 1: clear-text places (a list, no score)

Every place known to us where one of these signs stands opposite a decipherment of the time. Source `own`: copy and clear text are in our working files. Source `reported`: another contributor reports the place and we have no copy of the clear text.

## Part 2: readers with a blank (one run)

- `items.tsv` holds every place found with one of the five signs and no clear text in our files, whether it helps the proposal or not. Damaged places are kept.
- In `blind_items.md` the sign is replaced by `____`, the order is shuffled (seed 5632) and an unread code word is `[?]`. Only the ending given by the cipher's mark is shown (`-a`, `-s`).
- Two readers (Claude agents), each alone, get only `blind_items.md`. They are not told how many signs there are, which places share one, or that values are in dispute. For each place they choose one word of a fixed list, or "cannot tell".
- One run. No place is added, removed or reworded afterwards.

An item is usable for a sign when neither reader answers "cannot tell". It is *for* when both choose the proposed word, *against* when both choose the value of the frozen key, and *split* otherwise.

## Verdict, fixed now

- **SUPPORTED**: at least 3 usable items, at least two thirds of them *for*, none *against*, and at least one clear-text place (own or reported) with the proposed word.
- **CONTRADICTED**: more items *against* than *for*.
- **OPEN**: anything else.
- A clear-text place that has another word than the proposed one is always printed beside the verdict, with the explanation offered, if there is one, and who saw the image. A SUPPORTED sign with such a place and no explanation is written "SUPPORTED, one open counter-example".

## Limits known now

- The contexts are Claude models' copies and decodings; no person has read them, and no image was opened for this work.
- Many contexts come from letters whose readers already used the proposed words. The blank removes the word, not the choices they made around it.
- The two readers are the same model, so they are not two independent witnesses. The test says which word the sentence asks for, not what shape is on the paper: T or p, f or s can only be settled on the image.
- Nothing here changes a frozen or hashed file, a key, a count or a status.

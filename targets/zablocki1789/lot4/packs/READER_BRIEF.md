AI work (Claude Opus 5.6, for Brice Dudout), not checked by a person.

# Reader brief: read decrypted late-1780s despatches under the strict convention, v1.0 of 4 Dec 2026 by Malcolm McBratney, reused

You are given machine decryptions of several late-18th-century French diplomatic despatches, each under a neutral
label (R01, R02 ...). Each was made from a key-naive transcription of the cipher and one run of a frozen decoder with a
frozen key. Your job is to write, for each label, a French reading of the cipher words, marked so that a counter can
measure how much of it the key itself gives. You work only in your own folder.

## What you have

- `R<nn>_DECODE.txt` for each label in your batch: the decoder output, line by line.
- `key.tsv`: the key (code, value, status). S and P values are plain values; T values are tentative.
  Use it to try gaps by the alphabetical order of the code (codes run roughly in alphabetical order of their values).
- (Empty in this pack) `N3_FALLBACK.tsv`: groups in your pieces written with a letter under them that have no key line of their own. The
  decoder gave each the value of the bare number. Every word built on one of these is a hole, written `[?word]`.
- This brief.

You have nothing else, and you must not look for anything else: no web, no other folder, no earlier reading, no
transcription, no notes about these despatches. Some labels may be harder than others; read each on its own merits.

## What the decoder output means

- A plain value (S or P status) is printed as is. Stem values end in a hyphen (`répon-`).
- A T value is printed `(x)`. A group with no value is `[1234]`. A doubtful group (the copyist marked a digit `?`)
  is `[?1234]`. Punctuation signs are printed as punctuation. 3078 is never valued.

## What to write

For each label, one file `READING_R<nn>.md`:

1. A header that states: label, "AI work (Claude Opus 5.6, for Brice Dudout), not checked by a person.", and the
   line "Convention: strict; every supplied letter bracketed and a hole; see READER_BRIEF v1.0."
2. The French reading, in the line order of the decryption, one reading line per decryption line, with the line label
   at the start (`p1.01 ...`).
3. After the reading, an English translation (not measured).

And one file `GAPS_R<nn>.tsv` with one line for every hole: `place<TAB>groups<TAB>tried<TAB>best candidate or none<TAB>alphabetical window`.

## The convention (follow it exactly; the counter counts these marks)

- A word is **read** only when the S/P values of its groups give it with nothing supplied. Accents, capitals, i/j,
  u/v and word division are editorial and are not marked. A key value written as an abbreviation (`VMté`, `Cte`)
  stays as written; any expansion is bracketed and is a hole.
- **Every supplied ending or letter is bracketed and is a hole**: `ser[a]`, `direct[e]s`; on a stem value too:
  `nécess[ité]`, `répon[se]`.
- A letter of a value dropped to join two groups: `avoi[-t]ent`, a hole.
- A word with a changed letter: write the whole word as `[?word]`, a hole, and put the change in the gap table.
- Your own guess, a T value, a value that gives no word, an N3 fallback: `[?word]`, one hole per word. A capitalised
  supplied word is always `[?Word]`.
- An unvalued group stays `[1234]`; a doubtful group stays `[?1234]`; one hole each. Opening and closing groups that
  have no place in the sentence stay as unvalued groups.
- **No group is dropped.** Every decrypted group appears in the reading as a word, part of a word, or a hole.
- **Banned forms** (the counter mis-counts them; the lint rejects them): `{+x}`, `{-x}`, `[=x]`, `[x>y]`, `(x)` left
  from the decoder, `[Word]` without `?`.
- Clear passages (words the copyist found written in ordinary script, given as `{...}` in the decryption) are not
  transcribed: put each in an HTML comment `<!-- clear: ... -->`. The count is over cipher words only.
- **No gap untried**: every hole gets a line in the gap table with the alphabetical window of the code where the group
  has no value.

## Rules

- Do not change a value to make a word. If the values do not give the word, it is a hole.
- Do not leave a decrypted group out.
- When done, reply with: labels read, and for each label the number of words and holes you count, and whether the
  text reads as coherent French sentences.

## Output files

`READING_R<nn>.md` and `GAPS_R<nn>.tsv` for each label. Nothing else.

## File layout asked for (added for this work, changes nothing in the convention)
In READING_R<nn>.md put the French under a heading `## Reading` and the English under a heading `## English translation`.
In the English, keep the holes in place as `[...]` or `[?word]`; never supply a value there that the French does not have.
Work on the readings by hand, line by line. No file may be deleted. Open only the files of your own folder.

## Added for lots 3 and 4
- The pieces may be fragments: a text can start or stop in the middle of a sentence. `·` is a null: ignore it.
- **A word that looks strange to you, or that you would only defend "as decoded", is written `[?word]`**, in the text itself, even if S/P values give it.
- For each label also write `NAMES_R<nn>.tsv`: one line per proper name (person or place) in your reading, in order:
  `line label<TAB>word exactly as it stands in the reading, brackets included`. A name in two words gives two lines. An unvalued group you believe to be a name is not listed.
- In your report give, per label: words, holes, and in one sentence whether it makes sense. If a label makes no sense, say so.
- Nothing but the text goes between `## Reading` and `## English translation`: no note, no comment on layout. Notes go above `## Reading`.
- Keep the line label at the start of every reading line, so that words can be traced. A word that runs over a line end is written whole on the line where it begins.
- A `(x)` value is tentative: any word that rests on it is `[?word]`, even when the sense is good.

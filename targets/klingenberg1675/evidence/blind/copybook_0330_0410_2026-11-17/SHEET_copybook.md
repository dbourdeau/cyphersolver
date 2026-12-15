# Label sheet for the Klingenberg cipher of the Biermann copybook, 1675 (sign NAMES only, no values)

Adapted from the repository's blind sheet (targets/klingenberg1675, PR #695, SHEET.md) to the copybook hand: a clerk's
fair hand, signs well formed; the two hash-like signs are distinct. You write what is on the page, not what it means.
Do not decode, do not look for values, do not "correct" a token toward sense.

## Tokens
- Cipher groups are separated by commas. Write them separated by single spaces.
- Numbers: the digits exactly as seen (1-3 digits). Distinguish 1/7, 3/5, 6/0, 8/9 carefully. Doubtful token: append `~`
  and add a comment line `%% l<line> t<pos>: 447 or 441`. Unreadable token: `?`.
- `"` straight after a token = two dots written over it.
- Struck-out groups: `[struck]` (with what you can see inside if legible).
- Clear (German or French) words between cipher: one bracket token with underscores, e.g. [und_daß] (approximate is fine).
- A sign not on this sheet: `{short description}`.

## Sign labels (form only)
| label | form |
|---|---|
| # | large double-barred hash sign (two horizontal bars) |
| H | small single-bar hash-like sign (one bar); count the bars on every hash-like sign |
| - | dash sign standing as a token |
| A | plain lambda / caret (^-shaped, Λ) |
| K | saltire/lambda with an extra hooked stroke ("hooked X", like Ӿ / ϰ) |
| X | plain saltire (x-shaped cross, large) |
| x | small cursive x |
| B | beta / ß-like looped sign |
| C | bracket '[' with no middle bar |
| V | Γ / '[' with a top bar only |
| E | E-like sign with a middle bar |
| D | d with a cross stroke |
| w | w-shaped sign; in this hand a plain d without stroke is also written `w` (say so in a comment) |
| F | q-like sign with a straight descender and a cross |
| Q | q with a crossed (curled) tail |
| G | g-like sign with a curled tail (script g / 9-like) |
| I | I-like stroke sign (capital I with serifs) |
| J | ']'-like sign |
| U | reversed bracket (⊐) |
| L | small L-like sign (⌊) |
| M | pi / m-like triple-stem sign |
| O | big O |
| o | small o |
| 0 | O written like the digit zero |
| P | single cross (+) |
| PP | double-barred cross (‡) |
| T | big T-like sign |
| ⊥ | inverted T |
| y | y-like sign |
| Z | small 2-like sign |

F and Q are both q-like: F has a straight descender with a cross, Q a crossed tail. If you cannot tell, write `F~`.

## File format
One manuscript line = one line of the file. Because `#` is a sign here, comment lines start with `%%` (not `#`).
First line: `%% <ID> img NNN side, lines a-b`. Doubt notes: `%% l<line> t<pos>: 447 or 441`.

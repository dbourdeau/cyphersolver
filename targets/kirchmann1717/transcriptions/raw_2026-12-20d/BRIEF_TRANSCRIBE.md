# Brief for a blind transcriber, kirchmann1717 page 0068R, 20 Dec 2026

You transcribe the numbers of one manuscript page from a microfilm image (Sächsisches Staatsarchiv, Hauptstaatsarchiv
Dresden, 10026 Geheimes Kabinett, Loc. 00695/05, frame 0068, right-hand page, numbered 50 at the top). The page is a copy
of a French letter in which many words are written as cipher numbers between clear French words. You never see a key, a
decipherment or any other reading of this page; do not try to decipher anything. Only the ink counts.

Folder: `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/kirchmann_fix_2026-12-20/`
May open: this brief; `settle/crops/0068R_b1.jpg` ... `_b5.jpg` (five overlapping horizontal bands, top to bottom,
enlarged 1.2x); the frame `../../sources/raw/manteuffel1716_r2/695-05/0068.jpg`; tools `settle/crop.py SRC OUT x0 y0 x1
y1 [maxside]` and `settle/enhance.py SRC OUT x0 y0 x1 y1 [scale]` (sheet of enhanced views of a small box). Put your own
crops in your folder's `zoom/`. Open nothing else in the project.

Format (one manuscript line per file line, top to bottom; write every line once even where bands overlap):
- numbers separated by spaces, as written (the dots between them are not written);
- `xNNN` for a number struck through with a single thin line. **This is the main difficulty on this page:** in this
  hand many numbers of 200 and above carry a thin stroke through them, and it is easy to miss. Enlarge every group of
  200 and above and decide for each: thin continuous line through the body (struck) or clean body (not struck). Compare
  with groups where the stroke is unmistakable;
- `~NNN` for a number crossed out with heavy strokes or blotted out (a deletion);
- `{a|b}` when you cannot decide between values (e.g. `{x204|204}`, `{46|48}`); `{?}` for an unreadable group;
- clear French words in angle brackets `<...>` (all of them, as far as you can read them; `?` for unread letters);
- interlinear words written above a line: at the end of that line after ` || gloss: `;
- a long diagonal pen line across the page is a later cancellation mark: ignore it, but if it hides a group's own
  stroke write the group as `{N|xN}`.
- last line of the file: `# doubts: N` (the number of braces you wrote).
Write `0068R.txt` and then `DONE.txt` in your folder. Work slowly; enlarge each line.

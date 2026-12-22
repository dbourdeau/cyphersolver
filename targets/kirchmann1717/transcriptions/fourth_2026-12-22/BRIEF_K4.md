# Struck or plain: 186 numbers in letters of 1716-17 on microfilm frames (reader K4)

Frames: "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/manteuffel1716_r2/695-05/NNNN.jpg", about 4470 x 3750 px. Each shows two
pages: L = left page (left of about x 2200), R = right page (0080R: the right-hand column of the right page). Lines are counted from 1 down the page; small
words between the lines are not lines, so the count can be off by one or two: find the number by its neighbours (the row is given).

ASK.tsv: id, page, line, the numbers of that line as a reader wrote them with the place marked `[[?]]` (other doubtful numbers shown `{?}`), and the options.
Choose the option the ink shows.

What decides. The writer struck single numbers with a short stroke of his own (`x` before a number in the options). Much later a hand ruled long
straight lines through whole rows of numbers; those lines are no part of any number. So a number under a ruled line may be plain (only the ruled line
crosses it) or struck (its own stroke as well: often thicker or darker, often slanting, starting and ending with the number, sometimes giving two lines
through it, or a stroke where the ruled line does not run).

How to look, for every place:
1. First, for each page you work on, make an exemplar sheet: crop at full resolution (no shrinking) three numbers on that page that are clearly struck
   (a short stroke through one number only, where no ruled line runs, if there is such) and three that are clearly plain; enlarge them 4x and keep the
   sheet in K4/work/ (name it exemplars_<page>.png). Compare every place on the page with it.
2. Crop each place at full resolution, a window of about 350 x 120 px around the number, and enlarge it at least 4x; also look at the whole row.
   Keep the crop (K4/work/<id>.png).
3. Struck only if you see a stroke of its own beside or besides the ruled line; plain only if you see that only the ruled line crosses it (or nothing);
   otherwise `undecided`. For digits: the clerk's 6 is like a b, his 2 like r or z, his 8 like a slanted S, 1 and 7 differ by the top bar, 4 is open.
4. Never choose by what might make sense: there is none to find; you have no key. Answer `undecided` whenever the ink does not decide.

Write K4/ANSWERS.tsv: `id<TAB>answer<TAB>grade<TAB>note` (answer = one option exactly as written, or `undecided`; grade sure / likely / undecided;
note: what you saw, e.g. "own slanting stroke under the ruled line", "ruled line only"). Do all 186 rows.

You are a blind reader: open only the frames, this brief and ASK.tsv; no other file of the project (not other folders of output/, not K3/, not any
DEFECTS file); no network; write only in K4/; start no other agents. If python3 has no PIL, use macOS sips. When done write K4/DONE.txt (counts per
grade) and finish with a short message: done, counts, anything that stopped you. Do not quote your answers in the message.

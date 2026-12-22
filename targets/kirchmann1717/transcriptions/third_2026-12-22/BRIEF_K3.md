# Two jobs on letters of 1716-17 in microfilm frames (reader K3)

Frames: "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/manteuffel1716_r2/695-05/NNNN.jpg", about 4470 x 3750 px. Each shows two
pages: L = left page (left of about x 2200), R = right page (0080R: the right-hand column of the right page). Make your own enlarged crops (PIL with
python3 -I, or macOS sips if PIL is missing) in K3/work/, and keep the crop of each place you judge. Lines are counted from 1 down the page; small words
written between the lines are not lines, so the count can be off by one or two: find the place by its neighbours.

## Job 1: ASK.tsv, 166 places in rows of numbers
Each row gives page, line, the numbers of that line as a reader wrote them, with the place marked `[[?]]` (other doubtful numbers shown `{?}`), and two or
more options. Look at the place on the enlarged frame and choose the option the ink shows. Rules:
- A later hand ruled long lines through whole rows of numbers. They are no part of a number. `x` before a number means the writer struck that number
  with a short stroke of its own. Choose an `x` option only if you see such a stroke of its own (thicker, doubled, tilted, or ending with the number)
  BESIDES the long line; choose the plain option only if you see that it has none. If the long line hides it, answer `undecided`.
- For digits: the clerk's 6 is like a b, his 2 like r or z, his 8 like a slanted S, 1 and 7 differ by the top bar, 4 is open.
- Do not choose by what would make sense; there is no sense to find here. Answer `undecided` whenever the ink does not decide.
Write K3/ANSWERS.tsv: `id<TAB>answer<TAB>grade<TAB>note`, answer = one option exactly as written or `undecided`, grade = sure / likely / undecided, a few
words of note (what you saw). Do all 166 before job 2. When ANSWERS.tsv is complete, write K3/JOB1_DONE.txt and do not change ANSWERS.tsv afterwards.

## Job 2: text/, the clear words of 23 pages
Each file is a transcription of the clear (French) words of one page, `page<TAB>line<TAB>text`; `#` stands for numbers (a run of cipher numbers, or a
date in figures); `«a|b»` is a place two readers could not settle; line 99 "(at the foot ...)" is a note in another hand. Compare every word with the
image and list every difference in K3/TEXT_CHECK.tsv: `page<TAB>line<TAB>file_has<TAB>image_shows<TAB>grade<TAB>note` (grade sure / likely / undecided).
For each `«a|b»` give a line too (image_shows = a, b, or undecided). Spelling, accents and abbreviations as written; ignore punctuation and spacing of
abbreviations. A word you cannot read: image_shows `[?]`. Do not correct the writer's French.

You see no key, decode or reading. Open only the frames, this brief, ASK.tsv and the files in text/; no other file of the project; no network; write only
in K3/; start no other agents. When done, write K3/DONE.txt (counts) and finish with a short message: done, counts, anything that stopped you. Do not
quote your answers in the message.

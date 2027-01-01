"""Count the words of reading.md; words in [brackets] were corrected from the draft and do not count as read from the cipher."""
import pathlib, re
t = (pathlib.Path(__file__).resolve().parent / 'reading.md').read_text(encoding='utf8').strip().splitlines()[-1]
w = t.split(); c = [x for x in w if x.startswith('[')]
print('words %d, sure %d, corrected from the draft %d, fraction %.3f' % (len(w), len(w) - len(c), len(c), 1 - len(c) / len(w)))

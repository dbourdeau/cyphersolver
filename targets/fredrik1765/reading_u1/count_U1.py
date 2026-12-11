"""Count the marked reading of U1 (marked_U1.txt): a word is a run of non-space characters after joining words broken at a
line end ("-" at the end of a line); an elided word stays with its host ("j'en", "d'aussi" are one word each). A word holding
any {..} is probable, one holding [?] is unread, [?n] counts n unread words, anything else is sure. <nulls> is not a word.
Run from the repository root:  python -I targets/fredrik1765/reading_u1/count_U1.py"""
import re
P = 'targets/fredrik1765/reading_u1/marked_U1.txt'
lines = [l.rstrip('\n') for l in open(P, encoding='utf-8') if re.match(r'\d\d ', l)]
text = ''
for l in lines:
    l = l[3:].replace('<nulls>', ' ')
    text += l[:-1] if l.endswith('-') else l + ' '
sure = prob = unread = 0
for w in text.split():
    m = re.fullmatch(r'\[\?(\d*)\]', w.strip('.,;:'))
    if m:
        unread += int(m.group(1) or 1)
    elif '[?' in w:
        unread += 1
    elif '{' in w or '}' in w:
        prob += 1
    elif re.search(r'\w', w):
        sure += 1
tot = sure + prob + unread
print('U1 words: %d sure, %d probable, %d unread, of %d total (read %d of %d = %.1f%%; sure %.1f%%)'
      % (sure, prob, unread, tot, sure + prob, tot, 100 * (sure + prob) / tot, 100 * sure / tot))

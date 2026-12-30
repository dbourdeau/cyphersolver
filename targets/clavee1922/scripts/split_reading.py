"""Split reading.md into texts/<letter>_reading.md (Spanish, our reading) and texts/<letter>_translation.md (our
English), one pair per letter, for outcome.texts. reading.md stays the source; rerun after editing it."""
import pathlib, re
T = pathlib.Path(__file__).resolve().parent.parent
s = (T / 'reading.md').read_text(encoding='utf-8')
for sec in re.split(r'\n(?=## DCXXI)', s)[1:]:
    head, body = sec.split('\n', 1)
    q = head[3:].split(',')[0]
    es, en = body.split('**English.**', 1)
    (T / 'texts' / f'{q}_reading.md').write_text(f'{head}\n\nOur reading (Spanish); see ../reading.md for the conventions.\n{es.rstrip()}\n', encoding='utf-8')
    (T / 'texts' / f'{q}_translation.md').write_text(f'{head}\n\nOur English translation of our reading.\n\n{en.strip()}\n', encoding='utf-8')
    print(q)

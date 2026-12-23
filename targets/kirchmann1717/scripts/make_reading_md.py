"""make_reading_md.py: write READING_N1_words.md from reading/COUNT_N1.txt (count_reading.py --detail output) and the anchors
of transcriptions/*_final.tsv. Claude Opus 5.5, 18 Dec 2026.
Superseded on 20 Dec 2026 by scripts/mark_readings.py, which writes READING_N1_words.md under the rule-c count; kept for the record."""
import csv, re
from pathlib import Path
H = Path(__file__).resolve().parent.parent
anch = {}
for p in ['0059R','0060L','0060R','0061L','0061R','0062L','0062R']:
    for r in csv.DictReader((l for l in open(H/'transcriptions'/f'{p}_final.tsv', encoding='utf-8') if not l.startswith('#')), delimiter='\t'):
        anch[(p, r['run_no'])] = r['anchor_words']
out = []; tot = None
for l in open(H/'reading'/'COUNT_N1.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if l.startswith('TOTAL') or re.match(r'^0\d{3}[LR]:', l): out.append(('sum', l)); continue
    f = l.split('\t')
    if len(f) != 3: continue
    page, run, words = f; ws = []
    for w in words.split(' '):
        m = re.match(r'^(.*)\((read|read-doubt|read-slip|read-gloss|hole)\)$', w)
        word, cls = (m.group(1), m.group(2)) if m else (w, 'read')
        if cls == 'hole': ws.append('[?]' if word == '[?]' else f'[{word}]')
        elif cls in ('read-doubt', 'read-slip'): ws.append(word + '⁺')
        elif cls == 'read-gloss': ws.append(word + 'ᵍ')
        else: ws.append(word)
    out.append(('run', f'| {page} | {run} | {anch[(page, run)]} | {" ".join(ws)} |'))
hdr = """# Kirchmann ("131") to Manteuffel, The Hague, 3 January 1717 (N1): every cipher word, counted

HStA Dresden, 10026 Geheimes Kabinett, Loc. 00695/05, frames 0059R-0062R. Key DECODE R5075 with its cancel rule,
applied unchanged to `transcriptions/<page>_final.tsv` (the frozen settled files with the groups of
`transcriptions/SETTLE_N1_2026-12-18.tsv` settled on enlarged crops). Unedited output: `decode/<page>_final.txt`.
Reading and count: Claude Opus 5.5, 18 Dec 2026; no person has checked it.

This file gives the cipher words only, run by run, after the clear words the transcribers noted before each run
(the clear text of the letter is not transcribed in full here). `reading/N1_runs.tsv` is the source;
`python3 -I scripts/count_reading.py keys/R5075_key.tsv transcriptions reading/N1_runs.tsv glosses/gloss_settled.tsv reading/CHECKS_N1.tsv --detail`
re-makes the count.

Conventions: accents, u/v and i/j are not marked (the decode has u and i); <Name> = a name or term code as the key
gives it, one cipher word; `[word]` = a hole: a word the key does not give from the groups as transcribed (a letter
changed, supplied or extra; a code we cannot value); `[?]` = an unread cipher word; `word⁺` = read by the read bar's
one-digit rule (a doubtful group whose readings differ by one digit, or a group one digit off that was looked at on
the image: `reading/CHECKS_N1.tsv`); `wordᵍ` = a hole by the key that the interlinear gloss of the time over the run
gives (read by the period decipherer, not by us). A word cut by clear syllables is written `accommo-` / `-ment` and
counted once.

"""
lines = [hdr, '## Count', '']
lines += ['- ' + s for k, s in out if k == 'sum']
lines += ['', '## Cipher words, run by run', '', '| Page | Run | Clear words before the run (transcribers\' anchor) | Cipher, read |', '|---|---|---|---|']
lines += [s for k, s in out if k == 'run']
(H/'READING_N1_words.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('written')

"""Replay adapter for docs/_replay.py: keys/R5075_key.tsv, with its cancel rule, on the transcriptions of the seventeen papers,
compared with the counted readings.

The words of the reading are shown as the ledgers class them:
  plain      the key's own output (a name is one word, joined with _)
  [word]     not the key's plain output: one option of a doubtful group {a|b}; the office's decipherment, clear column or words
             between the lines; the office's freer clear texts (0054R-0055R, 0065R-0067R); or a hole whose sense we give.
             The last two are not counted as read: they are 206 of the 2,529 words, less the words shown as [..]
  wo[r]d     the bracketed letters come from a one-digit slip of the clerk seen on the image (the whole word is bracketed when
             the slip gives a name code in place of a letter)
  [..]       a hole with no sense given
"Exact" and "marked" are docs/_replay.py's classes, not our count. Of the 2,079 words it calls exact, 1,992 stand in stretches of the
key's own output; the other 87 are words bracketed here as not the key's own, whose letters the tool matches while it passes over a
wrong sign beside them. The counted figures (2,323 of 2,529 read; 2,045 by the key alone) come from scripts/papers_count.py, new_count.py and g_count.py.

A doubtful group has no value in the mechanical decode. A struck number cancels the number before it, which then does not appear.
Codes for figures (100,000; 3) have no letters and are not compared. Halves of a word cut at the end of a run stand as two words, and
the end of a word begun in clear stands as one, so this counts more words than the ledgers do.
A line is a stretch of one cipher run in which every word is the key's own, or a stretch in which none is; the cuts follow the
alignment of scripts/count_reading.py. Without them docs/_replay.py slides letters over the long names (33 letters for one code)
and calls exact words different. Signs left over between two stretches go to the bracketed one."""
import csv
import re
import sys
from itertools import groupby
from pathlib import Path

H = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(H / 'scripts'))
import count_reading as cr  # noqa: E402  (the key loader, cancel rule and alignment used by every count)

DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'keys/R5075_key.tsv',
           'transcription': ['transcriptions/<page>_p.tsv, else _c, _final, _settled (nine papers)', 'reading/new_runs.tsv (M1-M4)',
                             'transcriptions/g_2026-12-22/settled/<page>.tsv (G1, G2, G4, G5)'],
           'reading': ['READING_papers_words.md', 'reading/new_readings.tsv with READING_new_words.md',
                       'reading/g_readings.tsv with READING_g_words.md']}
WORD = re.compile(r'<[^>]*>\S*|\[[^\]]*\]|\S+')


def table(path):
    """Rows of a ledger's Markdown tables, without the header and rule rows."""
    for line in (H / path).read_text(encoding='utf-8').splitlines():
        if line.startswith('| ') and not line.startswith(('| Page', '| Letter')):
            yield [c.strip() for c in line.strip().strip('|').split('|')]


def tsv(path, **kw):
    with open(H / path, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', **kw))


def show(word):
    return word.replace('<', '').replace('>', '').replace(' ', '_')


def paper_word(w):
    """A word of READING_papers_words.md -> (the bare word, the word as shown, is it the key's own?)"""
    if w == '[?]':
        return w, '[..]', False
    if w.startswith('['):
        return w[1:-1], '[' + show(w[1:-1]) + ']', False
    if w[-1] in 'ᵈᵍᵐ':
        return w[:-1], '[' + show(w[:-1]) + ']', False
    if '{+' in w:
        bare = re.sub(r'\{\+([^}]*)\}', r'\1', w)
        return bare, '[' + show(bare) + ']' if w.endswith('{+}') else re.sub(r'\{\+([^}]*)\}', r'[\1]', show(w)), False
    return w, show(w), True


def papers():
    where = {}
    for page, run, text in table('READING_papers_words.md'):
        if page not in where:
            f = next(p for s in ('_p', '_c', '_final', '_settled') for p in [H / 'transcriptions' / f'{page}{s}.tsv'] if p.exists())
            where[page] = {r['run_no']: r['numbers'].split() for r in cr.rows(f)}
        yield page, run, where[page][run], [paper_word(w) for w in WORD.findall(text)]


def later(readings, unit, runs, ledger, word_col):
    """M1-M4 and the G papers: words from the readings file, classes from the ledger (which leaves out the ends of cut words)."""
    cls = {}
    for row in table(ledger):
        cls.setdefault((row[0], row[1]), []).append((row[word_col], row[-1]))
    last, cut = 'key', False
    for r in tsv(readings):
        k = r[unit], r['run']
        left, out = list(cls.get(k, [])), []
        for w in WORD.findall(r['reading']):
            if left and (left[0][0] == w or left[0][0].split('+')[0] == w.rstrip('-')):
                last = left.pop(0)[1]
            elif w.startswith('-'):
                if not cut:
                    last = 'key'          # the end of a word begun in clear: not in the ledger, compared like the rest
            else:
                raise SystemExit(f'{ledger}: {k} {w} is not in the ledger')
            own = last == 'key'
            out.append((w, '[..]' if w == '[?]' else show(w) if own else '[' + show(w) + ']', own))
            cut = w.endswith('-')
        if left:
            raise SystemExit(f'{ledger}: {k} has words left over: {left}')
        yield *k, runs(*k), out


def lines():
    """-> [(label, [(number, value)], [word as shown])]"""
    plain, struck = cr.load_key(H / 'keys/R5075_key.tsv')
    new = {(r['letter'], r['run_no']): r['numbers'].split() for r in tsv('reading/new_runs.tsv', quoting=csv.QUOTE_NONE)}
    g = {(p.stem, r['run_no']): r['numbers'].split() for p in (H / 'transcriptions/g_2026-12-22/settled').glob('0*.tsv')
         for r in tsv(p, quoting=csv.QUOTE_NONE)}
    res = []
    for gen in (papers(), later('reading/new_readings.tsv', 'letter', lambda a, b: new[a, b], 'READING_new_words.md', 4),
                later('reading/g_readings.tsv', 'page', lambda a, b: g[a, b], 'READING_g_words.md', 2)):
        for page, run, toks, words in gen:
            dec = cr.decode(toks, plain, struck)
            units = [(toks[i], v.strip('[]') if v is not None else None) for v, i, _ in dec]
            dsym = [(s, n) for n, (v, _, _) in enumerate(dec) for s in cr.syms(v)]
            rsym = [(s, n) for n, (bare, _, _) in enumerate(words) for _, ss, _ in cr.parse_reading(bare) for s in ss]
            at = {}
            for i, j in cr.align([s for s, _ in dsym], [s for s, _ in rsym]):
                if i is not None and j is not None:
                    at.setdefault(rsym[j][1], []).append(dsym[i][1])
            parts = [(own, [n for n, _ in grp]) for own, grp in groupby(enumerate(words), key=lambda x: x[1][2])]
            start = 0
            for k, (own, ns) in enumerate(parts):
                end = len(units)
                if k + 1 < len(parts):
                    end = max(at.get(ns[-1], [start - 1])) + 1 if own else min(at.get(parts[k + 1][1][0], [start]))
                    end = max(end, start)
                shown = [words[n][1] for n in ns]
                if not own and any(v and len(v) > 2 for _, v in units[start:end]) and not any('<' in words[n][0] for n in ns):
                    shown = ['[' + re.sub(r'[\[\]]', '', w) + ']' if re.search(r'\w', w) else w for w in shown]
                res.append((f'{page}.{run}' + (f'.{k + 1}' if len(parts) > 1 else ''), units[start:end], shown))
                start = end
    return res


def mechanical():
    return [(label, [units]) for label, units, _ in lines()]


def reading():
    return {label: ' '.join(words) for label, _, words in lines()}


if __name__ == '__main__':
    for lab, us, ws in lines():
        print(lab, ''.join(v if v is not None and len(v) < 3 else f' [{v}] ' if v else '?' for _, v in us), ' '.join(ws), sep='\t')

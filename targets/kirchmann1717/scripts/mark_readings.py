"""mark_readings.py: write the marked word ledgers from the counts (Claude Opus 5.5, kirchmann_final, 20 Dec 2026).

python3 -I scripts/mark_readings.py      (from the target folder; reads reading/COUNT_*.txt, writes READING_*_words.md)

The counts (reading/COUNT_*.txt) are the --detail output of scripts/count_reading.py --no-doubt-rule; this script
changes no count. For every cipher word it takes the class the counter gave and writes it in the repository's
marking (README, Conventions):
  word          read: every letter given by the key from the groups as transcribed;
  [word], [?]   a hole;
  wo{+r}d       read by the one-digit slip rule after a look at the image (reading/CHECKS_*.tsv): the letters in
                {+...} are those the key does not give from the groups as transcribed (the corrected group's
                letters), found by aligning the word with the decode of its run;
  <Name>{+}     a name code read by the slip rule (the code as transcribed gives another value or none);
  wordᵍ         a hole by the key whose letters stand in an interlinear gloss of the time over the run: read by the
                period decipherer, not by us (glosses/).
A leading '-' continues a word begun in clear text or on the page before and is not counted again.
It checks that the number of marked words of each class equals the counter's totals, and stops if not.
"""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H / 'scripts'))
import count_reading as cr   # the counter's own decode, alignment and reading parser

plain, struck = cr.load_key(H / 'keys' / 'R5075_key.tsv')

def tfile(page):
    for suf in ('_d', '_c', '_final', '_settled'):   # the counter's order
        fp = H / 'transcriptions' / f'{page}{suf}.tsv'
        if fp.exists(): return fp

def trans(page):
    return {x['run_no']: x for x in cr.rows(tfile(page))}

TOK = re.compile(r'<[^>]+>[a-z]*(?:\([^)]*\))?|[^\s(]*\(fragment, [a-z-]+\)|\S+')

def detail_runs(count_file):
    out, totals = [], None
    for l in open(count_file, encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('TOTAL'): totals = l
        f = l.split('\t')
        if len(f) != 3 or not re.match(r'^0\d{3}[LR]$', f[0]): continue
        toks = []
        for t in TOK.findall(f[2]):
            m = re.match(r'^(.*)\((read|read-doubt|read-slip|read-gloss|hole|fragment, [a-z-]+)\)$', t)
            toks.append((m.group(1), m.group(2)) if m else (t, 'read'))
        out.append((f[0], f[1], toks))
    return out, totals

def mark_slip(page, run, reading, wi_target, tr):
    """letters of word wi_target that the key does not give from the groups as transcribed -> wo{+r}d"""
    toks = tr[run]['numbers'].split()
    dsym = []
    for v, gi, vals in cr.decode(toks, plain, struck): dsym += cr.syms(v)
    words = cr.parse_reading(reading)
    rsym, rsrc, rpos = [], [], []
    for wi, (k, ss, raw) in enumerate(words):
        for n, s in enumerate(ss): rsym.append(s); rsrc.append(wi); rpos.append(n)
    bad = set()
    for i, j in cr.align(dsym, rsym):
        if j is None or rsrc[j] != wi_target: continue
        if i is None or dsym[i] != rsym[j]: bad.add(rpos[j])
    k, ss, raw = words[wi_target]
    if k == 'name': return raw + '{+}'
    # map symbol positions to characters of raw (the counter drops non-letters and folds j/v)
    chars = [c for c in raw]; letter_idx = [n for n, c in enumerate(chars) if cr.norm(c) or c == '?']
    if not bad or len(bad) >= len(letter_idx): return None
    s, inside = '', False
    for n, c in enumerate(chars):
        pos = letter_idx.index(n) if n in letter_idx else None
        b = pos is not None and pos in bad
        if b and not inside: s += '{+'; inside = True
        if not b and inside and pos is not None: s += '}'; inside = False
        s += c
    if inside: s += '}'
    return s

def build(name, runs_tsv, count_file):
    R = [r for r in cr.rows(H / 'reading' / runs_tsv)]
    det, totals = detail_runs(H / 'reading' / count_file)
    assert len(R) == len(det), (name, len(R), len(det))
    cache, lines, n = {}, [], {'read': 0, 'read-slip': 0, 'read-gloss': 0, 'hole': 0, 'unmarked-slip': 0}
    pending_join, last = False, None   # last = (line list, index, class, raw) of the last counted word
    for r, (page, run, toks) in zip(R, det):
        assert (r['page'], r['run']) == (page, run)
        if page not in cache: cache[page] = trans(page)
        words = cr.parse_reading(r['reading'])
        # detail tokens follow the parsed words one for one ('[? n]' is printed n times)
        assert len(words) == len(toks), (page, run, len(words), len(toks))
        out = []
        for wi, ((k, ss, raw), (w, cls)) in enumerate(zip(words, toks)):
            frag = cls.startswith('fragment')
            c = cls.split(', ')[1] if frag else cls
            join_cont = raw.startswith('-') and pending_join and not frag   # as the counter: second half of a cut word
            pending_join = raw.endswith('-')
            if c == 'hole': m = '[?]' if raw == '[?]' else f'[{raw}]'
            elif c == 'read-slip':
                m = mark_slip(page, run, r['reading'], wi, cache[page])
                if m is None: m = raw + '{+}'; n['unmarked-slip'] += 1
            elif c == 'read-gloss': m = raw + 'ᵍ'
            elif c == 'read-doubt': raise SystemExit('doubt-rule word in a --no-doubt-rule count: ' + raw)
            else: m = raw
            out.append(m)
            if frag: continue
            if join_cont:   # the counter folds it into the first half; a hole here makes the whole word a hole
                if c == 'hole' and last and last[2] != 'hole':
                    n[last[2]] -= 1; n['hole'] += 1
                    last[0][last[1]] = f'[{last[3]}]'; last = (last[0], last[1], 'hole', last[3])
                continue
            n[c] += 1; last = (out, len(out) - 1, c, raw)
        anchor = cache[page][run].get('anchor_words', '').strip()
        lines.append((page, run, anchor, out))
    lines = [(p, r_, a, ' '.join(o)) for p, r_, a, o in lines]
    return lines, totals, n

def check(name, totals, n):
    m = re.search(r'by key alone (\d+), doubt-rule (\d+), slip-rule (\d+), period gloss (\d+)', totals)
    want = {'read': int(m.group(1)), 'read-slip': int(m.group(3)), 'read-gloss': int(m.group(4))}
    got = {k: n[k] for k in want}
    if got != want: raise SystemExit(f'{name}: marked words {got} differ from the count {want}')
    return f'{name}: key {want["read"]}, slip {want["read-slip"]} (all marked), gloss {want["read-gloss"]} (all marked)'

HEAD = """# {title}: every cipher word, marked

{where} Key DECODE R5075 (`keys/R5075_key.tsv`) with its cancel rule, applied unchanged to
`transcriptions/<page>_c.tsv` (`0061R_d.tsv` for 0061R, one place settled after the freeze; `_final` or `_settled` where no rule-c file exists), the settlements of rule c
(`freeze/SETTLE_RULE_2026-12-20c.md`) frozen before decoding. Unedited output: `decode/c/`. Reading: Claude Opus 5.5;
count `{count}` by `scripts/count_reading.py --no-doubt-rule`; this file written from it by
`scripts/mark_readings.py` (20 Dec 2026). No person has checked it.

Cipher words only, run by run, after the clear words the transcribers noted before each run (the clear text is not
transcribed in full). Marks: `word` read, every letter given by the key from the groups as transcribed;
`[word]` or `[?]` a hole; `wo{{+r}}d` read by the read bar's one-digit slip rule after the group was looked at on the
image (`{checks}`): the letters in `{{+...}}` are the ones the key does not give from the group as transcribed;
`<Name>{{+}}` a name code read by that rule; `wordᵍ` a hole by the key whose letters stand in an interlinear gloss of
the time over the run (read by the period decipherer, not by us); `<Name>` a name or term code as the key gives it.
Accents, u/v and i/j are not marked (the decode has u and i). A word cut by clear syllables is written `accommo-` /
`-ment` and counted once; a leading `-` on a page's first run continues a word begun before and is not counted.

## Count

{summary}

## Cipher words, run by run

| Page | Run | Clear words before the run (transcribers' anchor) | Cipher, marked |
|---|---|---|---|
"""

SETS = [
    ('N1', 'Kirchmann ("131") to Manteuffel, The Hague, 3 January 1717 (N1)', 'HStA Dresden, 10026 Geheimes Kabinett, Loc. 00695/05, frames 0059R-0062R.',
     'N1_runs.tsv', 'COUNT_N1.txt', 'reading/CHECKS_N1.tsv', 'READING_N1_words.md'),
    ('jan1717', 'Files 0081 and 0083-0094: Pro memoria pour 126 (items 3-5), Manteuffel to Flemming 8 Jan 1717 and [Jan 1717]', 'HStA Dresden, 10026 Geheimes Kabinett, Loc. 00695/05, files 0081L-0094R.',
     'jan1717_runs.tsv', 'COUNT_jan1717.txt', 'reading/CHECKS_jan1717.tsv', 'READING_jan1717_words.md'),
    ('k2', 'Files 0053L, 0056R, 0058L, 0110L-R: Manteuffel to Kirchmann 5 Jan 1717 (rest), pp. 41-41v, p. 80v-81', 'HStA Dresden, 10026 Geheimes Kabinett, Loc. 00695/05.',
     'k2_runs.tsv', 'COUNT_k2.txt', 'reading/CHECKS_k2.tsv', 'READING_k2_words.md'),
    ('cov', 'Covering letter of 5 Jan 1717 (0044R-0045L) and two short lines (0107R, 0108L)', 'HStA Dresden, 10026 Geheimes Kabinett, Loc. 00695/05.',
     'cov_runs.tsv', 'COUNT_cov.txt', 'no look was needed', 'READING_cov_words.md'),
    ('0068R', 'Letter in key R5075, p. 50 (0068R)', 'HStA Dresden, 10026 Geheimes Kabinett, Loc. 00695/05, file 0068R.',
     '0068R_runs.tsv', 'COUNT_0068R.txt', 'no look was needed', 'READING_0068R_words.md'),
]

if __name__ == '__main__':
    for name, title, where, runs, count, checks, outname in SETS:
        lines, totals, n = build(name, runs, count)
        summ = [l for l in open(H / 'reading' / count, encoding='utf-8') if re.match(r'^(0\d{3}[LR]:|TOTAL)', l)]
        text = HEAD.format(title=title, where=where, count='reading/' + count, checks=checks,
                           summary='\n'.join('- ' + s.rstrip('\n') for s in summ))
        text += '\n'.join(f'| {p} | {r} | {a} | {w} |' for p, r, a, w in lines) + '\n'
        (H / outname).write_text(text, encoding='utf-8')
        print(check(name, totals, n), '->', outname, '; slips marked whole (no letter localised):', n['unmarked-slip'])

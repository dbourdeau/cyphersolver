"""Adapter for docs/_replay.py: decode.py's key applied to aliases/f45r.txt ... f47v.txt, against the word-divided
reading column of the per-page line tables (f45r_transcription.md ... f47v_transcription.md), line by line.

The decode rule is decode.py's: one alias character, one value (Lasry's 2023 table for this letter, BnF fr. 3040
f. 16); | ) ~ f are nulls; ! and ? are signs not identified and the heart (&, printed <P>) is a person sign the table
does not value: all three are open codes. Aliases in [ ] (the interlinear insertion on f. 47r line 22) are copied
through undecoded by decode.py and are left out here. The sign T is the key's '&', compared as 'et' on both sides (three pages
print '&', three 'et'). POLYPHONY is what the key notes declare (texts/key.md): '#' is a as often as m, and CON also
serves for COM. Labels are page.line (f45r.01 ...); the tables keep the cipher's lines.

In the reading column: <P>, <P=Roy?>, [!], [?], [sign ?], [heart = person], [X = code sign ...], [unknown sign] and
the bracketed code shapes are holes; [= word], a (word) standing after a word and anything in ( ) with a question
mark are glosses and doubts and are dropped, as are [null], [cont. ...] and the clear [de septembre]; [x], and (x)
inside a word, are marked letters. The prose reading fr3091_no23_gramont.md is not replayed: from f. 45v on it is in
modernised spelling (étoit for the key's estoit).

Note on what this check can show: the aliases record what a glyph reads as where the hand does not separate two signs
(on f. 46r the A-like and M-like hash are written H or # from context), so those choices are not tested here.
The cipher runs on without word division, so words are counted over the reading; a word split over two cipher lines
counts once on each line.
"""
import os, re, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
PAGES = ['f45r', 'f45v', 'f46r', 'f46v', 'f47r', 'f47v']
SOURCES = {'key': 'decode.py (KEY), texts/key.md', 'transcription': ', '.join('aliases/%s.txt' % p for p in PAGES),
           'reading': ', '.join('%s_transcription.md' % p for p in PAGES)}
POLYPHONY = {'#': ['a'], 'c': ['com']}          # texts/key.md: "# is A as often as M"; "CON also serves for COM"
ROW = re.compile(r'^\|?\s*L?(\d+)\s*\|\s*`(.*?)`\s*\|\s*([^|]*)\|\s*([^|]*)(\|.*)?$')


def _key():
    spec = importlib.util.spec_from_file_location('gramont1529_decode', os.path.join(HERE, 'decode.py'))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    key = {}
    for k, v in mod.KEY.items():
        key[k] = None if v in ('?', '<P>') else 'et' if v == '&' else v
    return key


def mechanical():
    key, out = _key(), []
    for pg in PAGES:
        n = 0
        for line in open(os.path.join(HERE, 'aliases', pg + '.txt'), encoding='utf8'):
            line = re.sub(r'^L\d+\|', '', line.rstrip('\r\n'))
            if not line.strip():
                continue
            n += 1
            line = re.sub(r'\[[^\]]*\]', '', line)        # decode.py copies [..] through undecoded (f47r l. 22,
            word = [(ch, key[ch]) for ch in line if not ch.isspace() and key[ch] != '']   # an interlinear insertion)
            out.append(('%s.%02d' % (pg, n), [word]))
    return out


def _clean(s):
    """The reading cell, rewritten without changing its length."""
    pad = lambda new: (lambda m: new.ljust(len(m.group())))
    s = re.sub(r'<P[^>]*>', pad(' #'), s)
    s = re.sub(r'\[(?:X = |sign |heart |unknown sign)[^\]]*\]', pad(' #'), s)
    s = re.sub(r'\[[!?]\]|\[[⊞▯Ꝭ][^\]]*\]', pad(' #'), s)
    s = re.sub(r'\[(?:= |null|cont\.|de septembre)[^\]]*\]', pad(''), s)
    s = re.sub(r'\[\?(\w+) /[^\]]*\]', lambda m: ('[' + m.group(1) + ']').ljust(len(m.group())), s)
    s = re.sub(r'\[l\? \+ null\]', pad('[l]'), s)
    s = re.sub(r'\([^)]*\?[^)]*\)', pad(''), s)                 # (?), (e?), (?= esté): a doubt, not letters
    s = re.sub(r'(?<=\s)\([^)]*\)', pad(''), s)                 # a gloss after the word: (conscevé), (se)
    s = re.sub(r'\((\w{1,2})\)', r'[\1]', s)                    # letters inside a word: d(e), esta(t)
    return s.replace('&', 'et')


def reading_cells():
    """-> {label: (file, line number in the file, cell text as written)}."""
    out = {}
    for pg in PAGES:
        fn = pg + '_transcription.md'
        for n, line in enumerate(open(os.path.join(HERE, fn), encoding='utf8')):
            m = ROW.match(line.rstrip('\r\n'))
            if m:
                out['%s.%02d' % (pg, int(m.group(1)))] = (fn, n, m.group(4))
    return out


def reading():
    return {k: _clean(c) for k, (_, _, c) in reading_cells().items()}

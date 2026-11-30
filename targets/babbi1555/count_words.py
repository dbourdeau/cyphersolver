"""Strict word count of the two readings (reading/reading_*.md). Written 28 Nov 2026 by an AI agent (Claude Opus 5.5).

A word is a token of an `Lnn:` line. A token ending in '-' (or a bracketed cut word ending in '-]', such as `[?be-]`) is joined with the first token of the next line and
counted once. A word is a hole when it carries any mark: `{+...}` (supplied or changed letter), `[?...]`
(doubtful, or outside the key), `[?]` (no value) or `[...]` (an undivided stretch, extent unknown, counted as one).
Every other word comes straight out of the round-2 key.
    python3 targets/babbi1555/count_words.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def words(path):
    toks = []
    for line in path.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^L\d\d: (.*)$', line)
        if m:
            toks.append(re.findall(r'\[[^\]]*\]|\S+', m.group(1)))
    out = []
    carry = None
    for line in toks:
        for i, t in enumerate(line):
            if carry is not None and i == 0:
                t = carry + t
                carry = None
            if (t.endswith('-') or t.endswith('-]')) and i == len(line) - 1:
                carry = t
                continue
            out.append(t)
    if carry:
        out.append(carry)
    return out


def hole(w):
    return '[' in w or '{' in w


for name in ('reading_445_386.md', 'reading_402A_675.md'):
    ws = words(HERE / 'reading' / name)
    holes = [w for w in ws if hole(w)]
    clean = [w for w in ws if not hole(w)]
    clean3 = [w for w in clean if len(re.sub(r"[^a-z]", '', w)) >= 3]
    print(f'{name}: {len(ws)} words, {len(clean)} straight from the key ({len(clean3)} of 3+ letters), '
          f'{len(holes)} holes ({sum(1 for w in holes if w == "[...]")} of them undivided stretches, extent unknown); '
          f'share from the key {len(clean) / len(ws):.3f}')


# Figures per settled transcription (freeze/transcripts/S_*.txt): every written figure (0-9, y, u) and every open
# place ([a/b] or ?) is one figure; dots and marks above are not counted; clear words in braces are left out.
print()
for page in ('445_386', '402A_675', '445_368', '444_127', '444_113'):
    n = dotted = lines = 0
    for line in (HERE / 'freeze' / 'transcripts' / f'S_{page}.txt').read_text(encoding='utf-8').splitlines():
        if not re.match(r'^L\d+:', line):
            continue
        lines += 1
        s = re.sub(r'\{[^}]*\}', '', line.split(':', 1)[1])
        s = re.sub(r'\[del:[^\]]*\]', '', s)
        s = re.sub(r'\[[^\]/]*/[^\]]*\]', 'X', s)
        s = re.sub(r'\[\?(\d+)\]', lambda m: '?' * int(m.group(1)), s)
        figs = re.findall(r'[0-9yuX?][.:]?', s)
        n += len(figs)
        dotted += sum(1 for f in figs if len(f) == 2)
    print(f'S_{page}.txt: {lines} lines, {n} figures, {dotted} with a dot below')

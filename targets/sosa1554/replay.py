"""Replay for docs/_replay.py: in each folder of SUBS, key.tsv over transcription.txt, against the words of reading.md
(words.tsv, written by decode.py count). A hole is passed as the letters that the key gives there and a w, so that it counts as marked and
the words beside it stay in step. Letter 1 is copy A of letter1/ (validation.tsv and words.tsv, written by letter1/decode.py); there a word that
clear signs do not give whole is in brackets. The older texts of this target are not replayed here."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUBS = ['letters2-5']  # guerra1555/ has its own decode.py, which checks every word against its key
DIVIDED = False
POLYPHONY = {'de': ['rr']}  # letter 1, copy A: the sign of ñ stands also for rr, in tierra (3 times) and arrojaron
SOURCES = {'key letters2-5': 'letters2-5/key.tsv', 'transcription letters2-5': 'letters2-5/transcription.txt', 'reading letters2-5': 'letters2-5/reading.md',
           'key letter1': 'letter1/key.tsv', 'transcription letter1': 'letter1/transcription_a.txt', 'reading letter1': 'letter1/reading.md'}


def _mod(sub):
    s = importlib.util.spec_from_file_location('decode_' + HERE.name + '_' + sub.replace('.', 'x').replace('-', '_'), HERE / sub / 'decode.py')
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def letter1():
    """(word, class, [(sign, value), ...]) for copy A, in order; a stray sign between two words is passed over.
    The sign de gets the second of its two values, rr, where the word has rr."""
    val = [l.split('\t') for l in (HERE / 'letter1/validation.tsv').read_text(encoding='utf8').splitlines() if '\t' in l]
    i = 0
    for l in (HERE / 'letter1/words.tsv').read_text(encoding='utf8').splitlines()[1:]:
        _, word, signs, _, cls = l.split('\t')[:5]
        row = []
        for s in signs.split():
            while val[i][0] != s:
                i += 1
            if val[i][1] != '-':
                row.append((s, 'rr' if s == 'de' and 'rr' in word else val[i][1]))
            i += 1
        if word:
            yield word, cls, row


def mechanical():
    out = [('letter1', [row for _, _, row in letter1()])]
    for sub in SUBS:
        dec = _mod(sub)
        out += [(d, [[(s, dec.norm(v) or '?') for _, row in rows for s, v, _x in row if v and not v.isdigit()]]) for d, rows in dec.texts().items()]
    return out


def reading():
    out = {'letter1': [w if c == 'sure' else f'[{w}]' for w, c, _ in letter1()]}
    for sub in SUBS:
        dec = _mod(sub)
        for l in (HERE / sub / 'words.tsv').read_text(encoding='utf8').splitlines()[1:]:
            d, g, w, s = l.split('\t')
            if g or s == '=':
                out.setdefault(d, []).append(dec.norm(w) if s == '=' else f'[{g}w]')
    return {d: ' '.join(ws) for d, ws in out.items()}

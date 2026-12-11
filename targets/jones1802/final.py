"""Final readings of /212 and /217 (8 Dec 2026): entick.py's word-by-word readings, plus the lines counted on
8 Dec 2026 (entick_lines_20261208.tsv) and an explicit table of resolutions, each with its basis and evidence.

Inputs: cipher_words_212.tsv, cipher_words_217.tsv, reading_212_entick.txt, reading_217_entick.txt (all written by
entick.py, unchanged). Outputs: cipher_words_212_final.tsv, cipher_words_217_final.tsv, reading_212_final.txt,
reading_217_final.txt; prints the read shares. Standard library only; deterministic.

Bases (column `basis` of the outputs):
  line      the group as written is the Entick line that gives the word (counted 8 Dec 2026)
  sound     50,66 Can for Khan: the coder's fixed sound spelling, used 8 times, always for the Khan of Erivan
            (Entick has "Cham or Chan" on p. 57; the coder did not use it)
  column    the group as written, with the line counted from the top of column b (b line n = page line n+39):
            the coder's other way of addressing a line, seen twice in /212 (237,18 Messenger, 295,2 Procure),
            both groups checked on the manuscript 8 Dec 2026; elsewhere he counts down the page (237,57 Messenger
            in /217). Found after the tests, by trying b-column counting on every hole with n <= 39 (2 of 8 fit).
  adjacent  the word is on the next or previous line of the same page; the coder's slip of one line
            (the test letter /49 has 8 such slips against its clear copy /51)
  digit     one figure of the group read otherwise gives the line with the word the sentence needs; to be checked
            on the manuscript (the /217 digits were never re-read; the 1/7 and 3/7 pairs recur)
  context   the word is fixed by the sentence alone and the group is not explained by the book
  open      not read
The read share counts `line`, `sound` and `column` only. Under README Conventions ("One-digit slips in a code", 14 Nov 2026)
a whole-word group cannot be emended, so `adjacent`, `digit` and `context` words are holes in the reading ([?word])
until the manuscript shows the figure (then the transcription is corrected and the word is read as written). The
share "with the proposed values" counts them too; it never decides the class.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

# (letter, cipher-word number n in cipher_words_<letter>.tsv) -> (reading, basis, evidence)
RESOLVE = {
    # /217, pages counted 8 Dec 2026 (entick_lines_20261208.tsv)
    ('217', 2): ('letter', 'context', '221,15 is Level; Letter is 221,5; heading formula "Translation ad Sensum of a letter from"'),
    ('217', 6): ('december', 'line', '96,75 December'),
    ('217', 8): ('february', 'line', '145,56 February'),
    ('217', 9): ('send', 'line', '337,65 Send ("I had the honor to send you a messenger")'),
    ('217', 15): ('obtain+ed', 'line', '257,44 Obtain'),
    ('217', 17): ('return', 'line', '320,8 Return'),
    ('217', 19): ('join+ed', 'line', '210,10 Join'),
    ('217', 20): ('station+ed', 'line', '361,65 Station (v.)'),
    ('217', 22): ('name', 'adjacent', '249,61 Nameless; Name (s.) is 249,60'),
    ('217', 25): ('lost', 'line', '226,22 Lost'),
    ('217', 27): ('leg', 'line', '219,78 Leg'),
    ('217', 29): ('gilt', 'line', '165,76 Gilt'),
    ('217', 30): ('golden', 'line', '168,42 Golden'),
    ('217', 39): ('khan', 'sound', '50,66 Can'),
    ('217', 41): ('bribe', 'line', '44,38 Bribe ("he took a bribe of 400 Tomans")'),
    ('217', 43): ('exile+d', 'digit', '138,31 is Exhorter; 138,37 is Exile, v. "to banish, drive out"'),
    ('217', 45): ('khan', 'sound', '50,66 Can'),
    ('217', 54): ('obtain', 'line', '257,44 Obtain'),
    ('217', 57): ('consider', 'line', '78,19 Consider'),
    ('217', 58): ('authorize', 'line', '27,22 Authorize'),
    ('217', 59): ('expence', 'line', '139,13 Expence ("I consider authorize[d] the expence")'),
    # /212
    ('212', 2): ('letter', 'context', '221,25 is Levigate; Letter is 221,5; heading formula'),
    ('212', 8): ('january', 'line', '188,31 January: the manuscript (8 Dec 2026) shows two looped 8s, as first transcribed and as R1 read it (R2, R3 read 180,31 Heresy)'),
    ('212', 42): ('khan', 'sound', '50,66 Can'),
    ('212', 48): ('function', 'adjacent', '160,73 Fun; Function is 160,74 ("exercises the function of patriarch")'),
    ('212', 91): ('khan', 'sound', '50,66 Can'),
    ('212', 96): ('khan', 'sound', '50,66 Can'),
    ('212', 114): ('fortnight', 'digit', '156,57 is Fortunateness; Fortnight is 156,51 ("every week or fortnight")'),
    ('212', 128): ('procur+ing', 'column', '295,2 as written (manuscript 8 Dec 2026): Procure is column b line 2 (295,41) ("no difficulty in procuring messenger")'),
    ('212', 133): ('to', 'adjacent', '387,24 Toad; To is 387,23 ("put an end to all intercourse")'),
    ('212', 143): ('troop', 'digit', '394,33 Trode; Troop is 394,37, the group used for troops in both letters'),
    ('212', 184): ('general', 'digit', '160,30 Fugitive; 164,30 General, the group used for General elsewhere in both letters'),
    ('212', 186): ('khan', 'sound', '50,66 Can'),
    ('212', 189): ('khan', 'sound', '50,66 Can'),
    ('212', 195): ('khan', 'sound', '50,66 Can'),
    ('212', 201): ('messenger', 'column', '237,18 as written (manuscript 8 Dec 2026): Messenger is column b line 18 (237,57) ("treat the messenger very handsomely"); /217 writes 237,57'),
    ('212', 202): ('difficult+ly', 'line', '106,71 Dif\'ficultly: the manuscript (8 Dec 2026) shows 106,71, the middle 0 heavily inked (the blind re-read 166,71 was a misreading); 106,71 is also the "no difficulty" of 3r line 5'),
    ('212', 206): ('where', 'line', '433,25 Where ("carry these people where I may think proper")'),
}


def run(letter):
    src = HERE / f'cipher_words_{letter}.tsv'
    lines = src.read_text(encoding='utf-8').splitlines()
    head = [l for l in lines if l.startswith('#')]
    hdr = next(l for l in lines if l.startswith('n\t'))
    rows = [l.split('\t') for l in lines if l and not l.startswith('#') and not l.startswith('n\t')]
    out, count = [], {'read': 0, 'written': 0, 'total': 0}
    bases = {}
    for r in rows:
        n = int(r[0])
        reading, read = r[5], r[6]
        basis, ev = ('line' if read == 'yes' else 'open'), ''
        if (letter, n) in RESOLVE:
            reading, basis, ev = RESOLVE[(letter, n)]
        elif read != 'yes':
            raise SystemExit(f'/{letter} word {n} {r[4]} unresolved and not in RESOLVE')
        count['total'] += 1
        count['read'] += basis in ('line', 'sound', 'column')
        count['written'] += basis != 'open'
        bases[basis] = bases.get(basis, 0) + 1
        out.append('\t'.join(r[:5] + [reading, 'no' if basis == 'open' else 'yes', basis, ev]))
    t = count['total']
    summary = (f"# read share: {count['read']} of {t} = {count['read'] / t:.3f}; with the proposed values (adjacent, digit, "
               f"context): {count['written']} of {t} = {count['written'] / t:.3f}; bases: "
               + ', '.join(f'{k} {v}' for k, v in sorted(bases.items())))
    (HERE / f'cipher_words_{letter}_final.tsv').write_text(
        '\n'.join([f'# /{letter}: final reading, 8 Dec 2026 (final.py). Bases as in final.py.', summary,
                   'n\tfolio\tms_line\tkind\tgroups\treading\tread\tbasis\tevidence'] + out) + '\n', encoding='utf-8')
    # running text, rebuilt from entick.py's token stream so that the cipher words can be marked: every cipher word
    # (coded group or spelled name) is set in ⟦ ⟧ with its final reading; {word} marks a word not read as written
    # (sound, adjacent, digit, context); [word?] an open word.
    import entick
    pages, ltext, counted = entick.load_lines()
    _rows, words, _stat, meta = entick.look_up(letter, entick.positions_1802(letter, letter == '212'), pages, ltext,
                                              counted)
    items, i = list(zip(words, meta)), 0
    final = {int(o.split('\t')[0]): o.split('\t') for o in out}
    toks, n = [], 0
    while i < len(items):
        w, m = items[i]
        if m[0] == 'name':
            while (i + 2 < len(items) and items[i + 1][1][0] == 'clear' and items[i + 1][0] in ('x', '+', '~')
                   and items[i + 2][1][0] == 'name'):
                w = f'{w} {items[i + 1][0]} {items[i + 2][0]}'
                i += 2
        if m[0] == 'clear':
            toks.append(w)
        else:
            n += 1
            f = final[n]
            rd, basis = f[5], f[7]
            if f[4] != (m[2] if m[0] == 'word' else f[4]):
                raise SystemExit(f'/{letter} word {n}: group mismatch {f[4]} / {m[2]}')
            rd = rd.replace('+', '')
            if basis == 'open':
                cell = rd
            elif basis in ('line', 'column'):
                cell = w.replace('+', '') if m[0] == 'name' else rd
            elif basis == 'sound':
                cell = '{' + rd + '}'
            else:
                cell = '[?' + rd + ']'
            toks.append('⟦' + cell + '⟧')
        i += 1
    assert n == len(out), (n, len(out))
    body = re.sub(r'(.{1,110})(?:\s+|$)', r'\1\n', ' '.join(toks))
    (HERE / f'reading_{letter}_final.txt').write_text(
        f"# /{letter} final reading, 8 Dec 2026 (final.py, from entick.py's token stream and RESOLVE).\n"
        '# ⟦word⟧ = a word written in cipher (a code group or a spelled name); everything else is in clear on the leaf.\n'
        '# {word} = read by sound (khan), adjacent line, one figure read otherwise, or context (cipher_words_'
        f'{letter}_final.tsv gives the evidence); [word?] = open.\n'
        '# Spelled names: a lowercase letter is a letter code that does not start its dictionary line (I, U, N codes;\n'
        '# their values are fixed by the 1798 clear copy /51).\n'
        f'{summary}\n<!-- measure: cipher_markup=⟦⟧ -->\n## Reading\n' + body, encoding='utf-8')
    print(f'/{letter}: ' + summary[2:])
    return count


if __name__ == '__main__':
    tot = {'read': 0, 'written': 0, 'total': 0}
    for letter in ('212', '217'):
        c = run(letter)
        for k in tot:
            tot[k] += c[k]
    print(f"1802 letters together: read {tot['read']} of {tot['total']} = {tot['read'] / tot['total']:.3f}; "
          f"with the proposed values {tot['written']} of {tot['total']} = {tot['written'] / tot['total']:.3f}")

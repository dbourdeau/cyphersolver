"""Decode three letters of BYU Vault MSS 771 (Items 7, 9 and 15) with the Cg.12 key of sfondrati1583. Standard library only.
python decode.py           writes decryption.txt: key.tsv over transcription.txt, sign by sign, nothing corrected
python decode.py count     checks every token of transcription.txt against word_map.tsv (signs and integer splits only,
                           no reading letters), derives key_gives from key.tsv, verifies every word of reading.md,
                           writes words.tsv (for ../replay.py) and prints the count
python decode.py --check   runs all checks without writing files; fails if decryption.txt, words.tsv, word_map.tsv
                           or reading.md is out of step with transcription.txt and key.tsv
"""
import re
import sys
import unicodedata
from pathlib import Path

H = Path(__file__).resolve().parent
SAME = {'v': 'u', 'j': 'i', 'y': 'i'}
WEAK = {'ℓ', 'ℓ.'}


def key():
    return dict(
        l.split('\t')[:2]
        for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines()
        if l and l[:2] != '# ' and not l.startswith('sign\t')
    )


def raw_lines():
    """{document: [(line, [raw_token])]} preserving exact tokens from transcription.txt."""
    out, doc = {}, 'letter'
    for l in (H / 'transcription.txt').read_text(encoding='utf8').splitlines():
        if l.startswith('## '):
            doc = l[3:].split(' ')[0]
        if not l or l[:2] in ('# ', '##'):
            continue
        n, body = l.split('\t')
        out.setdefault(doc, []).append((n, re.findall(r'\{[^}]*\}|\S+', body)))
    return out


def is_clear_or_div(t):
    return (t[0] == '{' and t[-1] == '}' and len(t) > 1) or t == '/'


def texts():
    """{document: [(line, [(sign, value, sure?)])]}; {clear} parts as ('{clear}', None, True). Value '' = null, '?' = no value."""
    k, out = key(), {}
    for doc, lns in raw_lines().items():
        for n, toks in lns:
            row = []
            for t in toks:
                if is_clear_or_div(t):
                    row.append((t, None, True))
                    continue
                s = t[:-1] if t.endswith('?') and len(t) > 1 else t
                v = k.get(s, '?')
                row.append((s, '' if v == '-' else v, s == t and s not in WEAK))
            out.setdefault(doc, []).append((n, row))
    return out


def norm(t):
    t = t.lower().replace('ñ', '~').replace('ç', 'c')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if 'a' <= c <= 'z' or c == '~').replace('~', 'ñ')
    for a, b in SAME.items():
        t = t.replace(a, b)
    return t


def words(section):
    s = re.sub(r'\{[^}]*\}', ' ', section)
    out = []
    for m in re.finditer(r'\[([^\]]*)\]|(\d+)|([^\W\d_]+(?:\.[^\W\d_]\.)?)', s):
        if m[1] is not None:
            w = m[1]
            out.append((w[:-1], '*') if w[-1:] == '*' else (w, 'x'))
        elif m[2] is not None:
            out.append((m[2], '#'))
        else:
            out.append((m[3], ''))
    return out


def sections():
    t = (H / 'reading.md').read_text(encoding='utf8')
    return {s.split()[0].strip('.,'): s.split('\n\n', 1)[1] for s in t.split('\n## ')[1:]}


def show_raw(toks, k):
    out = []
    for t in toks:
        if t == '/':
            out.append('/')
        elif is_clear_or_div(t):
            out.append(t)
        else:
            doubt = t.endswith('?') and len(t) > 1
            s = t[:-1] if doubt else t
            v = k.get(s, '?')
            if v == '-':
                cell = f'[-{t}]'
            elif v == '?':
                cell = f'[?{t}]'
            else:
                cell = f'{v}?' if (doubt or s in WEAK) else v
            out.append(cell)
    return ' '.join(out)


def build_decryption():
    k = key()
    o = ['# Output of key.tsv over transcription.txt, sign by sign, nothing corrected. {clear text}; [?sign] = open sign; [-sign] = null or cancelled sign; val? = doubtful or probable-only sign.']
    for d, lns in raw_lines().items():
        o.append(f'\n## {d}\n')
        o += [n + '\t' + show_raw(toks, k) for n, toks in lns]
    return '\n'.join(o) + '\n'


def derive_words_and_counts():
    k = key()
    rl = raw_lines()
    tx = texts()
    secs = sections()

    by_doc = {}
    wm_lines = (H / 'word_map.tsv').read_text(encoding='utf8').splitlines()
    if not wm_lines or wm_lines[0] != 'document\tline\tword_idx\tsigns\tsplit_len':
        sys.exit('word_map.tsv header must be: document\tline\tword_idx\tsigns\tsplit_len')
    for l in wm_lines[1:]:
        if not l.strip():
            continue
        doc, line, widx, signs, split_len = l.split('\t')
        by_doc.setdefault(doc, []).append((line, int(widx), signs.split(), int(split_len)))

    if list(by_doc.keys()) != list(secs.keys()):
        sys.exit(f'document list mismatch: {list(by_doc.keys())} vs {list(secs.keys())}')

    out_rows = ['document\tkey_gives\treading\tstatus']
    totals = [0, 0, 0, 0]
    report = []

    for doc, sec in secs.items():
        ws = words(sec)
        rows = by_doc[doc]
        if len(ws) != len(rows):
            sys.exit(f'{doc}: reading.md has {len(ws)} words, word_map.tsv has {len(rows)}')

        # 1. Exact unfiltered cipher-token stream check against transcription.txt
        flat_tx = [(n, t) for n, toks in rl[doc] for t in toks if not is_clear_or_div(t)]
        p = 0
        for line, widx, ss, _ in rows:
            if not ss:
                continue
            chunk = flat_tx[p:p + len(ss)]
            if [t for _, t in chunk] != ss or chunk[0][0] != line:
                sys.exit(f'{doc} {line} word {widx}: transcription.txt has {chunk}, word_map.tsv has {ss}')
            p += len(ss)
        if p != len(flat_tx):
            sys.exit(f'{doc}: transcription.txt has {len(flat_tx)} cipher tokens, word_map.tsv consumed {p}')

        # 2. Derive mechanical key_gives and sureness purely from transcription signs + key.tsv
        counts = [0, 0, 0, 0]  # sure, doubtful/weak, other holes, literal numerals
        i = 0
        while i < len(rows):
            j = i + 1
            while j < len(rows) and not rows[j][2]:
                j += 1
            ss = rows[i][2]
            grp_chars = []
            grp_digits = []
            grp_sure = True
            has_active = False
            for t in ss:
                doubt = t.endswith('?') and len(t) > 1
                s = t[:-1] if doubt else t
                v = k.get(s, '?')
                if v == '-':
                    if doubt:
                        grp_sure = False
                    continue
                has_active = True
                if doubt or s in WEAK or v == '?':
                    grp_sure = False
                if v == '?':
                    grp_chars.append('?')
                elif v.isdigit():
                    grp_digits.append(v)
                else:
                    grp_chars.append(norm(v) or '?')
            if not has_active:
                grp_sure = False
            full_g = ''.join(grp_chars)
            full_d = ''.join(grp_digits)

            pos_c = 0
            for idx_in_grp, k_idx in enumerate(range(i, j)):
                rw, mk = ws[k_idx]
                if mk == '#':
                    if j - i != 1 or not grp_sure or full_g or full_d != rw:
                        sys.exit(f'NUMERAL MISMATCH {doc} {rows[k_idx][0]} word {k_idx}: reading={rw!r} digits={full_d!r} chars={full_g!r} sure={grp_sure} signs={ss}')
                    counts[3] += 1
                    out_rows.append(f'{doc}\t\t{rw}\t#')
                    continue
                if full_d:
                    grp_sure = False
                sp = rows[k_idx][3]
                if idx_in_grp < (j - i - 1):
                    if sp < 0 or pos_c + sp > len(full_g):
                        sys.exit(f'{doc} word {k_idx}: invalid split_len {sp} for {full_g!r}')
                    g = full_g[pos_c:pos_c + sp]
                    pos_c += sp
                else:
                    g = full_g[pos_c:]

                if mk == '':
                    if not grp_sure or g != norm(rw):
                        sys.exit(f'UNMARKED MISMATCH {doc} {rows[k_idx][0]} word {k_idx}: reading={rw!r} key_gives={g!r} sure={grp_sure} signs={ss}')
                    st = '='
                    counts[0] += 1
                elif mk == '*':
                    if g != norm(rw) or grp_sure:
                        sys.exit(f'STAR MISMATCH {doc} {rows[k_idx][0]} word {k_idx}: reading={rw!r} key_gives={g!r} sure={grp_sure}')
                    st = '*'
                    counts[1] += 1
                else:
                    st = 'x'
                    counts[2] += 1
                out_rows.append(f'{doc}\t{g}\t{rw}\t{st}')
            i = j

        # 3. Verify character stream matches ../replay.py mechanical()
        mech_chars = ''.join(norm(v) or '?' for _, r in tx[doc] for _, v, _ in r if v and not v.isdigit())
        map_chars = ''.join(r.split('\t')[1] for r in out_rows[1:] if r.startswith(doc + '\t'))
        if mech_chars != map_chars:
            sys.exit(f'{doc}: replay mechanical stream ({len(mech_chars)}) != words.tsv stream ({len(map_chars)})')

        totals = [a + b for a, b in zip(totals, counts)]
        tot_w = sum(counts[:3])
        num_note = f'; {counts[3]} literal numerals' if counts[3] else ''
        report.append(f'{doc}: {counts[0]} of {tot_w} cipher words ({counts[0] / tot_w:.1%}); {counts[1]} doubtful/weak, {counts[2]} other holes{num_note}')

    tot_all = sum(totals[:3])
    num_all = f'; {totals[3]} literal numerals' if totals[3] else ''
    report.append(f'all: {totals[0]} of {tot_all} ({totals[0] / tot_all:.1%}){num_all}')
    return '\n'.join(out_rows) + '\n', report


if __name__ == '__main__':
    dec_txt = build_decryption()
    if sys.argv[1:] == ['--check']:
        on_disk_dec = (H / 'decryption.txt').read_text(encoding='utf8')
        if on_disk_dec != dec_txt:
            sys.exit('decryption.txt is out of step with transcription.txt and key.tsv')
        words_txt, _ = derive_words_and_counts()
        on_disk_words = (H / 'words.tsv').read_text(encoding='utf8')
        if on_disk_words != words_txt:
            sys.exit('words.tsv is out of step with transcription.txt, key.tsv, word_map.tsv and reading.md')
        sys.exit(0)
    (H / 'decryption.txt').write_text(dec_txt, encoding='utf8', newline='\n')
    if sys.argv[1:] == ['count']:
        words_txt, rep = derive_words_and_counts()
        (H / 'words.tsv').write_text(words_txt, encoding='utf8', newline='\n')
        for l in rep:
            print(l)

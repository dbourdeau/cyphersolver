"""Three-way collation of the five telegrams added on 24-25 Dec 2026 (9919-06, 9919-15, 9919-25, 9922-37, 11652-07).

Copy 1: transcription_<id>.txt, made by the agent that then decoded these telegrams and knew the key.
Copy 2: ../blind_copy_2026-12-25/, a blind copy by an AI agent with no repository access, no key, no readings.
Copy 3: the files beside this script, a third blind copy made on 28 Dec 2026 by an AI agent with no repository access,
        no key and no sight of copies 1 and 2 (300 dpi renders of the same Memorica PDF pages). Not edited.

Rule (maintainer decision of 28 Dec 2026, NOTES.md): a place where copies 1 and 2 differ, or where either doubts, is
settled when copy 3 reads it undoubted and agrees with one of the two copies' undoubted readings (two of three
copies agree undoubted); otherwise it stays a hole. A place where copies 1 and 2 agree undoubted stays settled whatever
copy 3 reads (two of three still agree). A word is sure when every one of its groups is settled this way or agreed by
copies 1 and 2, and the key on the settled groups gives the word with no wrong, missing, extra or unvalued number.

Nothing is settled by a look at the image. The copies of 1 and 2 are parsed by ../blind_copy_2026-12-25/collate.py.

python3 -I collate3.py        per place: agree3 / settled (2 of 3) / unsettled, the words and the counts
"""
import importlib.util, pathlib, re

H = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('collate2', H.parent / 'blind_copy_2026-12-25' / 'collate.py')
C2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(C2)

# Words that were holes in the first count, or whose settled groups differ from copy 1, and that the key gives
# exactly on the settled groups: decided here by the decode printed below (the spelling of the period, accents
# not written by the cipher). A word is listed only if every one of its groups is settled.
SENSE = {
    ('9919-25', 'persecución', '50 10 46 37 10 17 13 60 2 1 53'),   # copy 1 read 33 (p) for the last group; 2 and 3 read 53 (n)
    ('9919-25', 'obligar', '1 59 57 2 66 3 46'),                    # copy 1 read 37 (s) for the third group; 2 and 3 read 57 (l)
}


def third(t):
    """Groups of copy 3: list of (value, doubted, alternative, where). '?' alone = a figure seen but unread."""
    q = C2.COPIES[t]; out = []
    for l in (H / f'{q}.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'L(\d+):(.*)', l)
        if not m: continue
        ln, b = m.groups()
        b = re.sub(r'\[[^\]]*\]', ' ', b)          # the copyist's remarks
        b = re.sub(r'\(\d\)', ' ', b)               # the call mark "(1)"
        b = re.sub(r'fecha \d+\.', ' ', b)           # clear text: "fecha 3."
        for tok in re.findall(r'\d+(?:/\d+)?\??|(?<![\w?])\?(?=\.)', b):
            if tok == '?':
                out.append(('??', True, '', f'{q} L{ln}')); continue
            alt = tok.rstrip('?').split('/')
            out.append((alt[0], tok.endswith('?') or len(alt) > 1, alt[1] if len(alt) > 1 else '', f'{q} L{ln}'))
    return out


def fmt(v, d, alt=''):
    return f'{v}{"/" + alt if alt else ""}{"?" if d else ""}'


def main():
    tot = dict(places=0, agree3=0, agree12_c3_other=0, settled3=0, unsettled=0, extra2=0, extra3=0)
    words_tot = dict(words=0, rule25=0, rule28=0)
    per = {}
    for t in C2.WORDS:
        a, b, c = C2.first(t), C2.blind(t), third(t)
        p2 = {i: j for i, j in C2.align(a, b) if i is not None and j is not None}
        p3 = {}
        for i, k in C2.align(a, c):
            if i is None: tot['extra3'] += 1; print(f'  {t}: extra group in copy 3, {c[k][0]} ({c[k][3]})')
            elif k is not None: p3[i] = k
        for i, j in C2.align(a, b):
            if i is None: tot['extra2'] += 1
        st = {}      # index -> (status, settled value or None, text)
        for i, (x, dx) in enumerate(a):
            y, dy, ay, wy = b[p2[i]] if i in p2 else ('-', True, '', '-')
            z, dz, az, wz = c[p3[i]] if i in p3 else ('-', True, '', '-')
            desc = f'c1 {fmt(x, dx)}, c2 {fmt(y, dy, ay)}, c3 {fmt(z, dz, az)} ({wz if wz != "-" else wy})'
            if x == y and not dx and not dy:
                if z == x and not dz: st[i] = ('agree3', x, desc)
                else: st[i] = ('agree12', x, desc)           # copy 3 differs or doubts: two of three still agree
            elif not dz and ((z == x and not dx) or (z == y and not dy and y != '-')):
                st[i] = ('settled', z, desc)
            else:
                st[i] = ('unsettled', None, desc)
        n = len(a); cnt = {k: sum(1 for s in st.values() if s[0] == k) for k in ('agree3', 'agree12', 'settled', 'unsettled')}
        tot['places'] += n; tot['agree3'] += cnt['agree3']; tot['agree12_c3_other'] += cnt['agree12']
        tot['settled3'] += cnt['settled']; tot['unsettled'] += cnt['unsettled']
        print(f'== {t}: places {n}; agree3 {cnt["agree3"]}; copies 1-2 agree, copy 3 differs or doubts {cnt["agree12"]}; '
              f'settled 2 of 3 {cnt["settled"]}; unsettled {cnt["unsettled"]}')
        for i in sorted(st):
            s, v, d = st[i]
            if s == 'agree12': print(f'   agree12 (kept)  #{i}: {d}')
            if s == 'settled': print(f'   settled -> {v}  #{i}: {d}')
            if s == 'unsettled': print(f'   UNSETTLED  #{i}: {d}')
        spec_ = [(w.split(':')[0], int(w.split(':')[1])) for w in C2.WORDS[t].split()]
        pos = 0; n25 = n28 = 0
        for g, k in spec_:
            idx = list(range(pos, pos + k)); pos += k
            name = g.lstrip('?!')
            was_sure = g[0] not in '?!'
            sure25 = was_sure and k > 0 and all(i in p2 and a[i][0] == b[p2[i]][0] and not a[i][1] and not b[p2[i]][1]
                                                 for i in idx)
            ok = k > 0 and all(st[i][0] != 'unsettled' for i in idx)
            vals = [st[i][1] for i in idx] if ok else None
            same_as_c1 = ok and vals == [a[i][0] for i in idx]
            if g[0] == '!': sure28 = False
            elif ok and same_as_c1 and was_sure: sure28 = True
            elif ok and (t, name, ' '.join(vals)) in SENSE: sure28 = True
            else: sure28 = False
            n25 += sure25; n28 += sure28
            if sure28 != sure25 or (ok and not same_as_c1) or (not was_sure and ok and g[0] != '!'):
                tag = 'SURE NOW' if sure28 and not sure25 else ('sure' if sure28 else 'hole')
                dv = C2.dec(vals) if vals else '-'
                print(f'   word {name}: {tag}; settled {" ".join(vals) if vals else "(unsettled place)"} -> {dv}'
                      f'{"" if was_sure else " [hole in the first count]"}')
            elif not sure28 and g[0] != '?':
                why = 'supplied, no group' if g[0] == '!' else '; '.join(st[i][2] for i in idx if st[i][0] == 'unsettled')
                print(f'   word {name}: hole; {why}')
        nw = len(spec_)
        per[t] = (nw, n25, n28)
        words_tot['words'] += nw; words_tot['rule25'] += n25; words_tot['rule28'] += n28
        print(f'   words {nw}: two-copy rule (25 Dec) {n25}; two-of-three rule (28 Dec) {n28} ({n28 / nw:.3f})')
    print(f'== total: places {tot["places"]}; agree3 {tot["agree3"]}; copies 1-2 agree undoubted, copy 3 differs or doubts '
          f'{tot["agree12_c3_other"]}; settled 2 of 3 {tot["settled3"]}; unsettled {tot["unsettled"]}; '
          f'extra groups in copy 2 {tot["extra2"]}, in copy 3 {tot["extra3"]}')
    print(f'== words of the five: {words_tot["words"]}; two-copy rule {words_tot["rule25"]}; '
          f'two-of-three rule {words_tot["rule28"]}')


if __name__ == '__main__':
    main()

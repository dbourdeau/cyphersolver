"""Four-way collation of the five telegrams added on 24-25 Dec 2026 (9919-06, 9919-15, 9919-25, 9922-37, 11652-07).

Copy 1: transcription_<id>.txt, made by the agent that then decoded these telegrams and knew the key.
Copy 2: ../blind_copy_2026-12-25/, a blind copy by an AI agent with no repository access, no key, no readings.
Copy 3: ../blind_copy_2026-12-28/, a third blind copy by an AI agent with no repository access, no key and no sight
        of copies 1 and 2.
Copy 4: the files beside this script, a fourth blind copy made on 28 Dec 2026 by an AI agent with no repository
        access, no key and no sight of copies 1 to 3 (300 dpi renders of the same Memorica PDF pages). Not edited;
        the one remark of the copyist that bears on a group is applied below as written (FIX4).

Rule (maintainer decision of 28 Dec 2026, four copies, NOTES.md): a place is settled when at least two copies read it
undoubted and agree, and no other reading has as many undoubted copies; otherwise it stays a hole. A word is sure when
every one of its groups is settled and the key on the settled groups gives the word with no wrong, missing, extra or
unvalued number (as collate3.py: a word that was a hole in the first count becomes sure only if it is listed in SENSE,
decided by the decode printed below; a word supplied with no group stays a hole).

Nothing is settled by a look at the image. Copies 1 and 2 are parsed by ../blind_copy_2026-12-25/collate.py and
copy 3 by ../blind_copy_2026-12-28/collate3.py.

python3 -I collate4.py        per place: agree4 / settled / unsettled, the words and the counts
"""
import collections, importlib.util, pathlib, re

H = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


C2 = _load('collate2', H.parent / 'blind_copy_2026-12-25' / 'collate.py')
C3 = _load('collate3', H.parent / 'blind_copy_2026-12-28' / 'collate3.py')

# The copyist's remark that bears on a group: "a gap after it may hold one lost figure group" (9919-p32-33 L5,
# written "??" with no point); read as one unread group, as copy 3's "?." is.
FIX4 = {('9919-p32-33', '5'): [(' ?? ', ' ?. ')]}

# Words that were holes in the first count, or whose settled groups differ from copy 1, and that the key gives
# exactly on the settled groups (as collate3.py).
SENSE = set(C3.SENSE)


def fourth(t):
    """Groups of copy 4: list of (value, doubted, alternative, where). '?' alone = a figure seen but unread."""
    q = C2.COPIES[t]; out = []
    for l in (H / f'{q}.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'L(\d+):(.*)', l)
        if not m: continue
        ln, b = m.groups()
        for a, z in FIX4.get((q, ln), []): assert a in b, (q, ln, a); b = b.replace(a, z)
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
    tot = collections.Counter()
    words_tot = collections.Counter()
    for t in C2.WORDS:
        a = C2.first(t)
        cs = [[(x, d, '', '') for x, d in a], C2.blind(t), C3.third(t), fourth(t)]
        maps = [{i: i for i in range(len(a))}]
        for k in (1, 2, 3):
            mp = {}
            for i, j in C2.align(a, cs[k]):
                if i is None:
                    tot[f'extra{k + 1}'] += 1; print(f'  {t}: extra group in copy {k + 1}, {cs[k][j][0]} ({cs[k][j][3]})')
                elif j is not None: mp[i] = j
            maps.append(mp)
        st = {}
        for i in range(len(a)):
            reads = []
            for k in range(4):
                if i in maps[k]:
                    v, d, alt, w = cs[k][maps[k][i]][:4]; reads.append((v, d, alt))
                else: reads.append(('-', True, ''))
            und = collections.Counter(v for v, d, _ in reads if not d and not v.startswith('?') and v != '-')
            desc = ', '.join(f'c{k + 1} {fmt(*r)}' for k, r in enumerate(reads))
            where = cs[3][maps[3][i]][3] if i in maps[3] else '-'
            top = und.most_common()
            if len(und) == 1 and top[0][1] == 4: st[i] = ('agree4', top[0][0], desc)
            elif top and top[0][1] >= 2 and (len(top) == 1 or top[1][1] < top[0][1]): st[i] = ('settled', top[0][0], desc)
            else: st[i] = ('unsettled', None, desc)
            st[i] = st[i] + (where, reads)
        cnt = collections.Counter(s[0] for s in st.values())
        n = len(a)
        tot['places'] += n
        for k in ('agree4', 'settled', 'unsettled'): tot[k] += cnt[k]
        print(f'== {t}: places {n}; agree4 {cnt["agree4"]}; settled {cnt["settled"]}; unsettled {cnt["unsettled"]}')
        for i in sorted(st):
            s, v, d, w, _ = st[i]
            if s == 'settled': print(f'   settled -> {v}  #{i}: {d} ({w})')
            if s == 'unsettled': print(f'   UNSETTLED  #{i}: {d} ({w})')
        spec_ = [(x.split(':')[0], int(x.split(':')[1])) for x in C2.WORDS[t].split()]
        pos = 0; n4 = 0
        for g, k in spec_:
            idx = list(range(pos, pos + k)); pos += k
            name = g.lstrip('?!'); was_sure = g[0] not in '?!'
            ok = k > 0 and all(st[i][0] != 'unsettled' for i in idx)
            vals = [st[i][1] for i in idx] if ok else None
            same_as_c1 = ok and vals == [a[i][0] for i in idx]
            if g[0] == '!': sure = False
            elif ok and same_as_c1 and was_sure: sure = True
            elif ok and (t, name, ' '.join(vals)) in SENSE: sure = True
            else: sure = False
            n4 += sure
            if ok and (not same_as_c1 or not was_sure) and g[0] != '!':
                print(f'   word {name}: {"sure" if sure else "hole"}; settled {" ".join(vals)} -> {C2.dec(vals)}'
                      f'{"" if was_sure else " [hole in the first count]"}')
            elif not sure:
                why = ('supplied, no group' if g[0] == '!' else
                       '; '.join(st[i][2] for i in idx if st[i][0] == 'unsettled'))
                print(f'   word {name}: hole; {why}')
        nw = len(spec_)
        words_tot['words'] += nw; words_tot['sure'] += n4
        print(f'   words {nw}: four-copy rule {n4} ({n4 / nw:.3f})')
    print(f'== total: places {tot["places"]}; agree4 {tot["agree4"]}; settled {tot["settled"]}; '
          f'unsettled {tot["unsettled"]}; extra groups in copy 2 {tot["extra2"]}, copy 3 {tot["extra3"]}, '
          f'copy 4 {tot["extra4"]}')
    print(f'== words of the five: {words_tot["words"]}; four-copy rule {words_tot["sure"]}')


if __name__ == '__main__':
    main()

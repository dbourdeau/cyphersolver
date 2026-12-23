"""Build key.tsv, transcription_*.txt, decryption_*.txt and reading_*.txt for sperling1677 from Viktor Kvant's
files in contributor_kvant/ (keys JSON, adjudicated transcription sperling2_bare_D.tsv, word-per-row readings).
Run from the repository root: python targets/sperling1677/build_texts.py

The reading files keep his words and marks, converted to the repository convention: a supplied letter {+x} becomes
[x] (a hole), a probable word stays [?word] (a hole), clear text of the letter is given as ⟨...⟩ (not counted).
Code 170 is written with the key's value (Eders Kongl. Maj:t) also where the sense wants the genitive; the key's u
for u, v and w is written as the word is spelled (w), which docs/_replay.py treats as declared polyphony.
"""
import json, re, pathlib

H = pathlib.Path(__file__).resolve().parent
C = H / 'contributor_kvant'
R = C / 'r29_2026-12-09'
DOCS = {'5665': ('00007L', '00006R', '00006R_margin'), '5666': ('00349R',), '5704': ('00361R',)}
LABEL = {'5665': 'Malmö, 15 Aug 1677 (R0003390 00007L, 00006R and its margin)',
         '5666': 'Malmö, 8 June 1678 (R0003390 00349R; the doublet 00351R carries the same groups)',
         '5704': 'Malmö, 22 June 1678 (R0003390 00361R, doublet, and 00362L, its second page: 00362L transcribed for '
                 'issue #2518 by Brice Dudout\'s AI agents and read again from the image here, 17 Dec 2026)'}
# 00362L (folio 109, signed and dated Malmö 22 June 1678): the five-line number passage of the letter's second page, which
# Kvant's files do not cover (issue #2518). Groups as transcribed for #2518 and re-read from the full-size image here.
EXTRA_LINES = {'5704': [
    ('00362L L01', '[PLAIN: ... at] 28 62 33 98 64'),
    ('00362L L02', '35 97 67 71 31 42 34 66 101 63 27 105 76 36 114 103 37 51 30'),
    ('00362L L03', '85 49 110 48 45 100 65 99 170 37 80 126 89 123 58 54 60 29 115'),
    ('00362L L04', '131 75 27 71 31 104 36 85 45 73 113 54 46 80 81 206 51 [PLAIN: och hålla-]'),
    ('00362L L05', '[PLAIN: db (unread)] 118 87 48 98 27 36 42 94 125 108 45 101 110 54'),
]}
# its words, in Kvant's notation ({+x} = a letter the key does not give); 206 is a null of the key
EXTRA_WORDS = {'5704': [
    ('de', '28 62'), ('til', '33 98 64'), ('äfventyrs', '35 97 67 71 31 42 34 66 101'), ('hafwa', '63 27 105 76 36'),
    ('fådt', '114 103 37 51'), ('kunskap', '30 85 49 110 48 45 100'), ('om', '65 99'), ('Eders Kongl. Maj:t', '170'),
    ('desein', '37 80 126 89 123 58'), ('at', '54 60'), ('giöra', '29 115 131 75 27'), ('en', '71 31'),
    ('cavalcade', '104 36 85 45 73 113 54 46 80'), ('h{+i}t', '81 206 51'), ('sökia', '118 87 48 98 27'),
    ('at', '36 42'), ('uppassa', '94 125 108 45 101 110 54'),
]}


def key():
    k = json.load(open(C / 'malmo_all4_keys.json', encoding='utf8'))
    rows = []
    for c, v in sorted(k['system2a_sperling_letters'].items(), key=lambda x: int(x[0])):
        rows.append((int(c), v, 'letter', 'sure'))
    for c, d in k['system2a_sperling_nom'].items():
        conf = d['conf']
        if c == '195':
            conf = 'sure'   # round 37 (10 Dec 2026): glossed Landskrona twice by the chancery on R0003390 00316R (14 May 1678)
        val = d['val']
        if c == '198':
            val, conf = 'Konungen i Dannemark', 'sure'   # 22 Dec 2026: glossed "Ko. i Dan." on R0003390 00037, clear copy 00010
        rows.append((int(c), val, 'word', conf))
    letters = {r[0] for r in rows}
    for a, b in ((10, 26), (133, 169), (200, 305)):
        for c in range(a, b + 1):
            if c not in letters:
                rows.append((c, '', 'null', 'sure'))
    rows.sort()
    out = ['# Göran Sperling, Malmö, System 2A (Aug 1677 - June 1678): key rebuilt by Viktor Kvant from the chancery glosses of '
           'R0003390 00028R and 00354L (issue #1567, Zenodo 10.5281/zenodo.25002800). A written I also stands for och.',
           '# code\tvalue\tkind\tconfidence (contributor\'s grade)']
    out += [f'{c}\t{v}\t{kind}\t{conf}' for c, v, kind, conf in rows]
    out.append('I\toch\tword\tsure')
    (H / 'key.tsv').write_text('\n'.join(out) + '\n', encoding='utf8')
    K = {str(c): (None if kind == 'null' else v) for c, v, kind, conf in rows}
    K['I'] = 'och'
    return K


def lines(doc):
    out = []
    for l in open(R / 'sperling2_bare_D.tsv', encoding='utf8'):
        p = l.rstrip('\n').split('\t')
        if p[0] == doc and p[1] in DOCS[doc]:
            body = p[3]
            if doc == '5704' and p[1] == '00361R' and p[2] == '8':
                body = body.replace('123 78 78 45', '123 78 [STRUCK: 78] 45')   # second 78 struck through by the writer
            out.append((f'{p[1]} L{int(p[2]):02d}', body))
    return out + EXTRA_LINES.get(doc, [])


TOK = re.compile(r'(\[[A-Z]+:[^\]]*\])')


def tokens(body):
    for part in TOK.split(body):
        if not part:
            continue
        if part.startswith('['):
            yield ('meta', part)
        else:
            for t in part.split():
                yield ('tok', t)


def main():
    K = key()
    for doc in DOCS:
        L = lines(doc)
        tr = [f'# Catalogue {doc}, {LABEL[doc]}. Transcription by Viktor Kvant (two blind AI readers, adjudicated; '
              'sperling2_bare_D.tsv of his PR #1610), checked against the images here (round 31). Clear text of the '
              'letter as [PLAIN: ...]; I = och written as a letter; M, E, H stray clear letters; [STRUCK: n] a group the '
              'writer struck through; [SYM: ...] a sign; [CUT: n] groups lost at the paper edge.']
        de = [f'# Catalogue {doc}. Unedited output of key.tsv applied to the transcription, sign by sign (made here): '
              'letters lower case, nulls ·, word codes [value], unknown groups <n>, clear passages ⟨clear⟩, stray letters {X}. Nothing corrected.']
        for lab, body in L:
            tr.append(f'{lab}\t{body}')
            s = []
            for kind, t in tokens(body):
                if kind == 'meta':
                    s.append(' ⟨clear⟩ ' if t.startswith('[PLAIN') else '')
                elif t in ('M', 'E', 'H'):
                    s.append('{%s}' % t)
                elif t in K:
                    v = K[t]
                    s.append('·' if v is None else (v if len(v) == 1 else f' [{v}] '))
                else:
                    s.append(f'<{t}>')
            de.append(f'{lab}\t' + ''.join(s).strip())
        (H / f'transcription_{doc}.txt').write_text('\n'.join(tr) + '\n', encoding='utf8')
        (H / f'decryption_{doc}.txt').write_text('\n'.join(de) + '\n', encoding='utf8')
        # reading: walk the transcription, emit each reading word once its groups are used up, clear text as ⟨⟩
        rf = R / f'reading_{doc}.tsv'
        rows = [l.rstrip('\n').split('\t') for l in open(rf, encoding='utf8')][1:]
        words = [(r[3], r[4].split()) for r in rows] + [(w, g.split()) for w, g in EXTRA_WORDS.get(doc, [])]
        wi, used, out = 0, 0, []
        for lab, body in L:
            for kind, t in tokens(body):
                if kind == 'meta':
                    if t.startswith('[PLAIN:'):
                        out.append('⟨' + t[7:-1].strip() + '⟩')
                        continue
                    if not t.startswith('[STRUCK:'):
                        continue
                    t = t[8:-1].strip()                    # the reading lists the struck group among the word's groups
                g = words[wi][1]
                assert g[used] == t, (doc, lab, t, words[wi])
                used += 1
                if used == len(g):
                    w = words[wi][0]
                    w = re.sub(r'\{\+([^}]*)\}', r'[\1]', w)
                    w = w.replace('Maj:tz', 'Maj:t')
                    if w == '[?Landskrona]' and g == ['195']:
                        w = 'Landskrona'           # round 37: 195 glossed Landskrona twice on 00316R (14 May 1678)
                    if w == '[?Christianstad]' and g[0] == '198':
                        w = 'Konungen i Dannemark'   # 22 Dec 2026: gloss on 00037 and clear copy 00010
                    # forde[r]liga[s]t: one r left out, 100 (blotted) written for s; one word, counted as one hole
                    if doc == '5665' and w == 'winna' and len(g) == 10:
                        w = 'winne winna'          # the writer repeated (uinne uinna); his file gives one word for both
                    out.append(w)
                    wi, used = wi + 1, 0
        assert wi == len(words), (doc, wi, len(words))
        txt = ' '.join(out)
        hdr = ('<!-- measure: clear_markup=⟨⟩ -->\n'
               f'# Reading of catalogue {doc}, from Viktor Kvant\'s word-per-row reading (reading_{doc}.tsv, PR #1610), marks converted here.\n'
               '# ⟨...⟩ = clear text of the letter (not counted); [?word] = probable word or code read from context (a hole); '
               '[x] inside a word = letter supplied, the key gives another (a hole).\n'
               '# Spelling as the key gives it, with u written u, v or w as the word is spelled; code 170 written Eders Kongl. Maj:t throughout.\n\n')
        (H / f'reading_{doc}.txt').write_text(hdr + txt + '\n', encoding='utf8')


if __name__ == '__main__':
    main()

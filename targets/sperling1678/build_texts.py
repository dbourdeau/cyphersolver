"""Build key.tsv, transcription_*.txt, decryption_*.txt and reading_*.txt for sperling1678 from Viktor Kvant's
files in contributor_kvant/ (malmo_all4_keys.json, the CT lines of sys2b_sperling_jul1678.md, the word-per-row
readings of r29_2026-12-09/). Run from the repository root: python targets/sperling1678/build_texts.py

The reading files keep his words and marks, converted to the repository convention: a supplied letter {+x} becomes
[x] (a hole), an unidentified code [189] becomes [?189] (a hole), clear text of the letter is given as ⟨...⟩ (not
counted). His conser{+v}era is written cons[erv]era: the cipher gives c-o-n-s-e-r-a, so three
letters are wanting (marked where the replay aligns them). The figure 2000 stands in the cipher as a plain number and is kept as written.
"""
import json, re, pathlib

H = pathlib.Path(__file__).resolve().parent
C = H / 'contributor_kvant'
R = C / 'r29_2026-12-09'
DOCS = {'5519': '00008L', '5517': '00013R', '5518': '00016L'}
LABEL = {'5519': 'Malmö, 4 July 1678 (R0003391 00008L, the copy headed "Copia")',
         '5517': 'Malmö, 11 July 1678 (R0003391 00013R)',
         '5518': 'Malmö, 13 July 1678 (R0003391 00016L, doublet)'}

# 26 Dec 2026, issue #4268 (JeetuSK0808): his key has 27 = t and 121 = c. The chancery's words (Christianstadh, knapt) and Bonde's
# table (40 = st, 132 = p) give st and p.
CORRECTED = {'27': 'st', '121': 'p'}


def key():
    k = json.load(open(C / 'malmo_all4_keys.json', encoding='utf8'))['system2b_sperling_bonde']
    k.update(CORRECTED)
    rows = sorted((int(c), v) for c, v in k.items())
    out = ['# Göran Sperling, Malmö, System 2B (July 1678): key by Viktor Kvant (issue #1568, Zenodo 10.5281/zenodo.25002800), '
           "Carl Bonde's Paris number table of 1674-1676 with its numbers lowered by 11-13; one number a letter, a few doubled letters.",
           '# Codes 189 and 207 (catalogue 5518) are not in the key. The figure 2000 is a plain number in the cipher.',
           '# 27 = st (was t) and 121 = p (was c): corrected 26 Dec 2026 after issue #4268 (JeetuSK0808).',
           '# code\tvalue\tkind\tconfidence']
    out += [f'{c}\t{v}\t{"letter" if len(v) == 1 else "group"}\tsure' for c, v in rows]
    (H / 'key.tsv').write_text('\n'.join(out) + '\n', encoding='utf8')
    return {str(c): v for c, v in rows}


def lines(doc):
    out = []
    for l in open(C / 'sys2b_sperling_jul1678.md', encoding='utf8'):
        m = re.match(r'^(\d{5}[LR]) (L\d\d) \| CT: `(.*)`\s*$', l)
        if m and m.group(1) == DOCS[doc]:
            out.append((f'{m.group(1)} {m.group(2)}', m.group(3)))
    return out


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
        assert L, doc
        tr = [f'# Catalogue {doc}, {LABEL[doc]}. Transcription by Viktor Kvant (two AI readers, adjudicated; '
              'sys2b_sperling_jul1678.md of issue #1568), every cipher line compared with the image here (round 31). '
              'Clear text of the letter as [PLAIN: ...] ("..." where his file shortens it).']
        de = [f'# Catalogue {doc}. Unedited output of key.tsv applied to the transcription (made here): '
              'letters lower case, groups not in the key <n>, clear passages ⟨clear⟩. Nothing corrected.']
        for lab, body in L:
            tr.append(f'{lab}\t{body}')
            s = []
            for kind, t in tokens(body):
                if kind == 'meta':
                    s.append(' ⟨clear⟩ ')
                elif t in K:
                    s.append(K[t])
                else:
                    s.append(f'<{t}>')
            de.append(f'{lab}\t' + ''.join(s).strip())
        (H / f'transcription_{doc}.txt').write_text('\n'.join(tr) + '\n', encoding='utf8')
        (H / f'decryption_{doc}.txt').write_text('\n'.join(de) + '\n', encoding='utf8')
        rows = [l.rstrip('\n').split('\t') for l in open(R / f'reading_{doc}.tsv', encoding='utf8')][1:]
        words = [(r[3], r[4].split()) for r in rows]
        wi, used, out = 0, 0, []
        for lab, body in L:
            for kind, t in tokens(body):
                if kind == 'meta':
                    out.append('⟨' + t[7:-1].strip() + '⟩')
                    continue
                g = words[wi][1]
                assert g[used] == t, (doc, lab, t, words[wi])
                used += 1
                if used == len(g):
                    w = words[wi][0]
                    w = re.sub(r'\{\+([^}]*)\}', r'[\1]', w)
                    w = re.sub(r'^\[(\d+)\]$', r'[?\1]', w)
                    w = w.replace('conser[v]era', 'cons[erv]era')   # the cipher gives consera: three letters wanting
                    w = w.replace('aletädes', 'alestädes')   # 27 = st (CORRECTED)
                    out.append(w)
                    wi, used = wi + 1, 0
        assert wi == len(words), (doc, wi, len(words))
        txt = ' '.join(out)
        hdr = ('<!-- measure: clear_markup=⟨⟩ -->\n'
               f"# Reading of catalogue {doc}, from Viktor Kvant's word-per-row reading (reading_{doc}.tsv, PR #1610), marks converted here.\n"
               '# ⟨...⟩ = clear text of the letter (not counted); [?189] = a code with no known value (a hole); '
               '[x] inside a word = a letter the cipher does not give (a hole).\n\n')
        (H / f'reading_{doc}.txt').write_text(hdr + txt + '\n', encoding='utf8')


if __name__ == '__main__':
    main()

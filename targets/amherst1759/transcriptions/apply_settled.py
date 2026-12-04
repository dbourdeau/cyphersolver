"""Fill the '?' signs of the frozen consensus (verification/consensus_<page>.txt), in order, with the settler's
readings (transcriptions/SETTLED.tsv, D1-D18), except D6 and D7, where a blind reader's reading that the decode
supports replaces the settler's "probable" one (transcriptions/DECODE_CHANGES.tsv), and then the second
settlement E1-E29 (transcriptions/SETTLED2.tsv); '' removes the sign (D5 is an abbreviation mark, D13 and D18 a dot),
and restores the last line of page 458 (see the comment below).
Writes transcriptions/settled_<page>.txt, and one file per letter at the top of the folder:
transcription_prideaux_1759-06-08.txt (pages 409-410) and transcription_amherst_1759-06-29.txt (pages 457-458).  Run: python -I targets/amherst1759/transcriptions/apply_settled.py"""
from pathlib import Path
T = Path(__file__).resolve().parent.parent
fill = {'p0409': ['q'], 'p0410': ['r'],
        'p0457': ['g', 'g', '', '&', 'g', 'r', 'g', 'g', 'g'],  # D6 and D7 changed by the decode: DECODE_CHANGES.tsv
        'p0458': ['u', '', 't', 'i', 'q', 'q', 'e', '']}
for pg, vals in fill.items():
    it = iter(vals); out = []
    for line in (T / 'verification' / f'consensus_{pg}.txt').read_text().splitlines():
        toks = []
        for t in line.split():
            if t == '?':
                v = next(it)
                if v: toks.append(v)
            else: toks.append(t)
        out.append(' '.join(toks))
    assert next(it, None) is None
    # second settlement (transcriptions/SETTLED2.tsv): the 29 signs a blind reader marked doubtful or with a second
    # choice (DOUBTS_SECOND.tsv), settled blind on the image; two differ from the first reading: E18 and E29
    for (page, line_no, sign_no), v in {('p0457', 14, 20): 'g', ('p0458', 8, 23): '&'}.items():
        if page != pg: continue
        toks = out[line_no - 1].split(); k = 0
        for i, t in enumerate(toks):
            if t == '/': continue
            k += 1
            if k == sign_no: toks[i] = v; break
        out[line_no - 1] = ' '.join(toks)
    if pg == 'p0458':
        # make_consensus.py put the last sign 'f' on a 12th line after reader B's extra 'i' (D18) and left an empty
        # group; restore the copyist's last line as both readers have it: 'q b p d / u / f'
        assert out[-1] == 'f' and out[-2].endswith('q b p d / / u')
        out = out[:-2] + [out[-2][:-len('q b p d / / u')] + 'q b p d / u / f']
    with open(T / 'transcriptions' / f'settled_{pg}.txt', 'w', newline='\n') as f:
        f.write('\n'.join(out) + '\n')

for name, pages, head in (('transcription_prideaux_1759-06-08.txt', ('p0409', 'p0410'),
                           'Prideaux to Amherst, 8 June 1759, TNA WO 34/46B pp. 253-254, LAC reel C-12845 images 409-410'),
                          ('transcription_amherst_1759-06-29.txt', ('p0457', 'p0458'),
                           'Amherst to [Prideaux], 29 June 1759, TNA WO 34/46B pp. 309-310, LAC reel C-12845 images 457-458')):
    out = [f'# {head}. Settled transcription (two blind AI readings, 18 differences settled on the image); one line per line of the copy; " / " = gap between word groups.']
    for pg in pages:
        out.append(f'# image {int(pg[1:])}')
        out += (T / 'transcriptions' / f'settled_{pg}.txt').read_text().splitlines()
    with open(T / name, 'w', newline='\n') as f:
        f.write('\n'.join(out) + '\n')

if __name__ == '__main__' and '--counts' in __import__('sys').argv:
    import re, difflib
    def toks(path):
        out = []
        for line in path.read_text().splitlines():
            line = re.sub(r'\[[^\]]*\]', ' ', line)
            out += [t.rstrip('?').split('|')[0].lower() for t in line.split() if t != '/']
        return out
    for pages in (('p0409', 'p0410'), ('p0457', 'p0458')):
        agree = na = nb = 0
        for pg in pages:
            a = toks(T / 'transcriptions' / 'blind_A' / f'{pg}.txt'); b = toks(T / 'transcriptions' / 'blind_B' / f'{pg}.txt')
            agree += sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
            na += len(a); nb += len(b)
        print(f'{"+".join(pages)}: readers agree on {agree} signs; reader A {na}, reader B {nb} (first choices)')

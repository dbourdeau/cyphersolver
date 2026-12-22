"""papers_letters.py: join the settled clear text of the eight papers with the marked cipher words (Claude Opus 5.6, 21 Dec 2026).

python3 scripts/papers_letters.py          (from the target folder, after scripts/papers_count.py)

Inputs: transcriptions/papers_clear/settled/<page>.tsv (clear text; two readings collated and settled under
transcriptions/papers_clear/RULE_PAPERS.md; every run of cipher numbers is '#') and READING_papers_words.md (the cipher words
as counted, with their marks). The n-th run of a page goes into the n-th '#' of that page; the script stops if the two numbers differ.
Writes letters/<paper>.md (French: clear text plain, cipher in ⟦ ⟧). Changes no count.
"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent
FOL = {'0081Lb': '0081L, right column', '0081Rb': '0081R, right column'}
L = [
 ('N1', 'Kirchmann ("131") to Manteuffel, The Hague, 3 January 1717 (N1)', '0059R 0060L 0060R 0061L 0061R 0062L 0062R',
  'A copy; the whole letter. It replaces `N1_LETTER.md` (earlier on 21 Dec 2026), which had more holes and some words since corrected.'),
 ('G5b', 'Manteuffel, Pro memoria for Loss, points 3 to 5, January 1717 (G5b)', '0081Lb 0081Rb',
  'The points before it are in the reading of G5 (0080L-R). The sheet has a clear column of the time beside this one.'),
 ('L8_L67', 'Manteuffel to Flemming, Berlin, 8 January 1717 (L8 and L67: one letter)',
  '0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L 0088R 0089L 0089R 0090L 0091R 0092L 0092R 0094L 0094R 0095L 0095R 0096L 0096R 0097L',
  'The whole letter, from the date to the signature. The catchword V.E. at the foot of 0087L is taken up on 0088R.'),
 ('G2b_P41', 'Manteuffel to Kirchmann ("131"), 5 January 1717, second and last part (G2b and P41)', '0053L 0056R 0058L',
  'The first part (0052R) is paper G2.'),
 ('L68', 'Manteuffel to Kirchmann, mid-January 1717, last part (L68, with 0069L-R)', '0068R 0069L 0069R',
  'The first part of the letter is paper G4.'),
 ('L110', 'Two letters of an unnamed informant at Berlin to Manteuffel, copies sent to Flemming on 8 January 1717 (L110)',
  '0109R 0110L 0110R', 'Manteuffel says in his P.S. 2 of 8 January (paper C5, 0107R) that he sends the copy of two notes ("billets") of this person.'),
 ('C5', 'Manteuffel to Flemming: letter of 5 January 1717 (0044R-0045L) and P.S. 2 of 8 January 1717 (0107R-0108L) (C5)',
  '0044R 0045L 0107R 0108L', 'Two covering letters.')]

# notes of the chancery at the foot of a page, not part of the text (page, line numbers in the settled file)
FOOT = {'0109R': ('28', '29'), '0044R': ('15', '16'), '0107R': ('17', '18'), '0060L': ('34',), '0094L': ('0',)}   # 0094L 'Ille': the catchword at the foot, filed as line 0 (independent check 5, 22 Dec 2026)
# N1: runs that follow the one before without clear text between; one place in the clear text holds both
JOIN = {('0060R', '24'), ('0061R', '5'), ('0062R', '11')}

def rows(p):
    for l in open(p, encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        if c[0] != 'page': yield {'line': c[1], 'text': c[2]}

def runs():
    d = {}
    for l in open(H / 'READING_papers_words.md', encoding='utf-8'):
        m = re.match(r'^\| (0\d{3}[LR]) \| (\w+) \| (.*) \|$', l.rstrip('\n'))
        if m: d.setdefault(m.group(1), []).append((m.group(2), m.group(3)))
    return d

def page(pg, R):
    j = []
    for r, t in R: j = j[:-1] + [j[-1] + ' ' + t] if (pg, r) in JOIN else j + [t]
    R = j; out, n, prev = [], 0, False
    head, foot = [], []
    for r in rows(H / 'transcriptions' / ('n1_clear' if pg in L[0][2] else 'papers_clear') / 'settled' / f'{pg}.tsv'):
        t = r['text'].replace('# NB. #', '#')
        if r['line'] in FOOT.get(pg, ()):
            if '#' not in t: foot.append(t)   # a catchword in cipher is left out
            continue
        if r['line'] == '0' and '#' not in t: head.append(t); continue
        for w in re.sub(r'#(?=[^\s#])', '# ', t).split():
            if w == '#':
                if not prev:
                    if n >= len(R): sys.exit(f'{pg}: more # than runs')
                    out.append('⟦' + R[n] + '⟧'); n += 1
                prev = True
            else: out.append(w); prev = False
        if out and re.search(r'\w[_=]$', out[-1]): out[-1] = out[-1][:-1] + '\u0000'
    if n != len(R): sys.exit(f'{pg}: {n} places for {len(R)} runs')
    x = re.sub(r'⟧ (?=[,;.:] )', '⟧', ' '.join(out).replace('\u0000 ', '').replace('\u0000', '-'))
    return head, x + (f' (at the foot: {" ".join(foot)})' if foot else '')

def main():
    A = runs(); (H / 'letters').mkdir(exist_ok=True)
    for name, title, pages, note in L:
        o = [f'# {title}: French text', '', 'HStA Dresden, 10026 Geheimes Kabinett, Loc. 00695/05. ' + note, '',
             'Clear text: two readings, collated and settled on the frames under a time-stamped rule (`transcriptions/' + ('n1_clear' if name == 'N1' else 'papers_clear') + '/`).',
             'Cipher: the words as counted in `READING_papers_words.md` (key DECODE R5075), in ⟦ ⟧. Marks: `[word]` or `[?]` a hole;',
             '`wo{+r}d` one digit off; `wordᵈ`, `wordᵐ`, `wordᵍ` not given by the key but by a plain text of the time (the chancery\'s',
             'decipherment or the clear column; 0054R-0055R and 0066L-0067R; a gloss between the lines); `<Name>` a name code; `x-` / `-x` a',
             'word cut by the end of a run. Spelling as written; line ends not kept. Written by `scripts/papers_letters.py`; no person has',
             f'checked it. English: `{name}_en.md`.', '']
        for pg in pages.split():
            h, t = page(pg, A.get(pg[:5], []))
            o += [f'**{FOL.get(pg, pg)}**' + (f' ({"; ".join(h)})' if h else ''), '', t, '']
        (H / 'letters' / f'{name}.md').write_text('\n'.join(o), encoding='utf-8')
    print('letters written:', len(L))

if __name__ == '__main__': main()

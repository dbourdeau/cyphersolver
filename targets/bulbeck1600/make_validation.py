"""validation.tsv for docs/_validate.py: one cipher sign per line with the letter(s) the key gives it; signs of unread words are '?'."""
import build_texts, pages
K = build_texts.key()
out = ['# model: de-1500s', '# source: pages.py and key.tsv (build_texts.py); signs of words read as holes are ?', '# note: the 4-shape of the one unread word on f. 115r L5 is left unread']
for doc, title, lines in pages.DOCS:
    for lab, line in lines:
        for t in build_texts.parse(line):
            if t[0] != 'c': continue
            _, word, signs, reading = t
            hole = '[..]' in reading or '[?' in reading
            for u in build_texts.units(signs):
                if u in ':.,': continue
                v = K.get(u, '?')
                out.append(f'{u}\t{"?" if hole or v == "?" else v}')
open('validation.tsv', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out) - 3, 'signs')

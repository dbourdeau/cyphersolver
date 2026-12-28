"""Read each line of the note from right to left and compare its consonants with the opening of the book."""
from pathlib import Path
D=Path(__file__).resolve().parent
rows=[l.split() for l in open(D/'transcription.txt',encoding='utf8') if l.strip() and l[0]!='#']
note=[c for r in rows for c in reversed(r)]
book=[c for l in open(D/'opening.txt',encoding='utf8') if l[0]!='#' for c in l if '\u1200'<=c<='\u1357']
base=lambda c:chr(ord(c)&~7)
clear=[len(c)==1 for c in note];note=[c.strip('[]') for c in note]
if __name__=='__main__':
    for r in rows: print(''.join(c.strip('[]') for c in reversed(r)))
    ok=[base(a)==base(b) for a,b in zip(note,book)]
    print('signs in the note:',len(note),'| signs in the opening:',len(book))
    print('same consonant at the same place:',sum(ok),'of',len(note))
    print('of the signs that are clear:',sum(o for o,c in zip(ok,clear) if c),'of',sum(clear))
    print('same sign, vowel included:',sum(a==b for a,b in zip(note,book)))

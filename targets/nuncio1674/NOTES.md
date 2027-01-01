# nuncio1674: the papal nuncio in Lisbon to the Sacred Congregation, 1 October 1674

Status: read. 262 of 266 enciphered words read (98.5%): image 3, 77 of 77; image 4, 105 of 108; image 5, 80 of 81.
Method: key recovered based on plaintext from external sources (the clear copy of the same letter, in the same file).
Found in the Torre do Tombo sweep of 30 Dec 2026 (Conselho Geral do Santo Ofício); new to the repository (issues,
catalogue, leads, research and sweep records searched for the reference and the DigitArq id, 30 Dec 2026).

Torre do Tombo, Tribunal do Santo Ofício, Conselho Geral, PT/TT/TSO-CG/027/0007/002575,
[DigitArq](https://digitarq.arquivos.pt/documentDetails/1cf541b8c9004563a4378a54fb871ddc): images 1-2 (f. 40) are a
clear copy, "Copia de hũa carta escrita em cifra pelo Nuncio á Sagrada Congregação em o 1º de Outubro de 1674", with
the formerly enciphered words underlined; images 3-5 (ff. 1r-2r) are the cipher copy, letter groups with clear words
between them. The scans are linked, not copied.

[Transcription](transcription.txt) · [alignment with the clear copy](alignment.tsv) · [key](key.tsv) ·
[values](decryption.txt) · [Portuguese](reading.md) · [English](translation.md) · [check](verify.py) ·
[key replay](replay.py)

## What it says
Written two days before Clement X suspended the Portuguese Inquisition (3 October 1674), while the New Christians'
appeal was before Rome. The Prince Regent's confessor came back to the nuncio with a plan: let the Pope, or the Prince,
fill the empty seats of the Inquisition's General Council; retire an old member to make room and put in the Dominican
Frei Domingos de Santo Tomás; and have Rome threaten excommunication for anyone who appealed for the New Christians or
spoke against the men chosen. The nuncio told him to keep quiet, that Rome would act with justice, and asked him to
pass on everything he heard from the Prince. On f. 2r the confessor answers that the Prince can say no more
and will enforce whatever Rome decides; the nuncio asks to hear it from the Prince himself, but at the next audience (the
22nd) the Prince says not a word, with the Secretary of State in the room. The clear copy calls the confessor only "P.e Fr."; the cipher copy spells
him out three times as *padre Fernandes*: Manuel Fernandes SJ, confessor of the Prince Regent Pedro.

## The cipher
One alphabet, letters for letters (key.tsv). e has four signs (p, y, j, q); f and v share s, u and v share b; c also
stands for ç. One sign, shaped like a letter n, is *que* alone and q inside a word (quasi, quieto, porque). The n of the
plain text is a g-like sign; g has its own sign, a loop with a long tail. Capital R and A have their own signs (Roma,
Alteza). Words are kept apart; many words are left in clear. The writer's c, e and t look much alike, which caused most
of my first misreadings.

## Test
`python verify.py`: 248 of the 265 aligned rows give the clear-copy word exactly with key.tsv (the others are short
forms, the cipher copy's own spellings and the four holes); 300 keys with the plain letters shuffled give 17.0 on average
and 47 at most. `python docs/_replay.py nuncio1674`: the key reproduces the bold words of reading.md, 259 of 266 exact,
7 marked, none unmarked. docs/_validate.py: pass (1112 tokens, reading -2.152 per letter, random keys -5.728, z 6.6).
Nine check sheets (42 doubtful signs, each shown enlarged next to known signs of the same hand) were answered by
William L. L. Williams V on 30-31 Dec 2026; his answers are recorded sign by sign below.

## Transcription doubts
Settled by William L. L. Williams V on nine check sheets (30-31 Dec 2026), each sign enlarged next to known signs of the
same hand; "sheet" gives the number.
- n-sign against g-sign - read: two signs, g (n) and G (g); checked: image (sheet 1), decode; G confirmed in lugares, Domingos (sheets 3, 5)
- `thejmt` Alteza, 5th sign - read: m (= z); checked: image (sheet 1), decode; also Inquizidores (sheet 5), ocazião
- `dgmbdadutf` Inquisição line 6, 2nd sign - read: g (n-sign), not y; checked: image (sheet 2), decode
- `iyhf` pelo 2nd, `pauoybpo` escrever 5th, `ufgayhrf` conselho 5th (both lines), `ufgsyaafo` confessor 5th - read: y (e-sign); checked: image (sheets 3-7), decode
- `zyc` bem, last sign - read: c (the c-shaped m); checked: image (sheet 3), decode
- `nbtad` quasi 1st, `dgnbdadutf` Inquisição line 12 (second) 3rd - read: n (q-sign); checked: image (sheet 4), decode
- `epgutf` tenção 5th - read: t; checked: image (sheet 5), decode
- `futmdtf` ocazião 2nd and 6th - read: u (c) and t (a); checked: image (sheets 6, 7), decode
- `eoya` tres - read: 2nd o (r-sign), 3rd y (e-sign); checked: image (sheet 6), decode
- `ufgayhrf` conselho line 6, 7th - read: r (h-sign); checked: image (sheet 6), decode; line 8 has two signs after the l (sheet 6)
- `dgnbdmdxfoqa` Inquisidores - read: 12 signs, 10th o (r-sign), 11th q (e-sign); checked: image (sheet 6), decode
- `dbzdhtutf` jubilação, f. 1v - read: split over two lines (dbzdht- / utf); checked: image, decode; my first reading dbzahbutf was wrong
- `cta` mas, `jot` era, f. 1v lines 12-13 - read: cta, jot; checked: image, decode; my first ctaq took in the next word
- `dgnbdadutf` Inquisição line 12 (first), 3rd sign - read: n (q-sign); checked: image (full-size scan, 31 Dec), decode; sheet 7 could not tell it on the smaller crop
- `xqeqocdgtaaq` determinasse (f. 2r line 2), 6th sign - read: c (the c-shaped m); checked: image (sheet 8), decode; my first pass missed the sign
- `sdufb` ficou (f. 2r line 6) - read: 5 signs, 4th f (= o); checked: image (sheet 8), decode
- `r?bdt` havia (f. 2r line 1), 2nd sign - read: ?; checked: image (sheet 8: neither t nor e), decode; left as a hole
- "a q" after "certeza que" (f. 2r line 5) - read: clear, not cipher; checked: image (full-size scan, 31 Dec, as review #5565 says), decode
- `plihduto` explicar (f. 2r line 1), 2nd sign - read: l, a sign seen only here, = x; checked: image, decode

- g-sign against n-sign in `atGotxt` Sagrada, `ufcdGf` comigo, `Gfbqogt` governa, `ifoebGth` Portugal - read: G; checked: image (sheet 9), decode
- `ufgGoqGtutf` congregação, signs 3, 4, 7 - read: g (n), G, G; 11 signs, not 9 as first copied; checked: image (sheet 9), decode
- `qhqgqaaq` elegesse, 4th sign - read: g?; checked: image (sheet 9: could not be told), decode; left as a hole

## Review of 31 December 2026 (#5565)
The three pages were fetched again at full size (1,346 px, the server's size; 3 requests) and every line was checked
against the groups of the first copy. Changes, all on the scan:
- added: `xfa` dos (f. 1r l. 4), `f` o before provelos (l. 7), `q` e before quasi (l. 9), `t utzqut xt` a cabeça da (l. 12).
- clear, not cipher: "q" (f. 1r l. 5), "se poderia" (l. 8, first copied as `aqifxqodt`), "o Inq.or" (l. 12, first copied
  as `f dgmqo`), "a q" (f. 2r l. 5). f. 1r line 10 has no cipher group (the `gfa?` of the first copy is not there).
- regrouped: `atgedxt` + `xy` (l. 6-7) is one word, santida|de; `aqeqzof` Setembro, written short (the key gives setebro).
- read again: `fb` ou (f. 1v l. 15), `plubcbgrtf` excumunhão (l. 17), `atgef` Santo (l. 13), `bdbqaaq` vivesse (p1),
  `sthto` falar (p3), `ubcbgdutaap` cumunicasse (p4), `sthtaaq` falasse (f. 2r l. 6). The cipher copy spells these with one
  l and u where the clear copy has fallar, communicasse, excommunhão; reading.md keeps the cipher copy's spelling.
- check sheet 9 (G or g) settled Sagrada, congregação, comigo, governa, Portugal; elegesse could not be told.
- the cipher copy writes que twice (f. 2r l. 11) and de at the end of l. 11 and again at the start of l. 12.
Before: 245 of 268 (91.4%); after: 262 of 266 (98.5%). The backup of the first alignment is not kept in the folder;
the first copy is in the history of this PR.

## Limits
- The text was read with the clear copy at hand, so the transcription is not blind; the check sheets were answered by
  one reader. No person other than him has compared the groups with the scan.
- The review asked for a line-by-line re-copy of the clear words too. The groups were checked again line by line on the
  scan, but the clear words between them were not copied sign by sign: transcription.txt marks only the clear words that
  the first copy had taken for cipher. The reading takes the other clear words from the clear copy.
- A blind copy of the groups made from the scans alone by another model (Gemini) names many signs differently, so it
  cannot settle letters; its group counts per page (80, 107, 87) were used only to find places to look again.

## Holes (4 of 266 enciphered words)
- *senão meter* `aq gfhf cgqfo` (f. 1v l. 10): the key gives "se nolo mneor". Counted as two holes.
- *elegesse* `qhqgqaaq` (f. 1v l. 15): the 4th sign could not be told G or g (sheet 9); the key gives elenesse.
- *havia* `r?bdt` (f. 2r l. 1): the 2nd sign is one not seen elsewhere (sheet 8).

Short forms and spellings counted as read, because every sign decodes: *Setembro* `aqeqzof` (setebro, the clear copy
"Set.ro"), *santida(de)* `atgedxt xy`, *Fri* `sod`, *ocazião*, *porq* `ifon`, *caza*, *boca*, *falar*, *falasse*,
*excumunhão*, *cumunicasse*, and *na corte* written *nas cortes*. The capital E of *Eu* (f. 1v p1) is a sign seen once.

## Remaining gaps
- *senão meter* (f. 1v l. 10) - blocker: workable; the key gives a near spelling; whether "Mag.o não se poderia fazer
  outra cousa" stands in clear before the group is to check
- *elegesse* (f. 1v l. 15) - blocker: workable; g-sign or n-sign not told
- *havia* (f. 2r l. 1) - blocker: workable; an unknown sign

## Escalation
- [x] siblings - the clear copy of the same letter is in the file
- [x] clear-pages - images 1-2
- [x] known-keys - not needed: the key is rebuilt from the clear copy
- [x] print - no edition or study of the letter found (web search, 30 Dec 2026)
- [x] key-rebuild - every sign of the key has its evidence in key.tsv
- [ ] retry - the three gaps above

## Open avenues
1. A second reader for the elegesse sign and the unknown sign of havia.
2. Copy the clear words of f. 1v lines 9-10 to see whether "senão meter" is in cipher at all.

# nuncio1674: the papal nuncio in Lisbon to the Sacred Congregation, 1 October 1674

Status: read in part, open avenues. 245 of 268 enciphered words read (91%): image 3, 66 of 77; image 4, 99 of 108;
image 5, 80 of 83.
Method: key recovered based on plaintext from external sources (the clear copy of the same letter, in the same file).
Found in the Torre do Tombo sweep of 30 Dec 2026 (Conselho Geral do Santo Ofício); new to the repository (issues,
catalogue, leads, research and sweep records searched for the reference and the DigitArq id, 30 Dec 2026).

Torre do Tombo, Tribunal do Santo Ofício, Conselho Geral, PT/TT/TSO-CG/027/0007/002575,
[DigitArq](https://digitarq.arquivos.pt/documentDetails/1cf541b8c9004563a4378a54fb871ddc): images 1-2 (f. 40) are a
clear copy, "Copia de hũa carta escrita em cifra pelo Nuncio á Sagrada Congregação em o 1º de Outubro de 1674", with
the formerly enciphered words underlined; images 3-5 (ff. 1r-2r) are the cipher copy, letter groups with clear words
between them. The scans are linked, not copied.

[Transcription](transcription.txt) · [alignment with the clear copy](alignment.tsv) · [key](key.tsv) ·
[values](decryption.txt) · [Portuguese](reading.md) · [English](translation.md) · [check](verify.py)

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
`python verify.py`: 237 of the 265 groups give the clear-copy word exactly with key.tsv; 300 keys with the plain
letters shuffled give 17.7 on average and 46 at most. Eight check sheets (34 doubtful signs, each shown enlarged next to
known signs of the same hand) were answered by William L. L. Williams V on 30 Dec 2026; his answers are recorded
sign by sign below and every change went into transcription.txt before the count.

## Transcription doubts
Settled by William L. L. Williams V on eight check sheets (30 Dec 2026), each sign enlarged next to known signs of the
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
- `dgybdadutf` Inquisição line 12 (first), 3rd sign - read: y?; checked: image (sheet 7: could not be told), decode; left as a hole
- `xqeqocdgtaaq` determinasse (f. 2r line 2), 6th sign - read: c (the c-shaped m); checked: image (sheet 8), decode; my first pass missed the sign
- `sdufb` ficou (f. 2r line 6) - read: 5 signs, 4th f (= o); checked: image (sheet 8), decode
- `r?bdt` havia (f. 2r line 1), 2nd sign - read: ?; checked: image (sheet 8: neither t nor e), decode; left as a hole
- `aq` after "certeza que" (f. 2r line 5) - read: aq, two signs; checked: image (sheet 8), decode; the key gives se where the clear copy has "a q"; two holes
- `plihduto` explicar (f. 2r line 1), 2nd sign - read: l, a sign seen only here, = x; checked: image, decode

## Limits
- The text was read with the clear copy at hand, so the transcription is not blind; the check sheets were answered by
  one reader. No person other than him has compared the groups with the scan.
- The clear words between the cipher groups were not transcribed sign by sign; the reading takes them from the clear
  copy.

## Holes (23 of 268 enciphered words; f. 2r: havia, a que)

Image 3 (11 of 77):
- *Sagrada*, *comigo*, *governa*, *Portugal*: the key gives n (`atgotxt` = sanrada, `ufcdgf` = comino, `gfbqogt` =
  noverna, `ifoebgth` = portunal). The writer has a separate g-sign (loop with a long tail), but in these four words I
  could not tell it from the n-sign on the scan, so they are written `g` and counted as holes.
- *Congregação* `ufgogtuth`: gives conrnacal; two g/n signs not split and the last sign gives l for o.
- *Setembro* `agezof`: the 2nd sign is under a stain; the rest gives s-?-t-b-r-o, a short form like the clear copy's "Set.ro".
- `xy` in line 7 gives "de", where the clear copy has no word.
- line 10: one group under a stain, not read.
- *Inquisição* (line 6) `dgmbdadutf`: the m-sign, z elsewhere, stands where q is wanted.
- *Inquisição* (line 12, first) `dgybdadutf`: the 3rd sign could not be told (check sheet 7).
- *Inquisidor* `dgmqo`: a short form (clear copy "Inq.or"); gives inzer.

Image 4 (9 of 108):
- *senão meter* `aq gfhf cgqfo`: the key gives "se nolo mneor". Counted as two holes. The words "Mag.o não se poderia fazer
  outra cousa" before them are in the clear copy; whether the cipher copy has them in clear is to check.
- *Santo* `aqget`: under an ink blot; gives senta.
- *ou* `f`: the key gives o.
- *elegesse* `qhqgqaaq`: g/n not split (elenesse).
- *excommunhão* `pzucbgrtf`: gives ebcmunhão; the 2nd sign is z (b) where x is wanted, and the o is missing.
- *vivesse* `bdbqaapn`: one q-sign too many at the end (vivesseq).
- *fallar* `sthho`: one sign short (fallr).
- *communicasse* `ubccbgdutaap`: u where o is wanted (cummunicasse).

Short forms counted as read, because every sign decodes: *santida(de)* `atgedxt` (clear copy "S. S.de") and *Fri*
`sod` (clear copy "Fr.").

## Remaining gaps
- *havia* and *a que* (f. 2r lines 1, 5) - blocker: workable; an unknown sign, and a short group that gives se
- *Sagrada*, *comigo*, *governa*, *Portugal*, *elegesse*, *congregação* - blocker: workable; g-sign and n-sign not split by eye on the scan
- *setembro* (2nd sign), the group in f. 1r line 10, *santo* (f. 1v line 13) - blocker: illegible; stains and an ink blot
- *Inquisição* (f. 1r line 12, first) - blocker: workable; the 3rd sign was not told on sheet 7
- *Inquisição* (f. 1r line 6) - blocker: workable; the m-sign stands where q is wanted
- *Inquisidor* (short form `dgmqo`) and `xy` in f. 1r line 7 - blocker: workable; a short form and a word with no clear-copy partner
- *senão meter*, *ou*, *excommunhão*, *vivesse*, *fallar*, *communicasse* - blocker: workable; the key gives a near spelling (slip or misreading)

## Escalation
- [x] siblings - the clear copy of the same letter is in the file
- [x] clear-pages - images 1-2
- [x] known-keys - not needed: the key is rebuilt from the clear copy
- [x] print - no edition or study of the letter found (web search, 30 Dec 2026)
- [x] key-rebuild - every sign of the key has its evidence in key.tsv
- [ ] retry - the workable gaps above

## Open avenues
1. One more check sheet for the g/n places (Sagrada, comigo, governa, Portugal, elegesse, congregação) and the near
   spellings (fallar, communicasse, vivesse, excommunhão).
2. Look at whether the clear words "Mag.o não se poderia fazer outra cousa" stand in clear before `aq gfhf cgqfo`.

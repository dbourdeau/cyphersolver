# Catalogue 445, DECODE R7531: segmentation and word count

The segmentation of Jakub Frąckiewicz's reading (issue #2710, 18 Dec 2026), checked here against the replay of his key (decode.py:
770 pairs, 520 letters, 250 nulls, 64 of 64 lines as posted). The pieces are in his order: P3 left (lines 3.1-3.18),
P3 right (3.101-3.120), P1 (1.1-1.22), P2 (2.1-2.4). P3 is a spread; P1 follows "lecz ieszcze" at the foot of P3
right; P2 is a fragment and is not joined to the unfinished clause at the foot of P1.

Marks: {...} clear words written in the stream by the writer (not cipher, not counted); (?) after a word: a hole in
the count (the output is not a word, or it rests on a conjectured or removed digit, or its sense is doubtful); a
bare ? is a stray digit kept as "?" by the replay.

## Cipher spelling (key output, segmented)

### P3 left (3.1-3.18)

strzeglem sie iasnegy(?) explikacyi {Jezeli nie} {będę} sczensliwym mowic z samym krolem bende sie staral raczey
na pismie sie explikowac niz przez ministra acz to(?) wienkszey {wyciąga?} delikatnosci

### P3 right (3.101-3.120)

krol piie wody w sansusy y teraz go widziec nie bende kazal list sobie przeslac y oddalem go ministrowi ieszcze
wd(?) krola rezolucyi nie mam czynie ile mozna nayzywiey y nayuzyteczniey lecz ieszcze ?

### P1 (1.1-1.22)

krola widziec hcialem w potsdamie ale tam od(?) nikogo widziany nie iest y darmo(?) tam(?) saie(?) bawilem
{Tu przybywszy? y} u pierwszego minista(?) graffa de finkenstein czas audye?ncyi(?) {upewniwszy} kopio(?) listu
{do} krola oddalem mu {żąda abym y sam} list na rence iego oddal {do prestania} leczem odpowiedzial
{że chce sobie zachować} szczenscie {ze}

### P2 (2.1-2.4)

? nie wiem co sie zyska

## Count (read bar, strict)

| piece | cipher words | holes | read |
|---|---|---|---|
| P3 left | 24 | 2 (iasnegy, to) | 22 |
| P3 right | 33 | 1 (wd) | 32 |
| P1 | 38 | 7 (od, darmo, tam, saie, minista, audyencyi, kopio) | 31 |
| P2 | 5 | 0 | 5 |
| total | 100 | 10 | 90 (90.0%) |

Words are counted over this segmentation, clear words excluded; "leczem" (lecz + -em) is one word. The PR review of
#2710 counted 101 words and about 91 read; the difference is one word in P1, in the segmentation, and it does not
change the class. Counted as read: the period spellings sansusy (Sanssouci), hcialem, sczensliwym, piie, bende,
wienkszey, rence, szczenscie. Holes:

- iasnegy (3.2): not a word; jasnej? (64 = g elsewhere; a misread digit, a slip or a null are all open).
- to (3.14): the pair rests on a conjectured 8 at 3.14 ("66 [8]8"); sense doubtful.
- wd (3.111): not a word; od?
- od (1.4): rests on a conjectured 5 under an overwritten first digit ("59040[5]2...").
- darmo, tam (1.6): rest on a second 5 read under the blot after 69.
- saie (1.7): not a word; się?
- minista (1.9-1.10): not a word; ministra (one letter short).
- audyencyi (1.13): read only with a stray 1 removed ("35 5(1)2"); without the repair the pairs run 35 51 29 92 44.
- kopio (1.14): not a word; kopią?

## Notes on the reading (reading.md)

Editorial in reading.md: punctuation, capitals, word division and diacritics; [x?] a doubtful word (a hole above);
{x} clear words; [...] where a piece breaks off.

"do prestania" is what the page has (checked on the DECODE image, PR review of #2710, 18 Dec 2026); "do przesłania"
(for forwarding) is Jakub Frąckiewicz's reading of it, not the writer's spelling. "wyciąga" is taken in its older
sense, "requires" (the contributor's reading). "Finkenstein" came out with 59 = f, a value set from context (n -> f),
so the name is partly fitted to the context; the other letters of the name come from the key as recovered.

# Secret article for the Polish plenipotentiaries to the Porte, 30 June 1712 (Czartoryski 2734 IV, p. 709)

Status: read (1 Jan 2027; page `docs/porta1712.html`). 53 of 53 cipher words.

**State:** read. One page in Latin, partly in clear, partly in figures. All 323 figures have a value and every one of the 53 cipher words reads. The key was recovered from the figures alone.

Where: Kraków, Czartoryski Library, Rkps 2734 IV, p. 709, no. 170 in the volume. Scans on [Polona](https://polona.pl/item-view/b36a0134-0a1f-4fa2-9fe9-5997d3c6c9c1), public domain. The same page was photographed twice: canvas 711 with the paper of the seal folded up over the last lines, canvas 712 with it laid down (counting from 0 in the IIIF manifest).

## What was known before

- The volume opens with an older handwritten list of its contents. Its no. 170 (p. 7 of the volume) reads "teyże Instrukcii Artykuł sekretny, niedeszyfrowany": secret article of the same instruction, not deciphered.
- The Polona record speaks only of letters and historical materials of the reign of Augustus II, 1698-1734. It does not mention a cipher.
- There is no decipherment on the page, on its back (canvas 713, blank) or on the blank leaf facing it (canvas 710).
- Project: no target, issue or pull request found under the shelfmark, "Articulus Secretus", or the names in the text.
- Two web searches, and a search for four phrases in the OCR of 103 printed volumes of sources (*Acta historica*, *Scriptores rerum Polonicarum*, Theiner and others), made after the reading was hashed, found no printed text. The literature on the 1712-1714 negotiations was not read through, and other copies of the instruction (Dresden, Warsaw) were not looked for. That it is the first decipherment is therefore not claimed.

## System

One figure for one letter, 20 different figures between 1 and 27, no homophones, no nulls, no code words. u also stands for v, i for j. The dots stand after every figure and do not mark words. Whole words are left in clear. The figures 6, 10, 13, 14, 16, 20 and 23 do not occur, nor do the letters k, w, y, z.

The volume also holds a cipher table, no. 172 (p. 719), headed "Cyfry z Gabinetu Augusta II podczas woyny y pokoiu w Roku 1712" and endorsed "Cyfry do Dworu wydane in A. 1712". It is **not** the key of this article. Its two rows for letters use 11-78 for a Polish alphabet; a paler third row numbers the letters 1-34. That row, applied as it stands, gives no Latin (see below).

## Method and order of work

1. The figures were copied from canvas 712 at 3000 px, line by line, with canvas 711 (1600 px) seen beside it. The words could be guessed while copying, so **this is not a blind transcription**; it was saved and hashed before the key was written down or the solver run.
2. `solve.py`: hill climbing on the project's Latin letter model, with no crib and without the clear words. Eight random starts; one reached the full key below, the other seven stopped in poor local solutions. The reading was then hashed, before the clear instruction (canvases 699-708) was read and before any search for a printed text.
3. First versions, unchanged, in `passes/`. SHA-256:
   - `transcription_first.txt` `31c3e72c1eded26bb943d3602799c3378f477691f75ce2accad10a107037e074`
   - `reading_first.md` `e3667e0b15b653ded1a281299926a7757343b95f94397042a32314201378f2cb`

The order rests on our own record.

## How much this proves

- `solve.py`, mean log-probability per letter: recovered key -2.16; table no. 172, third row, as a frozen key -6.05; the same attack on eight shuffled copies of the figures, best of two starts each, -3.95 at best.
- `docs/_validate.py`: verdict pass. Reading -2.105, random keys -4.96 at best (200), keys refitted to shuffled text -3.48 at best (6); the solver from random starts on the real text reaches the same -2.105 and no more.
- `python docs/_replay.py porta1712 --check`: reproduces, 53 of 53 words (`replay.py` added by the maintainers, 2 Jan 2027).
- Review of PR #6027 (an AI agent, for the maintainers): `decode.py` and `solve.py` run again with the same result; the key compared with the other key tables of this repository, no match. The figures were not compared with the scan.
- `decode.py` checks that `reading.md` has exactly the letters of the unedited decode, in order. Nothing was corrected.
- `docs/_check_reading.py` labels `reading.md` "not a reading". Its Latin word list (37,769 forms) lacks 32 of the 84 words of the page, nine of them written in clear (magnifici, plenipotentiarii twice, efficaciori, felicius, suscipiet, informare, intermittent, r). The list was not changed. In a wider count, 51 of the 53 cipher words occur in the Gutenberg Latin corpus or in the OCR of the 103 source volumes; the other two are "porthae", which the open instruction has in clear, and "qualinam".
- Rare figures: 24 (x) occurs once, in "dextre"; 11 (b) and 18 (q) twice; 27 (f) three times. The words fix them.
- The sense agrees with a text in clear that was not used: the instruction to which the article belongs (pp. 697-706, Dresden, 30 June 1712) numbers the reasons against letting the King of Sweden pass "per Poloniam". The cipher begins with these "rationes adductas pro avertendo Regis Sueciae per Poloniam transitu".

## Content

In its recent peace with the Tsar, says the open instruction, the Porte had promised to take the King of Sweden (Charles XII), about three years in its territory, back to his own lands, and it would ask for free passage through Poland with a Turkish escort. That instruction gives the plenipotentiaries reasons to refuse. The secret article says what to do if the reasons fail: suggest, as if it were their own idea, that everything would be solved if the Porte made the King of Sweden negotiate a peace with Augustus II, the Republic and the allies; watch how the Porte takes it; and report to the King. What had to be hidden is that the idea came from Augustus.

Signed by Gwilhelm Robertson, canon of Poznań (so read) and secretary, "ad mandatum" of the King. The plenipotentiaries are not named on the pages seen. The article has no date of its own; 30 June 1712 is that of the instruction.

## Transcription doubts

- 12 (l. 5, start of "porthae") - read: 12; checked: image, decode; the 2 is overwritten. The same word is written 12 8 4 26 1 7 twice more.
- 2 (l. 15, in "tractatum") - read: 2; checked: image, decode; faint.
- 8 (l. 18, in "propositionem") - read: 8; checked: image, decode; retouched with a thicker pen.

## Spelling and sense

- portha, othomanica, proiecti, hancce: written so.
- colligatis eius: "his allies". Grammar allows the King of Poland or the King of Sweden; the sense asks for the King of Poland.

## Remaining gaps

None in the cipher.

## Leads in the same volume, not worked here

- No. 161 (p. 663, canvases 665-666): Augustus II to the palatine of Belz, Dresden, 2 January 1709, French, in a three-figure syllabary, with the decipherment written between the lines. Another key; it would need its own entry.
- No. 172: the 1712 cabinet table, complete with names of persons and places. Worth trying on undeciphered Polish letters of 1712-1714.

## Files

`transcription.txt`; `key.tsv`; `decode.py` (writes `decryption.txt` and `validation.tsv`; `--check` compares); `solve.py` (attack and controls; builds or needs the `la` model); `replay.py`; `reading.md`; `translation.md`; `passes/`. No image is kept here.

## Credit

Jakub Frackiewicz (KubaFracek) directed the work; the search, transcription, key, reading and translation were made by Claude (Anthropic) through Claude Code, 1 January 2027. No human Latinist or palaeographer has checked them. Scans: Polona / Princes Czartoryski Library.

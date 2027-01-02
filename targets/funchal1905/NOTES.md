# funchal1905: telegrams of the Civil Governor of Funchal (Madeira), 1905-1906

Status: read, open avenues. 305 of 317 code groups read (96.2%): 233 from the Lisbon clerks' decodes, 72 from the
printed code book; 12 holes. All 16 coded telegrams are over 75%; the lowest is telegram 6 (20 of 24). Until 2 January 2027 the count was
303 (issue #6071 gave five corrections).
Method: read from existing decipherment (the clerks' decodes) and the printed code book, at page and row, for the rest.
Reworked after the maintainers' review (31 Dec 2026), who identified the book and its page rule: the "additives" of the
first version were this office's page numbering, not a second encipherment.
New to the repository (issues, catalogue, leads, research and sweep records searched for the reference and DigitArq id, 30 Dec 2026).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions. Lines that cite the 95% bar are older.

Torre do Tombo, José Luciano de Castro papers, PT/TT/JLC/005/00083,
[DigitArq](https://digitarq.arquivos.pt/documentDetails/366f4be5ae0c4519b3917395a06958bc): 49 images, 19 telegrams from the Civil
Governor of Funchal (the Marquez; in 1906 his successors) to the Prime Minister José Luciano de Castro and other ministers. Scans
linked, not copied.

[Transcription](transcription.txt) · [book values](codebook.tsv) · [groups by page and row](decryption.txt) ·
[Portuguese](reading.md) · [English](translation.md) · [decode script](verify.py)

## What it says
Madeira politics in the Progressive government of 1904-06. The Governor fights his own party's local boss, Deputy Pereira, whose
election is annulled and who, with the acting Governor and the Funchal Administrator, works to push the Governor out (telegrams
7-13: "quem de nós deverá ser sacrificado", "Sahirei de aqui com minha familia no vapor"). Favours and posts: a clerk accused of
robbing the Treasury, whose post is wanted "para um amigo que nos tem prestado relevantes serviços" (telegram 2), the Encarnação
convent for the Bishop's seminary, a clerk-interpreter for the telegraph station. The telegrams nobody decoded, now read from the
book: the dismissal of Vasco Gonçalves Marques, secretary of the emigration police, "conforme ficou assente em 15 de novembro" with
the Prime Minister and Deputy Pereira (telegrams 4-5); politicians pressing the Governor to register a disused sugar factory "do
Ribeiro [Secco]" under the 1895 decree, which he and the customs director think a grave illegality, and an attempt to extort a
conto and five hundred (1,500,000 réis) from Hinton, owner of the great sugar factory (telegram 6); in 1906 Pereira's talk with
one Reid, whose answer is expected to be unfavourable (telegram 16). In 1906 Hinton asks for 150 contos of credit from the Bank of
Portugal to pay the cane growers (telegram 17).

## The code
A printed one-part code book: *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon,
1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC), 100 numbered rows on a page, words on pp. 1-214,
places on pp. 217-238 (the same book as evora1913, interior1911, hintze1903, sabugosa1910). A group is a page and a row: the last
two figures are the row; the figures before them, less an amount set by the office, are the page (the pages carry no printed
numbers that the offices used). Here: less 26 in 1905, 138 in February-March 1906, 167 later in 1906; a result over 214 adds 2.
Example: 21615 = page 190, row 15, Ser. The rule was found by the maintainers (review of 31 Dec 2026); the first version of this
target had rebuilt the book's order from the clerks' decodes and taken the 1906 shifts for additives (Gemini's 11200 and 14100 =
138 - 26 and 167 - 26 pages).

Syllables and letters are entries too (hin, ton, ta, rei, D): two syllable groups spell Hinton (m0019; m0043, where the clerk wrote
"Hinton" over the first).

## Test
`python verify.py` applies the rule to every group, writes decryption.txt (page, row, book entry, clerk's word) and reading.md, and
counts. `--check` also verifies every page and row in codebook.tsv against the rule. Checks made:
- 76 groups with a clerk's decode have their page and row in the tables of the other targets that use the book: the entry agrees
  with the clerk in all but two, familia (12965 as first read) and vexame (23683), both misread figures, now 12765 and 23636.
- The 49 open page-rows of the undecoded telegrams were looked up on Google Books by Claude (31 Dec 2026), each page found by its
  printed number or by a known entry on it; they read as sentences (telegrams 2, 4, 5, 6, 9; see reading.md), except the holes.
- The maintainers' table: 19185 Policia, 12673 Fabrica, 20969 Ribeiro, 04852 Assucar, 18347 Pagamento, 17087 Mim, 22331 ta,
  33341 Ponto final: all agree.

## Transcription doubts
First transcription by Google Gemini; every page compared with the scan by Claude at 900 px, the numbers below at 2x.
- `15951` m0011 - read: 15951; checked: image, decode; Gemini had 18951
- `15087` m0020 instrucções - read: 15087; checked: image (the third figure looks like 6), decode (only 0 fits between instaurado 15075 and intervenção 15215); Gemini had 15887
- `12995` m0022 Fevereiro - read: 12995, with "Fevereiro" over it (we had Ferreira); checked: image (again on 2 January 2027, issue #6071), decode (the issue gives Fevereiro for this row of the book and 12969 for Ferreira; we did not open the book for it). A month makes no sense as a sender: perhaps a slip for a name.
- `17123` m0010 - read: 17123 (we had 17125 and the Minister of the Interior), no clerk's word over it; checked: image, decode (Ministro da fazenda, as on m0008)
- `16280` m0009 Magalhães - read: 16280 (we had 16480); checked: image, decode (16480 is Magalhães in the book: a slip of the sender or clerk; the clerk's word is counted)
- `17731` m0024 nomeado - read: 17731; checked: image, decode; Gemini had 17751?
- `08178` m0024 concorrente - read: 08178; checked: image, decode (near conceder 08097); Gemini had 06817
- `14117` m0025 Henriques - read: 14117; checked: image, decode (before Hinton 14162); Gemini had 19117
- `15128` m0027 insustentavel - read: 15128; checked: image, decode; Gemini had 15121
- `22374` m0031 talvez - read: 22374; checked: image, decode; Gemini had 22394
- `09513` m0032 demissão - read: 09513; checked: image, decode (the same group as demittidos on m0027); Gemini had 09515
- `25194` m0035 Lisboa - read: 25194; checked: image, decode; Gemini had 25154
- `19615` m0036 pretexto - read: 19615; checked: image, decode; Gemini had 19575
- `16575` m0039 Barbeito - read: 16575; checked: image, decode; Gemini had 16545
- `33972` m0043 - read: 33972, no decode over it ("sollicita" is clear text); checked: image, decode (page 201, row 72, ton: the second syllable of Hinton, as 22772 on m0019); Gemini had 33172 = sollicita
- `21510` m0048 circulo - read: 21510; checked: image, decode (minus 14100 = 07410, after Centro); Gemini had 26781 "intento?"
- `24802` m0048 do - read: 24802 (first read 34802); checked: image (maintainers' review), decode (page 81, row 02, Do)
- `12765` m0032, m0035 familia - read: 12765 (first read 12965); checked: image, decode (page 101, row 65, Familia)
- `23636` m0035 vexame - read: 23636 (first read 23683); checked: image (the fourth figure is 3, the last under the clerk's stroke), decode (page 210, row 36, Vexame)
- `21485` m0016 - read: 21485 (clear on the scan); checked: image, decode (Seguimento; the sense wants Secco, 21435: a slip, a hole)
- `21441` m0011 - read: 21441; checked: image, decode (Secretaria da marinha; the twin telegram m0012 has 21448 Secretario: a slip, a hole)
- `33341` m0048 - read: 33341, no decode; checked: image, decode
- `24778` m0048 divulgado - read: 24778; checked: image, decode (minus 14100 = 10678, between dignidade and dominio); Gemini had 24718
- other groups - read: as Gemini transcribed; checked: image (900 px), decode (the book entry at page and row, verify.py); small figures (1/7, 3/5, 0/6) not each re-checked at zoom

Clear words of m0008-m0010, seen again on the scans on 2 January 2027: the stamp has 15 FEV 1905 (we had 19), and the name is "Catanho"
(we had "balenha?"). The receipt number is 203 or 208: it can be read both ways on m0008, and 203 is likelier on m0010.

## Limits
- The readings of decoded telegrams are the clerks' (a contemporary decipherment); this target adds the transcription and the
  readings of the undecoded groups from the printed book.
- Book entries are given in their first form (Exonerar for Exoneração); the clerks' words keep their own form.

## Holes (12 of 317 groups)
- m0011 `21441` Secretaria da marinha: the twin telegram has 21448 Secretario; a slip.
- m0016 `21485` Seguimento: the sense (the factory "do Ribeiro Secco") wants 21435 Secco; a slip.
- m0019 `07164 22331 13260` chan (first read 07161, Chamejante), ta, Forneci: "a ... não é extranha a este negocio". Probably *chantage*
  (blackmail), chan + ta + ge: ge is 13620, so two figures changed places (diogovalada, issue #6071). It fits "porque pretenderam
  extorquir". It stays a hole, because one number has to be corrected.
- m0024 `09230` dão (syllable): part of the candidate's name, José ... Mauricio Henriques.
- m0026 `11574 22727` ep, to (syllables): after "seus adeptos"; no word.
- m0029 `16737 07631` Marselhez, çol: both figures doubtful on the scan.
- m0039 `16416 33927` Baccarat, to: after "Caetano Barbeito"; a second surname in syllables or misread figures.

## Remaining gaps
- The 12 holes above, in telegrams 4, 6, 10, 11, 12 and 15 - blocker: workable; a zoom check of each group's figures

## Escalation
- [x] siblings - the decoded telegrams of the same file
- [x] clear-pages - clear telegrams m0001-0005, m0038, m0047 read
- [x] known-keys - the printed Diccionario Cryptographico (maintainers' review)
- [x] print - the book is on Google Books; every open page-row looked up
- [x] key-rebuild - the book itself is the key (codebook.tsv)
- [x] retry - every group without a clerk's decode read again with the printed book (31 Dec 2026); 16 regraded as holes

## Open avenues
1. Zoom check of the figures of the 12 holes on the scans; several are probably misread figures.
2. Read catalogue entries 402-405 and 407 (JLC telegrams 1904-06) with the same book and rule.

## Second round, after the merge (31 Dec 2026)
Zoom checks of three hole groups on the scans (Claude), pages checked on Google Books by their printed numbers:
- m0042: the group read 25773 is 20773 (the second figure is a 0 with a blot): page 69, row 73, "Depois". The sentence now reads
  "que ficou dar resposta depois de amanhã" (telegram 16, 7 of 9).
- m0039: 28138 is the "-mente" of "eleitoralmente" (the clerk wrote the whole word over the preceding group); counted as read,
  not a hole (telegram 15, 24 of 26).
- m0019: 07161 reads 07164 at zoom (last figure 4): page 45, row 64, the syllable "chan". The name it begins ([?chan] [?ta]
  [?Forneci]) is still open, so the group stays a hole.

## Issue #6071 (diogovalada, 2 January 2027)
An independent reading of the seven telegrams with groups that no clerk deciphered, with the same book and the same page shifts (26, 138,
167). It agrees with ours and corrects it in five places. We opened m0008, m0009, m0010, m0019, m0022 and m0042 on DigitArq and confirmed them:
- m0010: 17123, the Minister of Finance, not 17125 and the Minister of the Interior.
- m0008-m0010: 15 February, not 19 February.
- m0009: "pereira e Catanho".
- m0042: rei + D spell the name *Reid*, as hin + ton spell Hinton. Telegram 16 is now whole, 9 of 9. Who Reid is stays open.
- m0022: the clerk wrote "Fevereiro" over 12995.

The reading *chan-ta-ge* in telegram 6 is from the same issue. Not checked: the book pages, the other scans, and the printed works that the
issue cites on the sugar question.

## Credit order (2 January 2027)

At George Lasry's request (R0007, R0008, R0009, R0010 of `research/ww1ciphers_lasry_2027-01-02/requests.md`): George Lasry is credited with the modern decryption of doc04, doc05, doc06 and doc16 in December 2026, before William L. L. Williams V read further groups of them from the printed code book.

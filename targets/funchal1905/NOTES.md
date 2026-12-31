# funchal1905: telegrams of the Civil Governor of Funchal (Madeira), 1905-1906

Status: read in part, open avenues. The telegrams with the Lisbon clerks' decodes read: 234 of 245 code groups decoded on the
forms (95.5%); the six telegrams nobody decoded are "decoded, not read": 17 of their 73 groups read from the rebuilt code book,
the rest only placed alphabetically.
Method: read from existing decipherment (the interlinear decodes), with the code book rebuilt from them and two additives found.
New to the repository (issues, catalogue, leads, research and sweep records searched for the reference and DigitArq id, 30 Dec 2026).
Related catalogue entries in the same papers: 402-405, 407 (JLC telegrams of 1904-1906), not checked against this code yet.

Torre do Tombo, José Luciano de Castro papers, PT/TT/JLC/005/00083,
[DigitArq](https://digitarq.arquivos.pt/documentDetails/366f4be5ae0c4519b3917395a06958bc): 49 images, 19 telegrams from the Civil
Governor of Funchal (the Marquez; in 1906 his successors) to the Prime Minister José Luciano de Castro and other ministers. Scans
linked, not copied.

[Transcription](transcription.txt) · [code book](codebook.tsv) · [values](decryption.txt) · [Portuguese](reading.md) ·
[English](translation.md) · [check](verify.py)

## What it says
Madeira politics in the Progressive government of 1904-06. The Governor fights his own party's local boss, Deputy Pereira, whose
election is annulled and who, with the acting Governor and the Funchal Administrator, works to push the Governor out (Docs 7-13:
"quem de nós deverá ser sacrificado", "Sahirei de aqui com minha familia no vapor"). Favours and posts: a clerk accused of robbing
the Treasury, a vacancy wanted "for a friend", a clerk-interpreter for the telegraph station, the Encarnação convent for the
Bishop's seminary. In the telegrams nobody decoded: the dismissal of the [?secretary] of the [?emigration police] "as agreed on
15 November" with the Prime Minister and Pereira (Docs 4-5), and pressure to register a disused sugar [?factory] "do [?Ribeiro]
[?Secco]" under the 1895 sugar decree, a grave [?illegality] in the Governor's view, tied to an attempt on William Hinton, owner
of the [?great] sugar factory (Doc 6). In 1906 Hinton asks for 150 contos of credit from the Bank of Portugal to pay the cane
growers (Doc 17).

## The code
A one-part code: five-figure groups for words and phrases in alphabetical order (03042 actos ... 23683 vexame), place names after
24900 (Funchal 24919, Lisboa 25194, Madeira 25265, Ponta do Sol 25718, Portugal 25758). Verb forms stand under their head word
(ser 21615: será 21628, seja 21634, fosse 21637, for 21640; vou 15321 under ir). The 1905 telegrams use the book as it is. Google
Gemini found that the 1906 telegrams add a fixed number: 11200 (Feb-Mar 1906) and 14100 (later 1906): minha 17105 = 28305 - 11200,
eleição 10943 = 25043 - 14100. `verify.py` lists the ten words decoded under two additives: all give the same base group.
The Macete code of the royal family (targets/carlos1903) is a different, two-part code.

## Test
`python verify.py`: 158 of 177 neighbouring base groups are in alphabetical order. The 19 breaks are head-word entries (ser,
pedir, ir, Governador / Gov. Civil, ministro ...), phrases filed under a later word ("com o maior empenho" under empenho, "a prazo"
under prazo), and six to check: contador/Cons.ro, Fazenda Nacional/familia, Magalhães, paga, seminario/sellos, and 34802 "do"
on m0048 (34802 - 14100 = 20702, in the r's: the clerk's "do" is probably wrong).

## Transcription doubts
First transcription by Google Gemini; every page compared with the scan by Claude at 900 px, the numbers below at 2x.
- `15951` m0011 - read: 15951; checked: image, decode; Gemini had 18951
- `15087` m0020 instrucções - read: 15087; checked: image (the third figure looks like 6), decode (only 0 fits between instaurado 15075 and intervenção 15215); Gemini had 15887
- `12995` m0022 Ferreira - read: 12995; checked: image, decode
- `17731` m0024 nomeado - read: 17731; checked: image, decode; Gemini had 17751?
- `08178` m0024 concorrente - read: 08178; checked: image, decode (near conceder 08097); Gemini had 06817
- `14117` m0025 Henriques - read: 14117; checked: image, decode (before Hinton 14162); Gemini had 19117
- `15128` m0027 insustentavel - read: 15128; checked: image, decode; Gemini had 15121
- `22374` m0031 talvez - read: 22374; checked: image, decode; Gemini had 22394
- `09513` m0032 demissão - read: 09513; checked: image, decode (the same group as demittidos on m0027); Gemini had 09515
- `25194` m0035 Lisboa - read: 25194; checked: image, decode; Gemini had 25154
- `19615` m0036 pretexto - read: 19615; checked: image, decode; Gemini had 19575
- `16575` m0039 Barbeito - read: 16575; checked: image, decode; Gemini had 16545
- `33972` m0043 - read: 33972, no decode over it ("sollicita" is clear text); checked: image, decode (minus 11200 = 22772, the group after Hinton on m0019 too); Gemini had 33172 = sollicita
- `21510` m0048 circulo - read: 21510; checked: image, decode (minus 14100 = 07410, after Centro); Gemini had 26781 "intento?"
- `34802` m0048 do - read: 34802; checked: image, decode (minus 14100 = 20702, not in the d's: the clerk's "do" is doubtful)
- `33341` m0048 - read: 33341, no decode; checked: image, decode
- `24778` m0048 divulgado - read: 24778; checked: image, decode (minus 14100 = 10678, between dignidade and dominio); Gemini had 24718
- other groups - read: as Gemini transcribed; checked: image (900 px), decode (alphabetical order, verify.py); small figures (1/7, 3/5, 0/6) not each re-checked at zoom

## Limits
- The readings of decoded telegrams are the clerks' (a contemporary decipherment); this target adds the transcription, the code
  book, the additives and the partial reading of the undecoded telegrams.
- Words in `[?word]` are guesses from alphabetical position, not decodes.

## Remaining gaps
- Docs 4, 5, 6, 9, 16 and m0007 (56 groups) - blocker: workable; more of the same code book (catalogue 402-407 telegrams, or the printed code) would place them
- 11 groups with no decode on decoded forms (e.g. 11574 22727 on m0026, 16416 33927 on m0039) - blocker: workable
- six order breaks listed under Test - blocker: workable; a zoom check of the figures

## Escalation
- [x] siblings - the decoded telegrams of the same file give the code book
- [x] clear-pages - clear telegrams m0001-0005, m0038, m0047 read
- [x] known-keys - not the Macete code (carlos1903)
- [x] print - no printed Portuguese government code of c. 1905 found on the web (30 Dec 2026)
- [ ] key-rebuild - partial: 184 base groups
- [ ] retry - the undecoded telegrams

## Open avenues
1. Read catalogue entries 402-405 and 407 (JLC telegrams 1904-06) with this code book, with and without the additives.
2. Find the printed code (Portuguese government telegraph code, c. 1900).
3. Zoom check of the six order breaks.

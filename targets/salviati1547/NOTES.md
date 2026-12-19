# Catalogue 2564: Cardinal Giovanni Salviati to Francesco Olivo, Ferrara, 14 October 1547 (copy, ASF MdP 385 c. 49r)

Status: read (19 of 19 cipher words, 72 of 72 cipher units, 141 figures; Meister's key no. 55 applied unchanged).

Contributed by Yassin En Naimi (GitHub yakinopilsindaco), issue #2706, 18 Dec 2026: transcription, the match with
Meister's printed key no. 55, the decode and the reading. Credit form "Yassin En Naimi" confirmed by him in the issue
(18 Dec 2026). Checked here the same day (PR review of #2706, SP review17/out/2706.md); taken in through the
integration branch.

## Document

Archivio di Stato di Firenze, Mediceo del Principato 385, c. 49r, a copy kept in Cosimo I's chancery. Heading:
*Copia d'una l[ette]ra del Car.le Salviati de 14 d'ottobre 1547 data in Ferrara, à M. Franc.o Olivo suo Sec.o in Roma.*
Images: ASF PAD IIIF 385/0106_C_049_R (recto, 2000 px; the cipher) and 0107_C_049_V (verso, clear). The inventory
(Carteggio universale di Cosimo I, vol. III) says "Copia. Parzialmente in cifra".

Three lines of figure cipher (23 + 72 + 46 = 141 figures) inside the clear copy. Left margin, in another chancery hand:
*S'è dato al / conte Pyrro* (read by the contributor; he suggests Pirro Musefilo, Cosimo I's secretary, or the
alternative reading *come prjmo*; not checked here).

Catalogue 2564 was found by Malcolm McBratney's Code Breaking project sweep of the printed Carteggio universale
inventories (sweep4, 10 Nov 2026) and vetted in his backfill sweep of 13 Nov 2026 (PR #489,
`research/sweep_2026-11-13_b169_backfill/`). Its folio note said "two lines ... about 70 tokens": the leaf has three
lines and 141 figures. Two held keys were tried on it on 12 Nov 2026 and failed (Babbi KEY_v2, 0/111; Pagni MdP 444,
0/141; catalogue vetting block).

## Key

Aloys Meister, *Die Geheimschrift im Dienste der päpstlichen Kurie* (Paderborn 1906), pp. 208-209, no. 55, "Cifra di
mons. Francesco Olivo con il cardinale Salviati", from the Argenti collection "Cifre vecchie usate" (BAV, Chigi
M.II.49, as the issue gives it). Online: https://archive.org/details/diegeheimschrift00meis/page/208/ (public domain).
Meister's footnote names the cardinal "Gio. Salviati, Kardinal 1517-1553". Meister prints a second key for the same
pair, no. 56, "Cifra dell'Olivo con il cardinal Salviati" (p. 209); it was not used, and no. 55 fits.

`key_meister55.tsv` lists the 27 values the leaf uses, each with its place in Meister. The printed table (pp. 208-209,
checked on the archive.org page images at full size, 18 Dec 2026):

- a 11 (printed with a dot), 17, 30 (dotted), 40; b 8; c 20; d 12; e 30, 91, 92 (with a bar); i 19, 32; l 70, 93;
  m 96; n 10, 33; o 15, 38, 90 (dotted); p 14, 95, 32 (dotted); r 90; s 39; t 35, 40; u 18, 92; z 8, 80 (only the
  values the leaf touches are listed here).
- Doubles: ss = dotted g, tt = dotted Q (bb = dotted 9).
- Nomenclator (p. 209): che = dotted 87.
- Two values print twice, settled by the text: 8 under b and z (b here), 40 under a and t (t here).

Segmentation: figure pairs, except the single 8 and the three dotted signs. Every line closes with no figure left
over. `replay.py` applies the key; `decryption.txt` is its output.

## Transcription (issue #2706)

`transcription.txt`, one figure per space, ' = dot above. Units after segmentation: R1 13, R2 36, R3 23 = 72.

## Decode

- R1 `70 30 8 17 9' 32 20 15 10 35 92 0' 19` = lebassicontutti
- R2 `14 19 92 95 38 40 91 35 30 93 11 38 95 19 33 32 15 10 30 87' 14 91 33 39 19 17 96 15 17 70 14 11 95 17 35 38` =
  piupotetelaopinionechepensiamoalpapato
- R3 `18 11 12 19 17 32 10 39 92 17 93 35 90 19 20 15 96 30 92 19 39 32 30` = uadiainsualtricomeuisie

`python docs/_replay.py salviati1547`: 19 of 19 words and 72 of 72 units exact; result reproduces.

## Reading order (maintainer fix, 18 Dec 2026)

On the leaf the clear words ", et fare ogni op[er]a p[er]ché la cosa" stand at the end of the R2 line, after its last
figures (`...3538, et fare ogni opa p la cosa`); R3 is the next line, and the clear line after it ("S'è inteso le
nuove ...") begins a new paragraph. The issue had put R3 before that clear phrase. In the leaf's order the passage
reads:

> … et no[n] recusassi una soma **lebassi [= levassi] con tutti, più potete, la opinione che pensiamo al papato**, et
> fare ogni op[er]a p[er]ché la cosa **vadia in su altri, come vi si è** —

"remove, with everyone, as far as you can, the opinion that we are thinking of the papacy, and do everything so that
the matter falls on others, as has been [...] to you". The decipherment does not change; the order and the
translation do. Yassin En Naimi agreed with the correction in the issue (18 Dec 2026). `reading.md`, `translation.md`.

## Transcription doubts

- R1.8 `9'` (R1, unit 5) - read: dotted g = ss; checked: image, decode, transcription (two passes in the issue); a looped g with a dot at 2000 px; Meister's ss is dotted g and his bb is dotted 9; ss gives *lebassi*, bb would give *lebabbi*.
- R1.21 `0'` (R1, unit 12) - read: dotted Q = tt; checked: image, decode; a large C-shaped loop with a dot over it; gives *tutti*.
- R2.39-40 `8' 7` (R2, unit 20) - read: dotted 87 = che; checked: image, decode; the dot stands over the 8 on the 2000 px image; Meister p. 209.
- R1.14 `5` - read: 5; checked: image, decode, transcription; gives *con*.
- R2.32-33 `2 1` - read: 2 1; checked: image, decode, transcription; gives *opinione*.
- R3.39 `1` - read: 1; checked: image, decode, transcription; gives *vi*.
- the three 11s (R2 units 11 and 32, R3 unit 2) - read: 11 = a; checked: image, decode; Meister prints the a-column 11 with a dot (and also a dotted 11 for *Imperatore* in the nomenclator); on the leaf no dot shows over any of the three at 2000 px; read a they give *la*, *papato*, *vadia*.

## Open points (none in the cipher)

- *lebassi* (R1, units 1-5): the key gives *lebassi*; read as *levassi* (b for v). The contributor's alternative:
  *l'abbassi*. No value is supplied either way.
- *come vi si è* (end of R3): the copy breaks off before the next paragraph; a participle (*scritto*, *detto*) may
  have been left out by the copyist. Not in the cipher; extent unknown.
- *una soma* (clear text before R1): the contributor translates "a sum"; *soma* is more usually "a load, a burden".
  Left open.
- The marginal note *S'è dato al conte Pyrro* and its identification are the contributor's; not checked here.

## Prior art

- Catalogue vetting of 13 Nov 2026: DECODE ("Salviati": two unrelated records), Tomokiyo (no 1547 Salviati),
  Lasry (only the 1525 Salviati letter in BnF fr. 2933, `targets/salviati1525`), the ASF inventory (no decipherment)
  and the literature: nothing.
- Issue #2706: no earlier link between Meister no. 55 and this leaf found (case page, DECODE, Tomokiyo, Lasry, ASFi
  inventory). PR review, 18 Dec 2026: a web search on Salviati, Olivo, 1547, cifra found nothing more. Meister prints
  only the key, not this letter.
- Contamination: the key has been in print since 1906; the match to this copy was made by the contributor on
  18 Dec 2026. No earlier decipherment of the letter is known.

## Checks (18 Dec 2026)

- Every value in the issue's table found in Meister no. 55 on the printed pp. 208-209 (27 values, the doubles and
  *che*).
- Decode reproduced from the transcription: 141 figures, 72 units, the same letters line by line (`replay.py`).
- Figures sampled on the PAD 2000 px image agree with the transcription; the reading order checked on the leaf.
- The contributor's statistical controls (a 5-gram model of 16th-century Italian: the key scores 2.62 bits/char
  against 5.77 ± 0.34 for 1,000 random keys and 5.43 ± 0.25 for 1,000 shuffled texts; a blind annealing attack
  without the table recovers 14 of 27 values) are reported in the issue and were not rerun here.

## Who

Yassin En Naimi (issue #2706) transcribed the leaf (two independent passes, with Google Gemini, Anthropic Claude Opus
5.5 and OpenAI Codex as AI agents), matched it to Meister's key, decoded and read it. Aloys Meister (1906) printed the
key. Malcolm McBratney's Code Breaking project found the leaf (catalogue 2564). The project checked the key, the
decode and the image, and corrected the reading order (Anthropic Claude Opus 5.5).

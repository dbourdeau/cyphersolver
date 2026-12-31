# João IV → marquês de Nisa, 1642-44 (Unsolved Catalogue no. 380)

Status: read in part (31 Dec 2026: 574 of 629 cipher words, 91.3%, with the clear copies of letters 9 and 13; 489, 77.7%, by the key alone; letter 9 is read; letter 13 at 308 of 317 on a new copy, kept in part; every gap blocked from outside; m0190 l. 18 re-read 20 Dec, no new value)

Outcome: key recovered based on adjacent plaintext, read in part; letters 9 and 56 read. Both cipher alphabets of the letter-book rebuilt
from clear text in the same volume. The strict count of 20 Dec 2026, over every cipher word of the six letters, was 508 of
640 (79.4%), with letter 13 on an older copy that departed from the scan (section "Letter 13 copied again"). The 27 Oct 2026 figure (398 of 438 "transcribed" words, 90.9%) left out about half of letter 13's
last run, 72 of letter 49's 101 cipher groups and letter 44's real text, and counted corrected words as read.
Letter 56 is in alphabet B and is deciphered in the volume itself (m0276).

## Document

ANTT, Manuscritos da Livraria n.º 1017 (PT/TT/MSLIV/1017), "Notícias do senhor rei D. João o IV. Cartas aos
governadores do reino. Tomo II": a letter-book of 284 letters of João IV to his ambassador in Paris, Vasco Luís da
Gama, marquês de Nisa (conde da Vidigueira), 1642-45. 289 scans on DigitArq
(https://digitarq.arquivos.pt/documentDetails/1bfdb5d27fe049d7af1599290b3ebb03), 1050-1100 px wide, the only size
served. `scans/index.json` maps scan names to file ids (image =
`https://digitarq.arquivos.pt/rdigital/dissemination?fileId=<id>`, fetched by curl on 20 Dec 2026 without a block;
three of 18 came back truncated and were fetched again); the images are git-ignored. Folio = scan − 4.
Each letter carries an ink number by its heading = the DigitArq item number.

| letter | date | scans | cipher | clear text | read (strict, key alone) |
|---|---|---|---|---|---|
| 00009 | 28 Dec 1642 | m0020 | A, 3 runs | clear copy of the whole letter on m0021 | 135 / 158 |
| 00013 | 31 Dec 1642 | m0024-m0025 | A, 4 runs (run D = m0025 ll. 1-23) | 'Carta incluza', m0025-m0026 | 241 / 317 (new copy, 31 Dec) |
| 00044 | 9 Oct 1643 | m0066 ll. 6-16 | A, 4 short runs | none | 11 / 17 |
| 00049 | 9 Oct 1643 | m0068 (Luís Pereira de Castro's letter follows) | A, about 20 lines | none | 80 / 101 |
| 00056 | 20 Nov 1643 | m0085 l. 3 | **B**, 4 groups | m0276 'Carta 54 Decifrada ... af. 81: Of.al da Junta de Manster' | 3 / 4 (short-text floor) |
| 00153 | 21 Sept 1644 (page heading: 21 Nov) | m0157 | B, 29 groups, 32 words | none for this letter | 19 / 32 |
| total | | | | | 489 / 629 (77.7%) |

DigitArq's flags are incomplete. Also in cipher: letter 8 (25 Oct 1642, m0019, with a clear 'Papel junto'), m0089
(20 Dec 1643), m0114 (22 Jan 1644, Carta 82, the Angola armada), and in alphabet B m0179 (Carta 187, 14 Jan 1645)
and m0190 (Carta 212, 7 Feb 1645). m0276, a leaf before the index, lists the deciphered passages of Cartas 54, 59,
60, 82, 187 and 212 in clear; its "Carta 54 ... af. 81" is the passage of the letter numbered 56 in ink (f. 81 =
m0085), so the list's numbers run two below the ink numbers there (not checked further). Pages headed "Carta
Decifrada" (m0074, m0224, m0246, m0254-55, m0258) are clear texts of letters received in cipher. These other cipher
passages are outside catalogue 380's six letters and are not counted (Maintainer decisions).

## System A (1642-43)

Letter-for-letter substitution with two homophones (s = r/v, u/v = x/z), written as pseudo-words in Latin letters,
word divisions kept, plus ⊕ for Castile / the King of Castile and the code word `ft` for ElRei Christianíssimo / the
King of France. Plain→cipher: a o, b g, c e, d f, e c, f E (looped capital), g d, h b, i a, l p, m z, n i, o u,
p g, q s, r t, s r/v, t n, u x, v x/z, z l (`key.py`). Proper names are spelled out (Duarte, Milão, Rigão, São
Lourenço, Longavilha, Luís Pereira). Scribal traps: c/e, t/z, r/x and o/u look alike; the copyist sometimes enciphers
a clear abbreviation or drops into clear mid-sentence (`key_notes.md`). The 1643 letters
use the key unchanged (`key_notes_1643.md`).

Key rebuilt from adjacent plaintext: letter 8's cipher against its 'Papel junto' (ecinarcinu = sentimento, fxotnc =
Duarte, atrou = irmão, etcfanur = créditos), then letter 13 against its 'Carta inclusa' (paecieo = licença, uxntur =
outros, iozeur = navios, Euzcinaxo = fomentava, fareutfeor = discórdias). Every value is confirmed by the clear copies
of letters 9 and 13. Statistical check (`docs/_validate.py`, 1,164 letters of letters 9 and 13, pt-modern, run on
the 27 Oct transcription): pass; run again 31 Dec 2026 with letter 13 as written on the scan, 1,973 letters: pass.

## System B (Nov 1643-1645)

A second alphabet whose signs look like Greek letters (ε, η, ρ, χ, β, ν). Labelled by the Latin letter each sign
resembles (`l153_cipher.txt`), cipher→plain: E o, b m, e n, f i, i p, m r, n s, p a, u d, x e, z f, q c, a l, c h,
v u, o t, t z, r u, l o, S q, Z e (`KEY_B` in `key.py`); second values of a label in `KEY_B_ALT` (o = a, t = s/i,
q = b, v = d/l), each perhaps two signs that look alike at this resolution. The 1642 key and its shifts do not read
it; three anneals on pt-modern gave nothing (`solve153*.py`): 158 letters measured (148 in the 27 Oct transcription
the anneals ran on) is too short.

Key rebuilt from adjacent plaintext: the volume sweep (`sysB_siblings.txt`) found the same alphabet on m0179 and
m0190, whose clear texts are on m0276 ("Do Pr.e sobre todos meu m.to amado, e prez.do f.o"; "sobre o casam.to do Pr.e
... e das Inf.as porq este neg.o não q.o q saiba mais q vós, e Luís Pr.a"). Aligned: imfeqtix = principe, bxv = meu,
nEqmx = sobre, oEuEn = todos, zfacE = filho, ixmxfmq = Pereira. On 20 Dec 2026 letter 56's four groups decoded with
it unchanged: Ezzfgfpa upfreop uyx brenoxm = "official da junta d?e munster", the words of m0276's "Of.al da Junta de
Manster" (the 27 Oct sweep had listed this passage as alphabet A). So alphabet B was in use from November 1643.

## Readings

- Letter 9 (`reading_l09.txt`, 153/158 with its clear copy, 135/158 by the key alone): the release of the Infante D. Duarte, "[meu] {muito} amado e prezado irmão";
  letters of the French king to Prince Thomas and the Duke of Longueville to intercept the troops taking the Infante
  to Milan; Spanish prisoners of rank to be obtained from France to exchange for him; any attempt by force or escape
  "mui {arriscados} para a vida do Infante", whose guards had orders to kill him; secrecy "o {ponto} mais {essencial} deste
  negócio". One name blotted (Duque de O[..]a).
- Letter 13 (`reading_l13.txt`, 308/317 with its clear copy, 241/317 by the key alone): the French king's licence to Rigão and
  others to send ships to São Lourenço (Madagascar), trade and build forts; the reported death of Richelieu, held to be the man
  who most fomented the wars with Castile; Nisa to penetrate the intentions of Castile and the mind of the French king and his
  ministers; run D: the island "he da conquista desta coroa", no foreigner may trade there without the king's licence or build
  forts, and Nisa is to say so "sem por nenhum cazo dar a entender que me avizastes e tendes resposta minha, antes publicando
  que sem ella", that is, as acting without orders.
- Letter 44 (`reading_l44.txt`, 11/17): thanks for the paper on Münster and the news of the Infante from the French
  Resident in Genoa; the paper "de particular [importância] para meu serviço pelas notícias".
- Letter 49 (`reading_l49.txt`, 80/101): copies of the French and Castilian instructions for the peace treaties;
  money to be raised "de huma [..] de [asucar?], [..] e azeite" sent through the Conselho da Fazenda, 20,000 cruzados
  to Luís Pereira; gifts to be offered so that "[se consiga] ficar eu incluido nos tratados della".
- Letter 56 (`reading_l56.txt`, 3/4): "da inteligência con official (dos papeis tocantes a particulares) da junta
  [de] Munster", as m0276 gives it ("Of.al da Junta de Manster", so spelt there).
- Letter 153 (`reading_l153.txt`, 19/32): "(visto se não entende tão no[s]) dos casamentos [do] Príncipe meu sobre
  todos muito amado e [prezado] filho [e] [das] [Infantas], (sobre que vos mandei escrever: porque) estes não
  [comunicareis] [nem] [confiareis] ao Marquês nem a outra [alguma] [pessoa], (mais que) as [que] vos [tenho]
  (mandado) [advertir]." Nisa, leaving the embassy to the marquês de Cascais, is to keep the marriage negotiations
  for Prince Teodósio and the Infantas from him. The bracketed words are holes on the strict count; Brice Dudout's
  independent reading gives the same words.

## Remaining gaps
- letter 9: 5 words (*zox*, *gut*, *urfe*, the second half of *troco*, the blotted name of a duke), where the clear copy does not settle the word - blocker: needs-physical-access; a better image from ANTT would show whether the signs are the scribe's slips or misreadings at 1060 px
- letter 13: 5 groups that cannot be read, `xo.|fotcz` (mandarem, worn edge), `zx....` (muitas, smeared), `ec..` and the large sign after it (the clear copy has 'os Fran.zes'), a blot on m0025 l. 15 - blocker: illegible; at 1060 px, the only size DigitArq serves
- letter 13: 4 more groups that are not counted, `eiygulaeos` (composiçam) and `fabEatct` (defirir), three signs from the word; `ecrro.ur|ro.` (cessaçam), not in the clear copy; `aintinur` (intentos), where the clear copy has 'segredos' - blocker: needs-physical-access; also the 15 groups with a doubtful sign that are counted from the clear copy (`recount_l13/words_l13.tsv`, marked ?)
- letter 49 (m0068): 21 holes, the largest the list of goods on ll. 11-12 - blocker: illegible; single unclear signs at 1060 px, no clear copy anywhere in the volume
- letter 44 (m0066): 6 holes ('Münster' written without its n, the Infante formula, 'importância') - blocker: illegible; faint and crossed by descenders at 1060 px; no clear copy
- letter 56: one word, 'de' (uyx, one extra sign) - blocker: illegible; one sign not resolved at 1060 px (m0276 gives 'de')
- letter 153, 5 holes with a value found in this letter only (do: v = d; alguma: v = l; pessoa: t = p; que, advertir: Z = e) - blocker: too-short; 32 words, and the two short siblings (m0179, m0190) give no second occurrence of these values: m0190 l. 18, the only stretch of them not aligned before, was re-read at 4-6x on 20 Dec 2026 against m0276 (`m0190_l18_cipher.txt`, `sysB_siblings.txt`) and gives none; the volume holds no other alphabet-B text
- letter 153, 8 holes with an extra, wrong or transposed sign (prezado, e das, infantes, comunicareis nem, confiareis, tenho) - blocker: needs-physical-access; as for letters 9 and 13, whether each sign is the scribe's slip or a misreading at 1060 px needs a better image from ANTT

## Escalation
- [x] siblings: the whole volume swept (289 scans, 27 Oct); alphabet-B siblings m0179 and m0190 used (20 Dec: m0190 l. 18 re-read at 4-6x and aligned with m0276's clear text, no new value); letter 8's cipher and clear paper used for alphabet A; 20 Dec: letters 42-48 on m0064-m0067 and 57-58 on m0085 checked for cipher (none but one blot in letter 43)
- [x] clear-pages: 'Papel junto' (letter 8), clear copy (letter 9), 'Carta inclusa' (letter 13, aligned for run D as well; copied again 31 Dec from m0025-m0026) and the list of deciphered passages (m0276; 20 Dec: its 'Carta 54' entry is letter 56's passage); 'Carta Decifrada' pages checked, they are received letters
- [x] known-keys: alphabet A and every shift of it tried on letter 153 (does not fit); 20 Dec: alphabet B tried on letter 56 (fits, m0276 confirms), alphabet A on letter 56 (nothing)
- [x] print: Laranjo Coelho's 1940-42 edition (Cartas de El-Rei D. João IV ao Conde da Vidigueira) found only as library records (Biblioteca Municipal de Redondo, vol. 1; Arquivo Histórico Militar); no digitised copy found on 20 Dec 2026 either; whether it prints the cipher passages needs a library copy
- [x] key-rebuild: alphabet B rebuilt from m0276 against m0179/m0190, extended from letter 153's own context; 20 Dec: l = o, S = q, Z = e added from letter 153 and Dudout's transcription, and the second values written into KEY_B_ALT
- [x] retry: 20 Dec: every cipher group of the six letters re-read on autocontrast crops at 3-12x (letter 13 run D, letters 44, 49, 56 transcribed in full; letter 153 checked against Dudout's transcription) and recounted strictly; 31 Dec: letter 13 copied again blind from the scans at 4-9x and recounted

## Transcription doubts
Full lists, one line per sign, are in `transcription_l44.txt`, `transcription_l49.txt` (34 lines) and
`transcription_l56.txt` (DOUBTFUL SIGNS sections), the unit lines of `transcription_l13.txt` run D, and the NOTES
lines of `transcription_l09.txt`. The ones that decide a count:
- bpmSrxn (l153 L7) - read: seven signs, the fourth the long-s sign (q); checked: image (m0157 crop 4x), decode (marquês), transcription (Dudout 'bpmſrxn'); the 27 Oct 'bpmvxn' missed a sign
- pn SvZ vln on|cE (l153 L7b-L8) - read: as Dudout divides it; checked: image (4x), decode ('as que vos tsho'), transcription (Dudout); 'on|cE' does not give 'tenho', hole
- puvZmofm (l153 L8b) - read: fourth sign Z, not z (f); checked: image (4x), decode ('aduertir' with Z = e), transcription (Dudout 'puvꝛmofm'); Z = e attested here only, hole
- zfacE (l153 L5) - read: zfacE, written 'zfoeE' by both transcribers; checked: image (2x, the B signs for l and h look like o and e), decode (filho), transcription (m0179 and m0190 zfacE); counted read
- qEbzofmxfn (l153 L6) - read: z-o-f as written; checked: image, decode ('comfaireis'), transcription (Dudout the same); transposed, hole
- Ezzfgfpa (l56 L3) - read: first sign the looped E, not ⊕; checked: image (12x), decode (official), contemporary decipherment (m0276); the 27 Oct ⊕ withdrawn
- uyx (l56 L3) - read: an extra descending sign between u and x; checked: image (9x), decode ('dYe'), contemporary decipherment ('de'); hole
- Zxvnct (l44 L3) - read: six signs, no n; checked: image (9x), decode ('muster'); hole
- tcaiu, sxarnoferno, Eut (l13 D05, D07, D01) - read: as written here; checked: image (blind copy 31 Dec, 4x), decode (reino, quista desta, for), transcription (against that of 20 Dec, *tcaic*, *fovno*, *Eet*, withdrawn), clear copy
- zx.... (l13 B07) - read: z x, then a smear at the edge; checked: image (9x), decode ('mu'), transcription (20 Dec *zxanor*, not on the scan); hole
- xc, eux (l13 D13, D23, D09, D19) - read: x, where the word wants z; checked: image (4x), decode ('ue', 'cou'), transcription (both copies x), clear copy; counted from the copy only
- zox, zxanc, gtoncifcrner, sxctot (l9, runs 1-2) - read: as written (o or c where the copy wants c or u); checked: image (m0020, whole page at 1x), decode, clear copy (m0021); since 31 Dec counted from the copy only, except zox, which stays open

## Maintainer decisions, 20 Dec 2026
- The target is catalogue 380's six DigitArq-flagged letters (9, 13, 44, 49, 56, 153). The other cipher passages of the volume (letter 8, Cartas 59, 60, 82, 187, 212, m0089) are siblings with contemporary decipherments or outside the six; they are recorded, not counted.
- Strict count by words of the cipher only. A word is read when the key gives it from the signs as transcribed, allowing the hand's look-alikes (c/e, o/a/u, r/x, t/z, x/z, u/v, m/n minims) and the key's homophones. A word the scribe miswrote (a letter missing, added, transposed or wrong beyond those look-alikes) is a hole even where the clear copy beside it gives the word: the conservative reading of "corrected words are holes" (README Conventions, open-avenues tier) against "or the plain text beside it does" (19 Nov 2026).
- Units: one cipher group as written is one word, a group carried over a line end is one, groups the scribe ran together are one (as the 27 Oct counts did with split()); letter 153 is counted by the words of its reading, as on 27 Oct.
- Alphabet B: a second value of a label counts as key-given only where m0276's clear text fixes it in a sibling (casamento: o = a, t = s; principe: t = i; sobre: q = b). Values attested in letter 153 alone (v = d, v = l, t = p, Z = e) make holes. S = q is taken as key-given because the clear text of the same letter names the Marquês de Cascais.
- Letter 153's 'zfoeE' is transcribed zfacE (a misreading of two look-alike B signs, settled by the decode and both siblings), so 'filho' is read.
- Letter 56 meets the short-text floor (4 cipher words, 1 hole) and is classed read; m0276 is its contemporary decipherment, so the hole 'de' is not filled from it.
- (Superseded 31 Dec 2026 by the new copy.) Letter 13 run D's holes are counted one per cipher group as transcribed; where the Carta inclusa suggests a reading it is given in the unit line with '?', not counted.
- The class stays "read in part" at 79.4%: every gap has an outside blocker (illegible, needs-physical-access, too-short), so the open-avenues tier (80%) is not claimed. (31 Dec 2026: 91.3% with the clear copies of letters 9 and 13. The tier is still not claimed: letter 153 is at 59%.)
- The statistical validation (profile outcome.validation) is the 27 Oct run on runs 1-3 and A-C; it was not re-run, as those NORMALISED lines are unchanged. (31 Dec 2026: run again with the new copy of letter 13.)
- Letter 44 is the first 9 Oct 1643 letter on m0066 (ink numbers 42-48 in sequence on m0065-m0067), not the m0068 letter (which is 49).
- Claims review of the page (20 Dec 2026), applied: the meta description, the glance (how the keys were found, the credit, 'kept from everyone but those he had been told to inform'), 'In 1642-43 the cipher is written in ordinary cursive letters (and once more in January 1644)', five lines for letter 153, quotes with their holes as the readings mark them, letter 56 as 'd?e'/'[de]', the hero sample as written (zox? zxanc?). Rejected in part: 'a prisoner since 1641' - no source in the folder gives 1641, so the year is cut and only 'moved de Alemanha a Milão' (the reading) is kept. Cut as not in the sources: the purpose of the Paris mission and 'Prince Teodósio was ten'. Richelieu is named as NOTES and the Carta inclusa give him ('o Card.al', 'a falta do Card.al'), not as cardinal-duke.
- Letter-count of letter 153: 158 letters measured (profile length, `l153_cipher.txt` of 20 Dec); 148 was the 27 Oct transcription the anneals ran on, and both are stated.
- Manster/Munster: m0276 spells 'Manster' (checked on the image 20 Dec); the cipher of letter 56 gives 'munster'. Quotes of m0276 keep 'Manster', the reading keeps 'Munster'.
- Letter 153's 13 holes are split by blocker: the 5 value holes (v = d, v = l, t = p, Z = e) stay too-short; the 8 with extra, wrong or transposed signs take needs-physical-access, the blocker letters 9 and 13 use for the same kind of hole.
- m0190 l. 18 (part of Carta 212, 47 signs) re-read and aligned with m0276: only values already in KEY_B are sure ('por', 'este', 'não', 'mais', 'Pereira'); its two spellings of 'que' (Six, tzx-) do not use letter 153's S v Z, and neither attests a value letter 153 needs. Counted as no new value; letter 153 stays 19/32 and the total 508/640. Every gap is still blocked from outside (no further alphabet-B text in the volume; the scribal holes need a better image), so the Status stays read in part rather than in progress.

## Letter 13 copied again (31 Dec 2026)

Brice Dudout reported that the transcription of letter 13 departs from the scan (`dudout/count-3112/README.md`). That was right.

- **Images opened:** DigitArq file ids 21319580 (m0024), 21319569 (m0025), 21319577 (m0026), one curl request each, no block. Not kept in the repository.
- **Blind copy:** `blind_l13_2026-12-31.txt`, SHA-256 `c7eb65f0dc135e29f6360a9a1f801dcb209d1e7a9bcc529c9ca924c6bb9ddc8a`, made at 4-9x before the older copy, the key or the reading was opened. The reader had seen the first twelve lines of the clear copy, which stand on m0025 itself. One AI reader; no person has checked it.
- **Settling:** the places where the two copies differ were looked at again at 6-10x (not blind). The list is in `transcription_l13.txt`. All four places in his table are confirmed, and also his remark on the clear copy (*discordias*); `clearcopy_l13.txt` was made again from the scan.
- **What changed in the sense:** m0024 ends "para lhe averem de [defirir]", not "para me advertirdes dele"; Nisa is to penetrate the "[intentos]" of Castile; the phrase "sobre as mais cousas que tendes a cargo" stands once; on m0025 Nisa is to publish that he acts without an answer from the king ("antes publicando que sem ella").
- **Count** (`recount_l13/count_l13.py`): 317 cipher groups; 241 (76.0%) by the key alone; 308 (97.2%) with the clear copy; 9 open. Before: 260 of 328. The rule for the copy is that of letter 9 (`dudout/count-3112/RULE.md`), with one addition: a group with a sign that cannot be read is not counted. The key-alone rule is stricter than on 20 Dec: o for u, t for z and x for z make a hole (with those free it is 253, 79.8%).
- **Class:** 302 of 317 would be the bar. 15 of the 67 words from the copy stand on a group with a doubtful sign; without them the count is 293 (92.4%). The letter therefore stays "read in part" until a second reader has settled these signs or the maintainers decide otherwise.
- **All six letters:** 574 of 629 (91.3%); 489 (77.7%) by the key alone; 559 (88.9%) without the 15 doubtful groups.

## Prior work

- Contemporary: the letter-book carries its own decipherments (clear copies of letters 8, 9 and 13; m0276 for
  Cartas 54 = letter 56's passage, 59, 60, 82, 187, 212). Nothing for letters 44, 49 or 153.
- Printed: *Cartas de El-Rei D. João IV ao Conde da Vidigueira (Marquês de Niza)*, ed. P. M. Laranjo Coelho,
  Academia Portuguesa da História, 1940-42, from Torre do Tombo manuscripts. Not seen; it may print the clear copies.
- Brice Dudout (email, 27 Oct 2026): had rebuilt the key from the volume's own 'papel junto', noted that three of
  the six letters have a clear copy beside them, and that 00153 is the only apparently unpublished piece, in a
  different system. His key was not seen; alphabet A was rebuilt here independently from the same clear copies the
  same day. Alphabet B and the reading of 00153 are new here.
- Brice Dudout, published reading of letter 153 (Europe chiffrée,
  `https://bdudout.github.io/europe-chiffree/en/documents.html#nisa-1644`, 27 Oct 2026; his second email the same
  day): made independently, frozen (SHA-256) before he looked at the reading here. All 26 cipher groups (160 signs):
  124 signs certain, 30 in probable words, 6 extra signs unexplained; about 96%. The two readings agree on P1 and P2.
  He took two corrections from the reading here (the fourth sign of "confiareis" is z, not x; c = h, from "filho",
  giving "tenho") and credits them. He reads the five words left open here (his P3-P4, "… as que vos {tenho} …
  advertir"), 'tenho' from sense (his established text also marks 'Infantes', 'confiareis' and 'alguma' probable). One disagreement, in the clear text before the
  cipher: "entenderá no" (his) against "entende tão no[s]" (here). Checked here on 20 Dec 2026 against m0157: his
  division of P3-P4 and his seven-sign 'marquês' are on the image and taken into `l153_cipher.txt`; on the strict
  count 'as' and 'vos' read with the key, 'que', 'tenho' and 'advertir' stay holes.

## Files

`key.py` (both alphabets; `KEY_B_ALT`), `key_notes.md`, `key_notes_1643.md`; per letter `cipher_l09/l13/l44/l49/l56.txt`
and `l153_cipher.txt` (cipher only, for measurement), `transcription_l09/l13/l44/l49/l56.txt` (with notes, unit
verdicts and doubtful signs), `decryption_*.txt` (unedited key output, `make_decryption.py`), `reading_*.txt`
(strict marks), `translation_*.txt`, `l153_reading.txt` (word table), `clearcopy_l09/l13.txt`, `sysB_siblings.txt`
(volume sweep), `m0190_l18_cipher.txt` (the last alphabet-B run, re-read 20 Dec), `solve153.py`, `solve153b.py`, `solve153c.py` (failed anneals), `make_validation.py` →
`validation.tsv`, `blind_l13_2026-12-31.txt` and `recount_l13/` (letter 13's new copy and count, 31 Dec), `dudout/` (Brice Dudout's reading of letter 153), `profile.json`.

## Letter 00153 read in parallel by Brice Dudout (27 Oct 2026)

Frozen before comparison with this folder; agrees on P1-P2 and reads the open words of P3-P4: "as que vos {tenho} [mandado] advertir". See `dudout/README.md`.

## Letter 9 counted with its clear copy (31 Dec 2026)

By the answer to #4889 (29 Dec 2026) a word that stands in a clear copy of the same message counts as read; this replaces, for letter 9, the decision of 20 Dec that a miswritten word is a hole even where the clear copy gives it. Letter 9: 153 of 158 cipher words (96.8%) by the key or the clear copy on m0021, 135 (85.4%) by the key alone. The six letters together: 526 of 640 (82.2%), 508 by the key alone. The bar is 151 of 158, so the state of letter 9 is now read; the margin is two words. In `reading_l09.txt` and `translation_l09.txt` a word taken from the copy stands in {braces} and an open word in [brackets]. The table at the top keeps the count by the key alone. (Totals before letter 13 was copied again, see the section above.) Letter 13 was not recounted in that pull request. Rule, table, script and limits: `dudout/count-3112/README.md`.

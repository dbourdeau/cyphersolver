# hernandez1876: two telegrams of Governor Pascual M. Hernández, San Luis Potosí, September 1876

Status: **read**. 28 cipher words in two telegrams: 17 straight from the key, 9 with a fault on the form that the clear copy of the time gives, 2 holes (both in the short telegram of 5 September, read under the floor for short texts).

- **s0930** (30 September 1876): 19 cipher words, 10 straight from the key, 9 with a fault on the form (marked) and given by the clear copy of the time on the next page; 0 holes. The clerks of the Ministry of War read it in 1876; their clear copy is p. 82. It leaves out three words that the cipher has (*de* before Cruces and *á Cruces* after *acción*); the key gives them.
- **s0905** (5 September 1876): 9 cipher words, 7 straight from the key, 2 holes (*expedientes*, *Portugal*: one wrong sign each). Read under the floor for short texts (README: under 40 words, at most 2 holes). **From the image alone: 5 of 9** (*que* and *U.* rest on a sign the image leaves as b or t; see Transcription doubts). No clear copy; Escobedo's reply in clear on the same page is not a copy of it. As far as we know nobody read this telegram before us.

The key was taken from s0930 and its clear copy alone, then applied to s0905, so the reading of s0905 rests on a key established independently of it.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [decode.py](decode.py) · [sources](sources.tsv) · Ortega's telegrams of the same weeks, in another key: [ortega1876](../ortega1876/NOTES.md)

## The telegrams

AHSEDENA, Fondo Operaciones Militares, on Memórica México (links and checksums in [sources.tsv](sources.tsv)). Both are the forms of the telegraph office in the Palacio Nacional, Mexico City, on which the clerk wrote out the telegram as it came in.

| Label | Telegram | Page | Cipher words | Straight from the key | Faults given by the clear copy | Holes |
|---|---|---|---|---|---|---|
| s0930 | Hernández, Potosí, 30 Sept 1876, received 1 Oct, 9.30 a.m. | [11287 p. 81](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11287.pdf#page=81); clear copy [p. 82](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11287.pdf#page=82) | 19 | 10 | 9 | 0 |
| s0905 | Governor Pascual M. Hernández, Potosí, 5 Sept 1876, received 5.15 p.m. | [10843 p. 10](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10843.pdf#page=10) | 9 | 7 (5 from the image alone) | none (no clear copy) | 2 |

Only the words in cipher are counted (README, Conventions). In s0930 the lone *y* between *derrotado* and *muerto* is written as itself among the cipher letters; it is not in any pair of the key and is treated as written in clear (not counted).

## What they say

- **s0930:** "Cabrera reports that Ordóñez has been defeated and killed. From Cruces, Plomo reports by the mail that arrived at twelve that Cadena was defeated at Santa Clara, and he has not corrected his news since. I do not know how to explain this. Remember that from the place where the action is said to have taken place it is less far to Cruces than to Zacatecas. I have just learned from the Jefe Político of Salinas that the news from Cruces and the defeat of Cadena are true."
- **s0905:** "By Friday's stagecoach come files of senator, which I am sending you by way of Portugal." Escobedo answered in clear on the same form: "Ent.o de su parte en cifras. Sírvase U. comunicar por esta vía á Rincón, diciéndole que se venga" (received your report in cipher; please tell Rincón by this channel to come).

## What was happening

From the documents: Pascual M. Hernández signs s0905 as governor ("C. Gobr."), at Potosí (San Luis Potosí). Both telegrams go to the Minister of War, whose answers on the forms are signed Escobedo (Gen. Mariano Escobedo). The news of 30 September is military: a defeat and death of one Ordóñez reported by Cabrera, and a report from Cruces, by one Plomo, that Cadena was defeated at Santa Clara, which the Jefe Político of Salinas confirmed.

Our inferences, not from these files: 1876 is the year of the revolt of Tuxtepec against President Lerdo de Tejada, in whose government Escobedo was Minister of War (general knowledge). *Cadena* is probably Gen. Trinidad García de la Cadena of Zacatecas, and Salinas probably Salinas del Peñón Blanco, in the north-west of San Luis Potosí on the road to Zacatecas; we have not checked either against a source. *Portugal* in s0905 is a person: this repository's hunt of 23 Dec 2026 lists a "Portugal" key among the 1876 keys of these files. Who Cabrera, Ordóñez, Plomo and Rincón were, and where Cruces and Santa Clara are, we have not established.

## How the cipher works

Simple substitution by reciprocal pairs: the letters of each pair stand for each other (a and h, d and e, o and x, i and ll, n and j, t and c, s and ñ, r and f, q and m, u and b, g and l), and p, z and y stand for themselves. The encipherer wrote the letters of the cipher one by one, without word breaks; the telegraph clerk in Mexico City wrote them out as received.

Worked line (s0930, the last cipher passage): `h z h t h c d t h ñ`: h = a, z = z, h = a, t = c, h = a, c = t, d = e, t = c, h = a, ñ = s, so *á Zacatecas*.

Reciprocal alphabets of this kind were in use in the same files in 1876: [bandala1876](../bandala1876/NOTES.md) (Bandala, Querétaro, 3 Nov 1876, read by warrofua) has eleven pairs, but not these; Ortega's key ([ortega1876](../ortega1876/NOTES.md)) is another set of pairs. The other 1876 telegrams of these files read in this repository use other systems: a 5x5 square ([cervantes1876](../cervantes1876/NOTES.md), [escobedo1876](../escobedo1876/NOTES.md)), numbers ([fuero1876](../fuero1876/NOTES.md)) and signs with figures ([carrillo1876](../carrillo1876/NOTES.md)).

## How the key was established

The clear copy of s0930 (p. 82) gives the plain text of every cipher passage but two short ones. Setting the cipher letters of s0930 against it gives all fourteen pairs of [key.tsv](key.tsv); the evidence column names the words. Four pairs are seen both ways inside s0930 (d/e, c/t, g/l, s/ñ), which shows the alphabet is reciprocal; x for o is taken from that. The three words the clear copy leaves out (*de*, *á Cruces*) come out of the key unaided.

Then the key was applied to s0905, unchanged. It gives *de senador que mando a U.* and *de* exactly, and *expedienten* and *portugan* with one wrong sign each (below). The values used in s0905 all occur in s0930.

The 5 September telegram had been read before, on 26 Dec 2026, by us, from its own nine words with a key recovered from them alone (the same pairs); that earlier key rested on s0905 itself. The telegram of 30 September with its clear copy is what makes the key independent.

`docs/_validate.py` (es-modern letter model): s0930 and s0905 together give 99 read signs of 19 types, 80 letters: reading -2.422 against random keys -6.651 (z 4.6) and shuffled refits -3.163 (max -2.970); the annealer on the real cipher text reaches -2.179, above the reading, so the verdict is **underdetermined**: on 80 letters the letter model cannot tell the reading from a fitted key. The reading rests on the clear copy of the time, not on that test. Pairs file: [validation.tsv](validation.tsv) (holes and words whose letters do not line up with the signs are left unread).

## Faults on the forms

### s0930: nine words given by the clear copy

The same telegram has *a* as h five times (*á* twice, before Cruces and before Zacatecas, and the three a of *Zacatecas*), as the key has it, and as p ten times (once in each *derrotado*, *lugar* and *acción*, twice in each of *Cadena*, *Santa* and *Clara*). In s0905 *a* is always h (*senador*, *mando*, *a*, *Portugal*). A hypothesis of ours, not tested further: the telegraph of the time used American Morse, in which h is four dots and p five, so a p for h is an easy error of the receiving clerk. The same code has c as two dots, a space and a dot, and r as a dot, a space and two dots, which would explain a c written as r or as c and r joined (below).

| Word | Signs | Key output | What the image shows |
|---|---|---|---|
| derrotado (first) | e d f f x c r p e x | derrotfpdo | t is written c with r joined to it in one stroke; a is p |
| muerto | q b c r x | mutfo | e and r (d f) are missing; t written c r as above |
| derrotado (second) | e d f f x r p e x | derrofpdo | t is a plain r here; a is p |
| Cadena | t p e d j p | cpdenp | both a are p |
| Santa | ñ p j c r p | spntfp | t written c r; both a are p |
| Clara | t g p f p (f) (p) | clprp | both a are p; the last two signs repeat f p (marked superfluous in the transcription) |
| tuvo | c b c r p x | tutfpo | where v should be, the form has c r p (no v occurs elsewhere in either telegram, so the key has no value for v) |
| lugar | g b l p f | lugpr | a is p |
| acción | p t t ll x j | pccion | a is p |

*Plomo* is written `(p) p g x q x`: the p is doubled; with one p set aside the key gives *plomo*, so the word is counted straight from the key (the doubled p is marked superfluous in the transcription, as in csatreasury1864).

### s0905: two holes

| Word | Signs | Key output | What the image shows |
|---|---|---|---|
| expedientes | d o p d e ll d j c d j | expedienten | the last sign is a clear j (n); s needs ñ. Signs 8 and 9 are doubtful (below) |
| Portugal | p x f c b l h j | portugan | the last sign is a clear j (n); l needs g. Sign 4 is doubtful (below) |

Both are holes: there is no clear copy, and a wrong sign is not a doubtful shape. Between *que* and *mando* the form has one more sign, t, that no word needs (marked superfluous in the transcription; with t = c it would give *quec mando*).

## Transcription doubts

s0905 was copied blind on 26 Dec 2026 by an agent that had not decoded it, with every shape the image allows for each doubtful sign written before decoding (output kept in our project files). Those alternatives are used here:

- *expedientes*, sign 8: j or f (the long stroke of the g of *llegan* in the line above crosses it). j gives n. Sign 9: c or e; c gives t.
- *que*, sign 2: b or t (an open b; the top may be the descender from the line above). b gives u; t gives *qce*.
- *U.*: b or t. b gives u (*a U.*, "to you"); t gives *a c*.
- *Portugal*, sign 4: c or e (a c with a loop). c gives t.

Under the project's context rule (a doubtful sign counts as read when the image limits it to a few shapes written down before decoding, the key was established independently of the passage, and only one shape makes sense), *que* and *U.* count as read; the transcription carries the shape that makes sense. From the image alone they are not counted: **5 of 9** straight from the key. The repository's own standard ("Doubtful signs are checked, not carried", README, 20 Nov 2026) accepts the decoded text as one of the checks of a doubtful sign; whether such signs count toward "read" is the maintainers' call. *expedientes* and *Portugal* are holes either way.

s0930 was copied by one agent at 1.6 to 2.8 times the 2,200-pixel rendering, after the clear copy had been read, so it is not a blind copy. The places where a shape could be read two ways: the joined c r (four times; given as two signs), g or q (*Plomo* sign 3, *lugar* sign 1, *Clara* sign 2; g in each), t or f in *Clara* (sign 1 crossed t, signs 4 and 6 long f), j or f in *Cadena* sign 5 (j), the cursive s of *Ordoñez* and the cursive z of *Ordoñez* and *Zacatecas*. None changes a count: every word of s0930 is given by the clear copy or by the key. The small marks above some letters on p. 81 are the descenders of the line above, not accents.

## Checks

```
python targets/hernandez1876/decode.py --check     # decryption.txt is the key output; the 11 differences are as declared
python docs/_replay.py hernandez1876 --check       # 28 words: 17 exact, 11 marked, 0 unmarked; reproduces
python docs/_validate.py hernandez1876             # underdetermined (above)
```

## Who read them first

s0930: the clerks of the Ministry of War, 1 October 1876 (clear copy, p. 82); the three words they left out were read by us. s0905: us (Andrew Beling, with AI agents), 26-27 Dec 2026; no earlier reading found. This repository's hunt of 23 Dec 2026 lists s0930 with its clear copy among the held items ("Governor Pascual M. Hernández, San Luis Potosí, letter cipher, August-October 1876": `research/hunt_2026-12-23/mexico/held.json`), with p. 174 of the same file and six more telegrams in the same key matched by eye and not written out; it did not write out the key or a reading. Nothing else on these telegrams was found in this repository (gh search code and pull requests for Hernández, Potosí, 10843, 11287, Saltillo, Escobedo and the 1876 AHSEDENA folders, 27 Dec 2026; the catalogue has no entry for them).

## Remaining gaps

- **expedientes** and **Portugal** (s0905): one wrong sign each on the form. No clear copy of s0905 is in exp. 10843. A copy of the telegram as sent from Potosí (the governor's copybook, Archivo Histórico del Estado de San Luis Potosí) or a decipherment in another file of the Ministry would settle them. Blocker: needs a record not online.
- **The rest of Hernández's telegrams in this key** (11287 p. 174, 7 Sept 1876; and, by the hunt of 23 Dec, exp. 11522 pp. 118, 184, 195, 216, exp. 11640 p. 161, exp. 11641 p. 145): not in this folder. They are on Memórica and workable by us; they belong with this folder and should be added before it is posted.
- Who the people and places of s0930 are (Cabrera, Ordóñez, Plomo, Cruces, Santa Clara) is not established; not a gap in the reading.

## Escalation

Clear pages: the clear copy of s0930 used for the key; Escobedo's reply on s0905 checked (it is not a copy). Siblings: s0930 gives the key for s0905. Known keys: bandala1876 and ortega1876 are other pairs. Print: none known. Still to do: the other telegrams in this key listed under Remaining gaps.

## Credits

s0930 read at the time by the clerks of the Ministry of War. Found, transcribed, key written out and checked, s0905 read, by Andrew Beling, with AI agents (Claude Opus 5.5 agents of 26-27 Dec 2026: the AHSEDENA search, the blind copy of s0905, this folder). The hunt of 23 Dec 2026 in this repository listed s0930 and its clear copy first. No person has checked the images or the reading.

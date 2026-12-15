# Charles V to Ferrante Gonzaga, 11 August 1542: every place where the reading leaves the key

Checked on 7 November 2026 on the Estense scans at full size (3,000 by 4,200 pixels), enlarged two to four times. The six places p1.04, p1.10, p1.12, p1.16, p1.18 and p1.19 were looked at again on the Estense scans on 14 December 2026 by minimumnz (with Gemini 4 Neon, an AI check, no person; issue #2295): the signs agree with the table below. The doubts are about the writer's spelling, so none is settled by it.

Each row gives the place, what the signs give under `key.tsv`, what was tried, and the result. The letter model is an order-5 letter model built from *Don Quijote*. It scores the letters around the place, and it knows nothing of grammar. So it is a weak test, and the rows say when it disagrees with the sense.

## Read from the key

These places read without a mark. The key gives them, or the scan settled them.

| Place | Signs | Key gives | Reading | What settled it |
| --- | --- | --- | --- | --- |
| p1.12, p1.21, p1.31, p2.15 | g^6 I^2 o, and g^6 S^7 o | caber | haver | The digit on g is a clear 6 on all four, not a 1. g with 6 occurs only in these four words, and every one needs "ha": "como quiera que se pueda haver", "no se puede haver de presente ninguna ayuda", "donde mayor necesidad podrá haver", "para haver otro assiento". No cipher word of the letter needs "ca". So `key.tsv` gives g with 6 as "ha". The letter model prefers "caber" on letters alone. |
| all 13 uses of s | s with no digit | (doubling) | desse, desse, señaladamente, dessa, necessaria, allá, della, Perpiñán, Navarra, assiento, querríamos, sucediesse, and [?allí] | s is one sign for the four doubled consonants (ss, ll, rr, ñ) and gives no letter of its own; the word supplies it. In 10 uses only one of the four makes a word. In p1.15 (dessa infantería) and p1.25 (della fuere menester, row below) ss and ll both make a word and the syntax chooses. p1.10 is the doubtful [?allí] (row below). Listed 10 Dec 2026 after the audit note of issue #1444. |
| p1.14, p1.31 | c with no digit at a syllable end | seguridal, necesidal, polra | seguridad, necesidad, podrá | c with no digit is l elsewhere, and d at the end of a syllable in all three places. `key.tsv` says so. The table has no other sign for a d without a vowel. |
| p1.25 | x^2 s y | de=a | della | The sign s gives ss, ll, rr or ñ. "dessa" needs a noun after it, and none follows. The letter model also prefers "della" (-1.50 against -1.82 per letter). |
| p2.07 | q^6 S^6 s y | naba=a | Navarra | The sign s gives rr. |
| p2.10 | x z n D t^6 z^1 | lannuilara | la Anguillara | One sign differs from "Anguillara": z with no digit, which gives n, stands where g is wanted. Capasso (1906), pp. 387 and 409, has the Emperor pressing Gonzaga to pay the Count of Anguillara for his galleys in 1542. The old guess "Novellara" did not fit the signs. |
| p2.11 | f C z^3 E a^1 f | scriptas | (están ya) scriptas | The clause that was open now reads from the key: "por las consideraciones que están ya scriptas". |
| p2.14 | end of line | (no sign) | es | The enlarged scan shows one more sign at the end of the line, f, which the transcription had missed. So "porque se entiende que es solicitado" reads from the key. |
| p2.15, p2.16 | end of p2.15, start of p2.16 | que cediesse | que sucediesse | The enlarged scan shows one more sign at the end of p2.15: b with 0, "su". So the key gives "lo qual no querríamos que sucediesse", which we would not want to happen. The reading "se diesse" needed a sign that is not there, and "cediesse" left a syllable out. |
| p1.05, p2.11 | doubled syllables | entretenernimiento, connsideraciones | entretenimiento, consideraciones | The writer wrote a syllable or a letter twice. The word is certain. |

## Still marked in the reading

| Place | Signs | Key gives | Reading | What was tried | Result |
| --- | --- | --- | --- | --- | --- |
| p1.04 | f r z^1 x x^2 f | rrandes | [g]randes | The scan shows the sign r, then r with the vowel a. No sign of the table gives g without a vowel. The letter model scores "grandes" far above "rrandes" (-1.84 against -2.53). | Supplied g, marked. |
| p1.10 | x^2 c y s D | dela=i | de [?allí] | "de allí" drops the l; "della, y" needs the signs in another order; "de la, assí como" was also tried. The letter model does not choose: -1.80 to -1.82 for all three. | Doubtful, marked. |
| p1.16 | a^2 x | ten | t[a]n | The digit on a is a clear 2 on the scan. "que es tan necessaria" needs 1. The letter model prefers "tan" (-1.94 against -2.25). | Supplied a, marked. |
| p1.18 | h c d^2 | elpedientes | e[x]pedientes | The scan shows c, which is l. The table has no sign for x. | Supplied x, marked. |
| p1.19 | f C z^2 S^8 c | screbil | [?screbir] | The last sign is a clear c, which is l. "escrebir", to write, is the sense. The letter model prefers "screbir" (-2.15 against -2.26). | Doubtful, marked. |
| p2.07 | y n^2 q^6 I^1 x | amenaban | amena[ça]van | The scan shows no sign between na and ba. The writer left out a syllable. | Supplied ça, marked. |
| p2.18, clear | | | Duplicada a [?xj] de agosto | The day is written over a blot. It looks like x and v or x and j. The back says "duplicada de xj de Agosto". | Doubtful, marked. |

## Counts

The cipher passages hold 246 words. Six are marked: [g]randes, [?allí], t[a]n, e[x]pedientes, [?screbir] and amena[ça]van. So 240 of 246 words read, 97.6%.

The value g with 6 = "ha" is an inference from its uses. Without it, the four "haver" would be marked as well. Then 236 of 246 words read, 95.9%.

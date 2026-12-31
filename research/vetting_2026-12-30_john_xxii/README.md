# Vetting, the cipher documents of Pope John XXII, 1316-1334 (30 Dec 2026)

Asked for by Daniel Bourdeau; done with Claude. The lead is row 1 of `sweep_2026-12-30_chanceries_print` (draft PR #5274): Vatican Archive, A.A. Arm. C 1163-1174 and 1191.

**Not settled. Bock's article of 1934 is still unread, and no unread ciphertext was reached, so nothing was solved here.** What the check found makes it unlikely
that these are thirteen unread letters. A bundle in the same series (Arm. C fasc. 78, eleven of whose pieces are described in print) holds mostly *keys* and instructions
for simple ciphers, and it is probably the same material. One piece there may be a real letter in cipher, never printed; its key is in print.

## The bundle printed in 1894 and 1906

Th. v. Sickel, "Geheimschrift", MIÖG 15 (1894) 372-373, and A. Meister, *Die Geheimschrift im Dienste der päpstlichen Kurie* (Paderborn 1906) pp. 5-21, describe the old
cipher papers of "Arm. C fasc. 78". Meister pp. 11, 15 and 17-20 were read on the page images, the rest in the OCR text.

| Fasc. 78 no. | What it is | Date given by Meister | In print |
|---|---|---|---|
| 1 | Instruction: vowels and consonants reversed, m by a sign | 15th c. | Whole, with sample and solution (Sickel; Meister p. 18) |
| 2 | List of cover names and, says Meister, "ein chiffriertes Schreiben" dated 3 March, no year, addressed to the pope | 15th c. | Cover names only (p. 19). **The letter is not printed** |
| 3 | Bishop Nicholas of Nola, cover names | 1338-1340 | Yes (p. 8) |
| 4 | Letter to archdeacon Bernardus Stephani explaining four ways of secret writing, with samples | 15th c. | Yes (p. 20) |
| 5 | Letters for names: the pope, Petrus Dueza, Robert Baldok, the king of Bohemia | Time of John XXII | Yes (p. 11) |
| 6 | Signs for vowels, for one Cacellolus | 14th c. | Yes (p. 13) |
| 7 | Johannes Rigaldi, clerk of Cahors: next consonant for each vowel | 14th c. | With sample and solution (p. 15) |
| 8 | Vowels by h k l m n | 15th c. | With sample and solution (p. 17) |
| 10 | Signs for vowels, for the nuncio Poncius Stephani in Tuscany | not dated separately | Yes (p. 14) |
| 11 | Cover names for Lombard cities | later 15th c. | Yes (p. 11) |
| 13 | a e i o u by b d p g q, both ways, and the cover names of no. 2; addressed to the pope, dated 15 April, no year | 15th c. | Key (pp. 17-19) |

No. 9 is a seal and not a cipher. We found no description of no. 12. The Viterbo instruction of 1326/27 (Arm. D fasc. 2, printed p. 6) is a list of cover names from the same circle; it was missing in 1904.
Meister's plates I-V are of another book, the letters of Petrus de Gratia, 1363-64.

`check_samples.py` applies the printed keys to the printed samples of nos. 1, 7 and 8: they agree. It also fits a clear text to the sample of no. 4, for which Meister prints none
("in Cristo santissimo patri et domino suo"); the rule stands beside it in the letter, so this is no decipherment of an unknown text.

## Why this is probably the material Bock meant

This is our inference. No source seen gives the old and the new numbers together.

1. **Bernardus Stephani**, to whom no. 4 is addressed, was John XXII's confidant for foreign affairs and handled his secret letters (Bock, QFIAB 31, 1941, pp. 58-59, 81-82 and index). If he is the same man, Meister's 15th century is a hundred years too late.
2. **The key of no. 13 is ascribed to John XXII today.** Th. Frenz, *Die geheime Nachricht* (Passau lecture, 2014 with additions to 2025, chapter 1) gives "Papst Johannes XXII." exactly a e i o u = b d p g q. He names no source at that place; his *Lexikon der Papstdiplomatik* cites Bock 1934.
3. **The cover names of nos. 2 and 13** (legates of Lombardy and Tuscany, the king of Bohemia, "dominus Fredericus" beside a separate "rex Sicilie", the Genoese outside the city) suit the 1320s and early 1330s better than the 15th century. This rests on general knowledge, not on a source opened here.
4. Bock says his article "nimmt die Einordnung der chiffrierten Dokumente ... vor" (QFIAB 31 p. 90), that is, it places or dates them. That suits a corrected dating of known pieces.
5. The numbers are close: thirteen new shelfmarks, and thirteen old pieces by Meister's count (p. 5 note 2). One of his thirteen is the seal, so the match is not exact.

## Is anything unread?

- **No. 2 is the only candidate seen.** Sickel describes the same large parchment differently, as a list of names "first in cipher, then in clear" in the system of no. 1. So Meister's "letter" may be no more than that. If it is a letter,
  the printed key of no. 1 should read it: a key look-up, not a cipher to break.
- Whether 1163-1174 and 1191 include letters outside the old bundle is not known. Bock wrote in 1941 that he had shown "solche Briefe in manu occulta" to exist under John XXII, so there may be some.
- Mercati's publication of drafts in the pope's own hand was not identified: Bock gives no title there.

## Sources tried

| Source | Result |
|---|---|
| Römische Quartalschrift, roemischequartalschrift.digitheo.de | Not reached: connection reset or 503, seven tries. A web search lists the article in issue 42, 3/4 (/ojs/index.php/rq/issue/view/5060) |
| archive.org, Römische Quartalschrift | Volumes found to 1915 and vol. 56 (1961) only; not vol. 42 |
| archive.org: QFIAB 31, Meister 1906, MIÖG 15 | Read (relevant parts) |
| Frenz, lecture, Lexikon and bibliography (www.geku.uni-passau.de, allowed on 30 Dec 2026) | Read. The lecture leaves out its picture of a John XXII cipher letter for copyright reasons |
| perspectivia.net (allowed on 30 Dec 2026): Bock's study of John XXII's trials | Not reached: connection reset or name not found, seven tries |
| QFIAB 28 and 29, Bock on the secret registers | Not found on archive.org under that title; not read |
| DECODE: Johannes XXII, Giovanni XXII, Avignon, Arm. C, C 1173, C 1165, Bock, Poujet, A.A. Arm | No record of these documents. Avignon gives only Lavinde's keys of 1379 (R23, R202-R204) |
| Tomokiyo: blog search for "John XXII", bibliography page, unsolved.htm | No hit |
| Lasry's lists | Not opened |
| Google Books API | 429 on the first request; stopped |
| Web searches, nine | No decipherment named; citations of Bock 1934 only |

## What would settle it

**F. Bock, "Die Geheimschrift in der Kanzlei Johanns XXII. Eine diplomatische Studie", Römische Quartalschrift 42 (1934), pp. 279-303, with its plates of C 1173 and C 1165.** A PDF or phone photographs of the 25 pages and the plates are enough.
Look first for a table of old and new numbers, and for any printed clear text. If Bock does not print it, the next thing to order is an image of the piece Meister calls Arm. C fasc. 78 no. 2.

`vetting.json` holds the record for the lead, verdict pending. It was not written into `leads.json`: the lead is not merged.

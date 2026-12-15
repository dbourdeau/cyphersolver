# Le Figaro, two Portuguese numeric notices, 1900 (catalogue 6151 and 6152)

Status: read (14 Dec 2026), from an existing decipherment: Daniel Navarro Leiva published the key and both readings on 10 Dec 2026; David Oranchak sent the same key, recovered from the ciphertext alone, independently and later (issues #2313 and #2314, which said none was known). 10 of 10 cipher words read, no hole, 58 letters; key state: recovered for the 14 signs that occur.

## The notices

Two unheaded, unsigned notices in the *Correspondances personnelles* column of *Le Figaro*, indexed by Didier Müller under "not decrypted":

| Catalogue | Print | Date | Reading |
|---|---|---|---|
| 6151 | [19000625-2](https://www.apprendre-en-ligne.net/crypto/Figaro/1900/19000625-2.jpg) | 25 Jun 1900 as catalogued (Müller's file name); Navarro Leiva titles it Tuesday 26 Jun | *Nada encontrei, estou immensamente triste.* ("I found nothing, I am immensely sad.") |
| 6152 | [19000715](https://www.apprendre-en-ligne.net/crypto/Figaro/1900/19000715.jpg) | 15 Jul 1900 (a Sunday) | *Leia carta amanhã no Matin.* ("Read the letter tomorrow in Le Matin.") |

25 Jun 1900 was a Monday and 26 Jun a Tuesday; the day of the issue was not checked on Gallica (it refuses scripts), so a page must not state either date as checked. *Matin* is read as the daily *Le Matin*: that the writer announces the next message in another paper is the reader's inference, not evidence, and is not counted.

## The cipher

Each letter is a number, commas join the letters of a word and spaces separate words; the printed full stops fall inside words (6151: `9. 2,1,8,...` is the e of *encontrei*, `9,13,17. 8,6` is *estou*) and are not word breaks or signs. The large bold `2,` at the start of 6151 is the first sign of the text (n of *nada*), not a heading. The 14 signs that occur (`key.tsv`): 1 c, 2 n, 4 i, 5 m, 6 u, 7 a, 8 o, 9 e, 10 r, 13 s, 15 d, 17 t, 21 h, 23 l. The other nine numbers of 1-23 do not occur in the two notices. Nine of the 11 signs of 6152 also occur in 6151, so each notice tests the key of the other. Four signs occur once, each in a word the sense fixes: 15 = d (*nada*), 6 = u (*estou*), 21 = h (*amanha*) and 23 = l (*leia*; Navarro Leiva marks it uncertain, *peia* not being a word). The other ten signs recur in two or more words.

## Prior work and credit

- Daniel Navarro Leiva (`daniel-navarro-leiva`): [Dani-Navarr0/Ciphers, Solved/Le Figaro/1900 Carta family](https://github.com/Dani-Navarr0/Ciphers/tree/a26e6b55a1439d0c56649069308a6ce867f624fa/Solved/Le%20Figaro/1900%20Carta%20family), committed 10 Dec 2026: the same 14-sign key and the same two readings, found by annealing the two notices together (8 of 8 Portuguese passes).
- David Oranchak (`oranchak`): the transcriptions (his punctuation differs from Navarro Leiva's in where the stops after `2,1,8,2` and `9` fall; the stops are outside the cipher), and the same key recovered from the ciphertext alone, independently. Recorded as a check, not as the outcome: the published key came first.
- Catalogue 6151 and 6152 said "no reading located" (vetting of 8 Dec 2026); they were out of date.
- The `folio_note` of catalogue 6151 says the notice "begins 7,15,7,9", leaving out the first sign `2,`.

## Transcription doubts

- 6151, first sign `2,`. read: 2 = n (nada, encontrei twice). checked: image, decode, transcription. The PR review of issues #2313 and #2314 (an AI agent) opened the Müller crop and found Oranchak's transcription equal to the print. The `2,` is large and bold but is the first sign of the text.
- 6151 and 6152, the printed stops. read: not signs. checked: image, decode, transcription. They fall inside words (e|ncontrei, est|ou) and the key reads through them.
- 6152, 23 and 21. read: l (leia) and h (amanha). checked: image, decode, transcription. Single occurrences each (as are 15 and 6, in nada and estou); 21 is forced by *aman?a*, 23 by the only fitting Portuguese word of the form ?eia.

## Remaining gaps

- none: no cipher word is a hole. The key is known only for the 14 signs that occur; the nine numbers that do not occur have no value and no text to give one.

## Escalation

- [x] print: Navarro Leiva's repository found; no printed edition (the notices are in a newspaper personal column).
- [n/a] siblings: the two notices are the only ones of the family found in Müller's index.
- [n/a] clear-pages: newspaper notices.
- [x] known-keys: Navarro Leiva's table equals Oranchak's.

## Reproduction

`python targets/figaro1900carta/replay.py` and `python docs/_replay.py figaro1900carta` from the repository root. The statistical test (`validation.tsv`, `pt-modern`) says "too short": 58 letters.

Each notice is one logical line. In `print.txt` the stops are kept as printed. In `transcription.txt` double brackets group the signs of one word.

Source: gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller's public crops are linked only; none is stored here. No order, login, agreement to special terms or separate reuse permission.

Transcription by David Oranchak with Claude Opus 5.5; compared with the crops, replayed and recounted by the maintainers' PR review (an AI agent). No person has checked a sign against the image.

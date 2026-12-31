# Le Figaro, notices beginning "P5p5" (Lili), October to December 1876 (catalogue 5618, 5619, 5621)

Status: read in full, 30 December 2026. Posted as issue #5424.

Small ads from an unnamed writer to a person called Lili. The first (14 October, 5618) was printed again on 15 October. All 268 signs of the three different texts have a value, and every word is read.

## Texts

**14 and 15 October 1876.** Lili adorée, si le vingt-deux tu vas où tu as été le huit, tâche de m'écrire longuement et laisse tomber ta lettre au milieu du sentier de traverse avant la barrière.

**4 November 1876.** Lili, merci pour ta lettre. Tout mon cœur à toi. Si le douze tu vas là-bas et s'il n'y a que moi dans le sentier avant la barrière, laisse tomber une lettre.

**2 December 1876.** Lili, je te vois souvent, je sais comment tu vas, mais je vais vainement tous les lundis rue du Mail. Tu n'écris ni ne désires aucune lettre. Est-ce que vous ne m'aimez déjà plus ?

English: `translation_en.txt`.

## The cipher

One sign for one sound, 26 signs: letters and the figures 1 to 9. The writer spells by ear and leaves out silent letters: `g8l1` = t-u-v-a = tu vas; `p1u1o53o` = l-a-b-a-r-i-é-r = la barrière; `m g l e1` = j-t-v-ou-a = je te vois. All vowels are figures except `a` (eu) and `e` (ou). The whole key is in `key.tsv`. The key has an order. The vowels follow the alphabet, each with its nasal beside it: 1 a, 2 an, 3 é, 4 in, 5 i, 6 o, 7 on, 8 u, 9 un, then a = eu and e = ou. Among the consonants, related sounds mostly stand side by side: c d = k g, f g = d t, m n = j ch, o p = r l.

Because the text is spelled by ear, a solver that expects ordinary French finds nothing. That was my own first result.

## Why the reading is right

- **Dates.** The writer names the 8th, the 22nd and, in November, the 12th. 8 October, 22 October and 12 November 1876 were all Sundays.
- **The story fits.** On 14 October the writer asks Lili to drop a letter on the path; on 4 November the writer gives thanks for a letter and asks the same again.
- **The key carries over.** Of the 85 signs of the November notice, 82 use signs that already occur in October. Of the 90 signs of the December notice, 85 use signs that occur in October or November. The key was made on all the notices together, so this is a check of consistency, not a blind test.
- **Blind test.** `scripts/autosolve.py` gives a solver only a corpus of French turned into sounds by rough rules, not the key. With spaces kept it finds, from two different starts, 18 of the 26 values, which cover 227 of the 268 characters. On the same signs shuffled it finds 2. With spaces removed it fails (1 of 26).

## Doubtful points

- `4` (in), `n` (ch), `d` (gu) and `9` (un) occur once each. Their values come from the words vingt, tâche, longuement and lundis. The order of the key supports all four: 4 stands beside é, 9 after u, n (ch) after j, d (gu) after k.
- 14 October prints the heading as R and `91nfi3co5o`; 15 October has P and `g1nfi3co5o` (tâche de m'écrire). The second printing corrects the first.
- In the December notice (worn capitals) the enlarged scan gives `MGLE1`, `I3ML3` and `O8F8I15P`. Navarro Leiva has `MGLEJ` and `OSF8I15P`; only the first forms give words (je te vois, rue du Mail).
- By sound, *adorée* could also be *adoré*, so the cipher does not show whether Lili is a woman. *tous les lundis* could also be *tout le lundi* by sound; the sense decides. The change from tu to vous in the last sentence is the writer's.

## Transcription doubts

- 14 October, heading `R5p5` and `91nfi3co5o` - read: `P5p5` and `g1nfi3co5o`, as printed on 15 October; checked: image, decode, the second printing
- 2 December, worn capitals `MGLE1`, `I3ML3` and `O8F8I15P` - read: as given; checked: image (enlarged), decode, Navarro Leiva's transcription (differs: `MGLEJ`, `OSF8I15P`)

## Remaining gaps

None in the texts. The two people are not identified.

## Escalation

- [x] siblings: none. The transcriptions of the 1875 to 1879 notices in Eppie/figaro-ciphers were searched for repeated words of this series; only these four printings match. The neighbour "R. 4," of 4 November 1876 (issue 5277) uses a different cipher.
- [n/a] clear-pages: none known.
- [n/a] known-keys: not needed.
- [x] print: no earlier reading found on 30 December 2026 (Müller lists the notices as not deciphered; Navarro Leiva has them under "Le Figaro Unsolved"; the Eppie collection has transcriptions only; web search, project issues).
- [x] key-rebuild: done.
- [n/a] retry: nothing unread; the worn signs were checked again on enlarged images (see Transcription doubts).

## Files and commands

`cipher.tsv` transcription, `key.tsv` key, `decode.txt` unedited key output, `reading.txt` and `translation_en.txt` texts.

```
python -X utf8 scripts/decode.py > decode.txt
gcc -O2 -o scripts/sub.exe scripts/sub.c -lm
python -X utf8 scripts/phon.py        # needs French books as corpus/fr1.txt ... (see below), not included
python -X utf8 scripts/autosolve.py   # about one minute
```

The books, from Project Gutenberg: fr1.txt = Madame Bovary (no. 14155); fr2.txt = Les misérables Tome I: Fantine (no. 17489); fr3.txt = Les trois mousquetaires (no. 13951); fr4.txt = Le rouge et le noir: chronique du XIXe siècle (no. 798).

Result of `autosolve.py` on 30 December 2026: `results/autosolve.txt`.

## Credit

chikchikchak for the solution; Didier Müller for the scans (<https://www.apprendre-en-ligne.net/crypto/Figaro/1876/>). Navarro Leiva's transcription was compared with ours. Work of 30 December 2026 by an AI agent, Claude Code (Claude Opus 5.6), for chikchikchak. No person has checked it. Text CC BY 4.0, code MIT.

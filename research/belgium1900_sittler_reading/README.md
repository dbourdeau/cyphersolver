# Belgian legation, Peking 1900: two telegrams to the engineer Jadot, read with Sittler's dictionary of 1879

Two telegrams from Maurice Joostens, Belgian minister in Peking, to Jean Jadot, who was building the Peking-Hankow railway: **29 May 1900** (72 units, all looked up) and **8 June 1900** (37 units, one not read). They follow from the identification of George Lasry's "book J" as Sittler's dictionary, proposed separately in `research/belgium1900_sittler/` (pull request #4045).

## Credit and sources

- **George Lasry**, The WWI Cipher Repository: transcriptions, cut into units, separation of the three Belgian books, and four values (0001 *à*, 2206 *de*, 3379 *est*, 6963 *pour*). His pages: [29 May, image 529](https://www.ww1ciphers.com/message/paaa-rz201-18497-img529), [8 June, image 551](https://www.ww1ciphers.com/message/paaa-rz201-18497-img551). Originals: Politisches Archiv des Auswärtigen Amts, RZ 201/18497. We worked from his transcriptions and have not seen the originals. **His transcriptions are linked, not copied.**
- **The book:** F.-J. Sittler, *Dictionnaire abréviatif chiffré*, 4th edition, 1879 ([Google Books](https://books.google.com/books?id=lFZ9RQuvWCMC)). An edition with the same pages would do equally well.

## Method

A unit is AABB: table AA + 1, line BB. No figure is moved and nothing is added or subtracted. Words in clear stand between the units. The book gives infinitives and singulars; the reader supplies the inflection.

## Reading

Square brackets mark what we supplied: small words, endings, punctuation beyond the coded stops, and the unread unit. Verb forms are ours too.

**29 May 1900, to Jadot, Hankow**

> Bouillard est à Changhsintien. Nouvelle [est] arrivée de lui ce matin[, qui] dit être en danger, mais nous avons exigé du gouverneur de Pékin envoi immédiat [de] douze cents soldats, qui doivent être maintenant sur les lieux. Dégât[s] à Changsintien [sont] très grave[s] : hier cinquante rebelles ont incendié gare, grand magasin et traverses ; personne [n']a été tué ni blessé. Ossent est à Paotingfou, où point de danger à ce qu'il paraît. Debrus, Rossignon, Mathieu, Lafrance en sûreté à Pékin. Parrot parti de Pékin ce matin avec huit Européens pour Changsintien, où est sa femme.

*Bouillard is at Changhsintien. News [has] come from him this morning[, which] says he is in danger, but we have demanded of the governor of Peking the immediate dispatch [of] twelve hundred soldiers, who must now be on the spot. Damage at Changsintien [is] very serious: yesterday fifty rebels burned station, large store and sleepers; nobody was killed or wounded. Ossent is at Paotingfou, where there is no danger, it seems. Debrus, Rossignon, Mathieu, Lafrance safe in Peking. Parrot left Peking this morning with eight Europeans for Changsintien, where his wife is.*

**8 June 1900, to Jadot, Shanghai**

> J'espère que [vous] avez reçu à [4429] mon télégramme du deux juin. [J']apprends aujourd'hui pour [la] première fois [qu']un Belge, Balliau, manque. Toujours pas de nouvelle[s d']Ossent et trois compagnons. Je serai heureux [de] vous voir ici le plus tôt possible.

*I hope [you] received at [4429] my telegram of 2 June. [I] learn today for [the] first time [that] a Belgian, Balliau, is missing. Still no news [of] Ossent and three companions. I shall be glad to see you here as soon as possible.*

## Measure

The rule, both criteria and the controls were fixed and hashed before the tables were consulted; the hashes were kept locally, not published. The second telegram was chosen after the first had passed, under the same rules.

| | 29 May | 8 June |
|---|---|---|
| Units | 72 | 37 |
| Outside George Lasry's four values | 60 | 34 |
| Units that fit a connected sentence (threshold 60%) | 60 of 60 | 33 of 34 |
| Mean word frequency (log10), this reading | 1.807 | 1.839 |
| Best of 100 readings with shifted lines | 1.195 | 1.222 |
| Best of 100 readings with exchanged tables | 1.215 | 1.267 |

Frequencies come from the French *Livre jaune* on China, 1899-1900 (machine-read text of the Google scan, SHA-256 `a40748d7…abd6`).

## Agreement with other sources

Found after the reading, and not used for it:

- George Lasry's [list](https://www.ww1ciphers.com/messages/belgian-legation-1900/x-belgian-legation-peking-may-june-1900) has a telegram of **2 June** from Joostens to Jadot (image 542), with Ossent and Astier in clear. The telegram of 8 June speaks of "my telegram of 2 June". (We had seen this list before reading; the link was noticed only afterwards.)
- **Otto Ossent**, engineer, was killed on 31 May 1900 in the retreat of the railway engineers from Paotingfou towards Tientsin, according to the [INHA notice on his son Édouard](https://agorha.inha.fr/ark:/54721/2cb30194-fe8e-456f-adbe-85c4c13d6e4c), which cites Archives nationales, AJ/52/409. On 29 May the telegram has Ossent at Paotingfou; on 8 June there is still no news of him.
- The British minister telegraphed on 2 June that thirty Europeans, mostly Belgians, had fled Paotingfou and that nine were missing (*China No. 3 (1900)*, No. 62).

We found no source for Balliau.

## Reservations

- **4429 is not read.** Table 45, line 29 is blank, among the blank lines at the end of H. The legation may have written in a word of its own, perhaps Hankow, where the telegram of 2 June was addressed. That is a guess; a wrong figure is also possible.
- **Sense was not judged blind.** The reader who counted the fitting units knew which reading was the real one. Only the frequency score is computed.
- **The places in the book were copied once, by eye,** from the online viewer, without accents, by an AI agent. Nobody has collated them.
- **One figure is left over.** In the 29 May transcription a single 6 follows 62676, where George Lasry notes that the last figure is written over. His cut leaves it out, and so do we.
- **One departure from our rule.** We had written that a unit ending in 00 has no entry. The book has a line 00, and 1700 is read there as *compagnon*. Counted as unread, the second telegram gives 32 of 34 and a score of 1.825.
- **Names by sound.** *Balliau* is spelled bal + li + au and *Ossent* os + sans. Ossent stands in clear on 29 May; the spelling of Balliau is uncertain.
- **Seen beforehand:** the 29 May page, the four values, parts of tables 34 and 70, about a hundred entries copied for [figaro1893rmay](../../targets/figaro1893rmay/NOTES.md), and, for the second telegram, the tables used for the first.
- The controls wrap lines at 99 although the book has a line 00, and a blank line scores as an unseen word.

## Earlier work searched, 26 December 2026

This repository, its issues and pull requests; the machine-read *Livre jaune*, *China No. 3 (1900)* and *China No. 1 (1901)*; a few FRUS 1900 documents; the catalogue search of archive.org; two Gutenberg books on 1900; general web searches. None gave these two texts. **Not consulted:** Belgian foreign ministry and railway archives, Belgian newspapers, the Goffinet papers (catalogue 10836), DECODE. A printed or archival copy may exist.

## Files

- `key_values.tsv`: the 88 different units, sorted by number, with place, printed entry and uses in each telegram.
- `book_places.tsv`: the 969 places copied, controls included.
- `check_reading.py`: looks up a telegram from units copied off George Lasry's page, and reruns the measure.

**Next:** four more short telegrams to Jadot are in the same book according to George Lasry, and those to the consulates too, with 2500 added to each unit.

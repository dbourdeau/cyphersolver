# Reading of the cipher passages (post-test key), with English translation

Key: `key/key_posttest.json`. Decode and labels: `reading/READING_table.tsv` (made by `scripts/reading446.py` from
`transcription/transcription_settled_v2.txt` and `reading/labels.json`). Read by an AI agent (Claude Opus 5.5) on
11 Dec 2026; no person has checked it. Polish is given in modern spelling with the diacritics restored; the cipher has
no signs for most diacritics (ą, ę, ó, ś, ż are written a, e, u, s, z; ł and l share one sign; a hook below the line
marks ą twice). The writer's own spellings (sczerze, niszszy, odemnie, pułzłotuwki) are kept where they matter.

Marks: [?] an unread word (hole); a word with ? is a guess, counted as a hole; *italics* a probable word (one sign
doubtful on the image or seen once), counted as not sure; « » clear text written by the writer between the cipher
passages, not cipher. Counts: 141 cipher words; 106 sure (75.2%), 15 probable, 20 holes.

## Page 1 (img33969, the block of 12 lines under "Jeudi 5 heures du soir Dubno")

*Przyjechałam* dzisiaj [?] tutaj, lecz nie miałam czasu wypełnić miłej dla mnie powinności i dotrzymać słowa mojego
tobie, już *tak* dawno danego, żeby nie omijać? okazji? pisania? do ciebie. Nie pisałabym, *en* [?], żeby nie dla
wprawy, bo wiesz, że my tylko [?] [?] piszemy. A ci się? sczerze przyznam, że od wyjazdu naszego? ze Sławuty?,
chociaż się *śmię(ję)?*, ale jednakowo mam żal, jak sobie wspomnę, co wy tam robicie; to mnie? okrutnie smutno.
A propos, powiedziałam ci, że muszę ciebie rozweselić chociażby najsmutniejszym? listem *moim*; więc *dotrzymuję*
obietnicy i zaczynam naszą podróż opisywać, którą proszę «twojej» mamie *przeczytać*.

> I arrived here today [?], but I had no time to fulfil the duty so pleasant to me and to keep my word to you, given so
> long ago, not to miss? an opportunity? of writing? to you. I would not be writing, *en* [?], were it not for practice,
> for you know that we only [?] [?] write. And I will honestly confess to you that since our? departure from Sławuta?,
> although I *laugh?*, I feel the same sorrow when I remember what you are all doing there; it makes me? terribly sad.
> À propos, I told you that I must cheer you up, even with my saddest? letter; so I am keeping my promise and begin to
> describe our journey, which please read to your mother.

## Double page, left (img33971): two runs inside the clear text

«... ze łzami(?) ledwo ich [się / w]» *głowie* *widać* było, tak jak u *Szpasia?*, co to u *Szpasia?* jak półzłotówki.
«enfin nous sommes arrivés à Ostrog»
gdzieśmy zastali starą księżnę? jako? [?] wojewodzinę bracławską? tête à tête z Józefem? Sierakowskim?; czytali oboje
gazety dosyć ... «dobrze nas przyjęła ...»

> ... one could barely see [their] heads, as at Szpaś's(?), where at Szpaś's(?) they are like half-złoty coins.
> «At last we arrived at Ostróg», where we found the old princess? as? [?], the wife of the voivode of Bracław?,
> tête-à-tête with Józef? Sierakowski?; they were both reading the newspapers rather ... «she received us well ...»

## Double page, right: cipher words inside clear Polish

«tylko jeden» stary? «przemierzły» *horodniczy* «dwa razy ...»
> «only one» old(?) «nasty» *horodniczy* (town official) «twice ...»

na *łbie* [?] jak *piec*, *głową* niższy odemnie.
> on his head [?] like a stove, a head shorter than me.

## What the reading rests on
- No registered test passed (see NOTES `## Tests`): the key above was built by reading after both registered rounds
  missed. Its support: (1) the same sign takes the same letter across all its words (each of D, 3, L, E, J, O, Z, G, #,
  i, Q, 8, l, P, S, W, H, K, F and B occurs 10 to 80 times); (2) a prediction stamped before the blind helper classed
  the tall signs: 40 of 43 tall signs fall in the shape class that the reading requires (`test/results/RESULT_tall_prediction.json`);
  (3) the passages read as connected Polish with the clear words around them (Ostróg, "twojej mamie").
- Proper names (Szpaś?, Sierakowski, the Bracław voivode's wife) are not checked against any other source. Sławuta is
  named in the writer's clear Polish under the cipher block of page 1 ("Jakeśmy tylko wyjechali ze Sławuty w karecie"),
  which fits the cipher's "ze Sławuty?" (the key gives "sławwy", so the word stays a hole).

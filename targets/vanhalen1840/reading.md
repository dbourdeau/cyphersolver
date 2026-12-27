# vanhalen1840 - reading of the cipher (Spanish, spelling of the letter)

Marks: plain = certain (every number read directly with key.tsv, no correction); {x} = probable (one number of the
transcription read otherwise, list below); [x] = restored letter (a number supplied). Word division and punctuation
are ours: the cipher has none. Spelling of the letter kept (deve, comboi, caretera with one r, u for v in "ueir").
Runs S1-S6: reading by the key proposer (Claude Fable 5.2), checked against our decoder; S7-S8: reading by a Claude
Opus 5.5 agent of the raw output of the single held-out measurement.

## Reading, run by run (plain context in small capitals is not cipher)

- S1 (COMO EN ESE CASO DEVE =): ve[n]ir a Montblanc fuerza
- S2 (= SUFICIENTE PARA =): {custodiar} dichos caudales.
- S3 (SERIA DE DESEAR QUE V.S. =): se abocase conmigo en
- S4 (= DICHA CIUDAD EL =): once, dado caso de que la
- S5 (= MARCHA POR CERVERA =): del comboi de Barcelona no
- S6 (= NOS DEVIERA PONER PERSONALMENTE =): en contacto antes de
- S7 (= DICHA FECHA SOBRE =): la caretera.
- S8 (... SOBRE LA =): {dichosa} caretera.

## The cipher passage in its sentences

Como en ese caso deve ve[n]ir a Montblanc fuerza suficiente para {custodiar} dichos caudales, seria de desear que V.S.
se abocase conmigo en dicha Ciudad el once, dado caso de que la marcha por Cervera del comboi de Barcelona no nos
deviera poner personalmente en contacto antes de dicha fecha sobre la caretera.

The second passage closes the letter: the last clause of the plain text, whose reading is uncertain at the resolution
of the images (frozen/clair.txt), ends "sobre la" and the cipher gives "{dichosa} caretera".

## Count (30 cipher words)

| class | words | share |
|---|---|---|
| certain | 27 | 90.0% |
| probable | 2 | 6.7% |
| restored | 1 | 3.3% |
| unresolved | 0 | 0% |

- **Read by the README read bar: 27/30 = 90.0%** (a probable word is a guessed word and a restored word a supplied one;
  neither counts as read). Class: read in part. Corrected at integration, 12 Nov 2026; 27/30 became 28/30 on 16 Dec
  2026 (issue #2505) and went back to 27/30 on 18 Dec 2026 after a human check (downgrade): on a second blind sheet
  Brice Dudout read S2 no. 5 as 13, not 3, so {custodiar} needs one number read otherwise again.
- Contributor's count, probable words included: 29/30 = 96.7%. With the restored word: 30/30.
- Probable:
  - {custodiar} (S2 no. 5, training run): transcribed 13 (b, key: *custbdiar*); read 3 (o) for "custodiar". The 13 was read
    again on 18 Dec 2026 by one human reader (blind sheet, rule hashed beforehand, witnesses correct).
  - {dichosa} (S8 no. 4, held out): transcribed 13 (pass 1) or 18 (pass 2) - this was already the doubtful sign of the
    9 Nov sheet; read 19 (h, attested in "dichos", S2). Not one of the confusion classes we declared before the measure
    (3/5, 13/18, 13/3, 8/3, 1/7, omitted number).
- Restored: ve[n]ir (S1): 9.16.20.6 = "ueir"; "venir" needs 9.16.2.20.6, one 2 omitted by the clerk or by us.
- "caretera" (twice) is read letter by letter without correction: one r for rr, a spelling of the letter.

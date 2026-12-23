# Sadoleto, 11 Sep 1482 (Vestigia 1302, DECODE R1105) and 27 Oct 1483 (Vestigia 1404, DECODE R1117)

**Status: decoded, not read. Both pre-registered tests failed.** Contributed by Brice Dudout, working with Claude
(Opus 5.6), 23 Dec 2026. The key is this folder's `key_working.md` (Daniel Bourdeau's project), used unchanged for the
values it gives, with four shape values added. The additions are proposed, not validated.

## What was open
- **V1302**: 13 cipher lines. DECODE marks R1105 "Decrypted", with no text on the public record page. No gloss, slip or
  separate copy is visible on the Vestigia photographs or catalogued there.
- **V1404**: three cipher passages. DECODE marks R1117 "Decrypted", but the Vestigia record says it has an undeciphered
  cipher part. The slip V1405 gives the clear of the third passage only, then a postscript. This corrects the note of
  19 Sep that every 1483 letter has a contemporary decipherment: for V1404 that holds for one passage of three.
- Both leaves carry wax spots, so slips now lost may have existed. We do not say these passages were never read.

## Reading (`reading.txt`)
| passage | words | sure | probable | restored | unread | sure, strict |
|---|---|---|---|---|---|---|
| V1302 | 104 | 100 | 3 | 0 | 1 | 96.2% |
| V1404, first | 66 | 53 | 10 | 2 | 1 | 80.3% |
| V1404, second | 66 | 50 | 15 | 0 | 1 | 75.8% |
| V1404, third (V1405 exists) | 32 | 23 | 7 | 2 | 0 | 71.9% |

"Sure" is our own grade: one reading made with the key, and one blind transcription of the signs by a second model run
(no key, no clear text) that decodes to the same word. No palaeographer has checked it.

In short. V1302: the King has no money; peace with the Emperor is as good as excluded; it is feared that the whole
camp may withdraw, or worse; the Emperor has raised an army; one very large bombard of the King's has burst and broken two
others; the King cannot take on "our enterprise" unless the League pays the 100,000 ducats Sadoleto had proposed.
V1404, first passage: the King hates "Zirat" more than can be said, recalls their injuries, says they deceived him, and
has given Sadoleto documents of their obligations to him. Second passage: the King would leave everything in the hands
of "Pingit" once he is sure of a subsidy against the Turk from the whole Empire, for three years, ten thousand (?) horse
a year; Sadoleto expects this plan to fail.

## Cover words
| word | referent | basis |
|---|---|---|
| Purgat | the King of Hungary | V1390 "mai puo Purgat fare per nui" = V1391 "mai po re de hungaria fare per nui" |
| Militat | King Ferdinand (Ferrante of Naples) | V1390 "pregare Militat" = V1391 "pregare il signore re ferdinando" |
| Sonat | Signor Costanzo | V1404 "mugliere fo de Sonat" = V1405 "mogliere che fu del s. Costanzo" |
| Saltat | the Emperor | inferred from context only |
| Zirat | the Venetians | inferred from context only |
| Pingit | the Pope | inferred from context only |
| Stadinum (?) | not known | spelling uncertain |

## Values added to the key
Small x = i; short flat-topped r on the line = e; crossed loop = x; q with a bar at its foot = st ("questo", twice in
V1390). The bar sign also stands where V1391 has the ll of "fallare", so that value is not settled.

## Tests, both failed
1. V1404, third passage, against V1405. Signs transcribed blind, key frozen. Character agreement **0.6107**, threshold
   0.70: **FAIL**. Best of 1000 controls 0.2500. The passage is faded and V1405 rewords it. The script also split
   bracketed shape descriptions into extra signs; with that corrected afterwards the figure is 0.6419, still below.
2. V1390 against V1391 (11 May 1483), declared after the first failure, same key. Share of cipher letters landing on the
   same letter **0.6467**, threshold 0.80: **FAIL**. Best of 200 controls 0.3109. The measure aligned the whole text at
   once, although the transcriber had left out clear lines and the last passage is not in V1391. Taken separately
   afterwards, the two passages that V1391 covers give 0.883 and 0.964. That is a diagnosis, not a test result.

Protocols, hashes, scripts and outputs are in `protocole/` (protocols in French). To rerun, from this folder:
`python3 -I -B protocole/mesure.py .` and `python3 -I -B protocole/mesure2.py .`
The author had seen V1405, and V1404 and V1390 as whole pages, before the first freeze or the second; V1391 had not been
opened.

## Prior art, checked 22-23 Dec 2026
Vestigia gives no publication for V1302, V1404 or V1390. *Magyar diplomacziai emlékek* III (1877): no hit for Sadoleto
in the text layer (OCR). Mátyus, *Vestigia* 3 (2020), is reported in `NOTES.md`; his 2019 study has not been seen in
full. No open pull request touches this folder.

## Sources
Vestigia database, https://www.vestigia.hu, nos. 1302, 1390, 1391, 1404, 1405 (originals: Archivio di Stato di Modena,
Ambasciatori, Ungheria b. 1). The photographs are not included.

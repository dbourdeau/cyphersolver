# A cipher letter on linen cloth from a corsair town (Simancas MPD,44,58, 1588-1621)

Status: read. 266 of 314 words (84.7%) come whole from the key and rest on no doubtful sign. The key was found from the ciphertext alone by Dragynrain, with Claude (Anthropic), in issue #6117. The cloth was found, described and first copied by coforfe (issue #5980; our lead 13194).

Where: Archivo General de Simancas, MPD,44,58, taken from Estado, legajo 2851. One linen cloth, 24.5 x 54.5 cm, 18 lines. The date 1588 to 1621 is the archive's. Catalogue record: https://www.mcu.es/ccbae/es/consulta/registro.do?id=183164. A sharper photo is printed in the exhibition catalogue *Espías. Servicios secretos y escritura cifrada en la Monarquía Hispánica* (Simancas 2018), p. 73, document 8.4, upside down; open copy: https://www.euskalmemoriadigitala.eus/handle/10357/51157. Its licence is not known to us, so the photo is linked and not copied.

## What it says

An agent who is trusted in a corsair town writes to people who plan to take it by surprise. Every night from midnight the writer waits on the wall, "at the point that the Kasbah makes towards the New Gate". So many corsairs have gone out to the West, because all the galleys are thought to be in the Levant, that there are not a thousand fighting men left. The ladders need to be twenty-five feet long. The September moon is the good time.

## The cipher

Simple substitution: 18 invented signs, one for each letter, with gaps between the words. u also stands for v. h, x, y and z do not occur; z and soft c are written s (*lisensia*, *sinco*). The writer often puts l for r (*auel*, *galele*, *pel andal*); this is left as written. The language is Italian and Spanish mixed.

`key.tsv` has the signs; the labels (a, 4, d ...) are the contributor's. 1,266 signs, 17 of them illegible.

## How the key was found

The commonest group of three signs was taken as *que*. Then *de la luna de magio* in line 1 gave most of the letters. The sharper photo made the difference: on the archive's image two copies had agreed at only 60% of the signs.

## Counts

| | words |
|---|---|
| whole from the key, every sign sure | 266 |
| whole from the key, with a doubtful sign | 19 |
| letters supplied or corrected | 28 |
| open | 1 |
| all | 314 |

The contributor counts the first two rows together: 285 of 314 (90.8%). `words.tsv` has every word; `replay.py` counts them, and `python docs/_replay.py telasimancas1588 --check` finds no unmarked difference between the key and the reading.

## How much this proves

- The text runs in whole sentences from the first line to the last and tells one story, with one value for each of the 18 signs; 28 words need a letter supplied or corrected.
- `docs/_validate.py`, model it-cinquecento (2 January 2027): reading -2.259 per letter; best of 200 random keys -3.720; keys fitted to shuffled text -3.328 at best. A search from a random start on the real text reaches the same score as the reading, -2.259. Verdict: pass, with 69 signs per value.
- The contributor's tests (their statement; the files are not here): another AI agent copied the cloth from the same photo without key, reading or language, and a search without hints on that copy gave 17 of the 18 values in 7 of 7 runs. Shuffled copies stay far behind. The two copies agree at 92.0% of 1,264 places. The list of shapes for that agent was made after the reading.
- On coforfe's first copy the key beats 5,000 shuffled keys only just. That is weak support.

## Transcription doubts

- line 1 *scrito* - read: xHl27a, which gives *scrino*; checked: image (by the contributor), decode
- line 3 *fa* - read: 3?4; checked: image (by the contributor), decode
- line 5 *pugante* - read: f8g?47Td, taken as Spanish *pujante*; checked: image (by the contributor), decode
- line 9 the open word - read: __Ta, a blot with room for about two signs and then *to*; checked: image (by the contributor), decode: *auto* or *stato*
- line 11 *estato* - read: d7?T4Ta, which gives *entato*; checked: image (by the contributor), decode
- line 12 *guadanato* - read: g?8k474Ta, which gives *gudanato*; checked: image (by the contributor), decode
- lines 12-13 *so solisito, e* - read: x4? x?a?y?2x2?T| d, very poor ink; checked: image (by the contributor), decode. The signs give *sa solisit* and *e*. Read together they are *solisite*, with no correction in that word. Both readings need *sa* corrected (*so*, or *sia*)
- line 13 *ognun* - read: 3787, which gives *fnun*; checked: image (by the contributor), decode

The other corrected words are in `words.tsv`. In line 8 a sign before *omini* is not explained. "tute le note, le note" (lines 9-10) is probably a slip at the line break. Our review did not open the photo.

## Remaining gaps

- 28 corrected words, 19 words on a doubtful sign and 1 open word - blocker: illegible; blots, holes and poor ink. The original or a new photo would settle most.

Questions about the sense, not about signs: the town is not named (a Kasbah and a New Gate fit Algiers, and also Tunis); the King, the King's brother-in-law and the year are open; "my lord" in line 5 may be the brother-in-law, the King or the person addressed. Estado 2851 belongs to a series on Flanders and England ("Negocios extraordinarios de la parte del Norte", found by coforfe), but the archive's guide (p. 71) also names "piratas" and "expedición a Zale" among the subjects of that series (Dragynrain, 2 January 2027; not checked by us), so the letter is not out of place there. What legajo 2851 itself holds is not described. We do not tie it to a known expedition.

## Escalation

- siblings: the lead names no other piece in these signs; Estado 2851 was not gone through.
- clear pages: no clear text is known; the exhibition catalogue has none.
- known keys: the signs are invented and were not compared by shape with the keys here; the key is complete for the letters that occur.
- print: two web searches, S. Tomokiyo's Spanish page and George Lasry's list: nothing. HistoCrypt, Cryptologia and the works of J. C. Galende Díaz were not read.
- key rebuild and retry: not needed; the key is complete.
- a reader: nobody who knows the Italian and Spanish of the time has seen the text.

## Credits

Dragynrain, with Claude (Anthropic): transcription, key, reading, translation (#6117). coforfe: the cloth, its description and the first transcription (#5980). Maintainers: recount and this folder.

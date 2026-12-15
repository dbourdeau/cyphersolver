# berleburg1801, system A: hand reading in part (decoded, not read)

Baron de Reube, Paris, to the Princess regent of Sayn-Wittgenstein-Berleburg ("Madame", "Votre Altesse"):
letter of 16 April 1801 (views 006-008) and letter of 2 June [1801] (views 009-010). LWL Ber.A M 20.

**Status.** Decoded, not read. The letter key is not validated (the one pre-registered held-out test missed the bar:
margin 0.2545 against 0.30). Most of 006-008 is in a word code of triplets whose source is unknown, so no sentence of
006-008 is free of holes. View 009 was deciphered at the time (German lines written between the cipher lines): EXISTING.

## Conventions
- plain word: read from the letter key with no doubtful sign (spelling normalised: ui = ü, ae = ä, i = j, c = k, sz = ß,
  u = v/w; "izt" = itzt, "now");
- `{word}` probable: a code group given a value from context (`{zu}‹13,4,3›`), or a word that needs a normalisation
  beyond the conventions (`{Carolin}` for cipher "caralin");
- `[x]` restored letter missing from the cipher (or from our reading of it);
- `‹a,b,c›` unresolved code group (one word, extent unknown); `‹n›` a bare number; `‹a,b,c›en` a code group with
  letters attached (the letters are read, the word is counted unresolved);
- `«…»` French (or German) words written in clear on the page beside the cipher: not cipher, not counted. Whether they
  are clear words in the sentence or a second hand's glosses of the nearby group is not settled (see NOTES.md,
  Transcription doubts). The clear French paragraphs around the cipher are not reproduced.

## Letter of 16 April 1801

**006, right page** (after the clear French text on the negotiations at Vienna):

eben habe {ich}‹4,13,4› die ‹158,6,3› ‹7,5,5› ‹25,3,2›handlung erhalten ‹86,5,2› «assuré» ‹1,5,5›s ‹11,5,2›
{zu}‹13,4,3› ‹10,18,2› ‹3,8,7› ‹143,18,1› ‹7,3,2› «désir de votre altesse» {zu}‹13,4,3› erfüllen ‹10,2,4›
«votre altesse» ‹144,8,5› ‹11,3,2›en «objets de dédommagement» {zu}‹13,4,3› «procurer / Prouver?» ‹86,5,2› begehrt
‹56,10,3› ‹14,18,1› ‹20,6,2›ses {zu}‹13,4,3› thun ‹7,3,6› Zusage ‹14,14,2›s

**007, left page:**

jährigen Ertrags ‹1,2,3› {zu}‹13,4,3› «German words, not read with certainty» ‹1,9,1› izt gleich ‹81› {Carolin}
{ich}‹4,13,4› habe ‹11,10,1› «Mémoire» ‹2,11,2›geben ‹2,9,1› ‹86,5,2› «promets / prouvé?» ‹1,3,1› Auszahlung ‹2,2,8›
‹91› {Carolin} ‹94,15,3› Zusiche[r]ung hierüber ‹10,5,9› ‹153,4,1› {zu}‹13,4,3› erhalten ‹99,3,2› {ich}‹4,13,4›
alle Personen dieser Unterhandlung «Courrier / Connoit?» ‹3,10,4› solche diejenigen sind ‹144,8,5› ‹9,5,6›

**007, right page** (held-out portion H, burned by the measurement):

stärksten Einfluss ‹9,20,7› ‹4,16,7› ‹71,11,5› «en égard» ‹15,7,3› ‹72,12,5› zuhoffenden Remuneration «Certes» thun
‹80,16,4› «Ce qui» {zu}‹13,4,3› Erreichung ‹80,19,3› End[z]wecks [n]ötig ‹85,9,2› ‹9,8,6› ‹85,3,4› {ich}‹4,13,4›
‹85,12,4› anders anrathen ‹85,18,2› ‹86,9,1›s Opfer {zu}‹13,4,3› bringen «… Votre Altesse Sérénissime …» (the
sentence goes on in clear French)

**008, left page** (held-out portion H):

‹143,18,1› eine Anweisung auf ‹90,6,6› ‹91› (then clear French, "à Paris ce 16 avril 1801", signed le Baron de Reube)

Conjectures not counted: ‹85,3,4› {ich} ‹85,12,4› anders anrathen ≈ "[kann] ich [nicht] anders anrathen";
‹25,3,2›handlung ≈ Unter-/Ver-handlung; ‹80,19,3› ≈ "des/unseres" before Endzwecks; ‹81›/‹91› before Carolin =
sums of money.

## Count, 006-008 (cipher words; the «…» clear words are not counted)

| Status | Words |
|---|---|
| Sure | 36 |
| Probable | 14 (zu x8, ich x4, Carolin x2) |
| Restored | 3 (Zusicherung, Endzwecks, nötig) |
| Unresolved | 52 (42 code groups, 3 bare numbers, 7 code groups with letters attached) |
| Total | 105 |

36 of 105 cipher words (34%) are sure; 53 (50%) have a reading at all. No sentence is free of holes. (The
independent second reading counted 113 units with another split of the long code runs: 39 sure, 22 probable, 3
restored, 52 unresolved; the unresolved count is the same.)
`scripts/count_reading.py reading.md` recounts the table.

## Letter of 2 June [1801], view 009: EXISTING (deciphered at the time)

The letter key, applied unchanged, gives 97 letters (`decryption.txt`, 009-01 to 009-08):

werde ich so viel als möglich Zeit zu gewinnen suchen, indessen bitte ich doch zu eilen, da d[e]r Moment sehr
dringend ist.

The German lines written between the cipher lines at the time say the same (`contemporary_009.txt`); their word order
differs slightly ("werde ich Zeit zu gewinnen / so viel als möglich suchen ..."), so they are a clear version of the
passage, not a letter-by-letter gloss. One letter is missing in the cipher ("dr" for "der"). This view was part of the
attack portion, so its agreement with the key is not independent evidence.

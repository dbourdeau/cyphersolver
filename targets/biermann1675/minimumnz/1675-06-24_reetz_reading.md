# Biermann to George Reetz (Madrid), Copenhagen 24 June 1675: the whole letter

Contributed by minimumnz (issue #1303), working with OpenAI Codex sessions. Set in the folder's marks and recounted at
the maintainer review of round 13 (5 Dec 2026, an AI agent for Daniel Bourdeau, not a person).

Source: Rigsarkivet, TKUA Almindelig del, Conrad Biermanns kopibog 1675 (S-1418), Daisy 2130515, scans 250 (right),
251 and 252 (Arkivalieronline ids 48574201-48574203). **Key: not K55.** The letters to Reetz in Spain are in a different
family (survey, `NOTES.md`); the key used is the contributor's working key for it, `1675-06-24_reetz_key.tsv` (rebuilt
from cipher repetitions in the February and March letters to Reetz, whose files are not in this folder, and a parallel
French dispatch to Høeg; 624 of the 685 groups of this letter are valued by the March table unchanged, the rest by
values added for this letter). Transcription: `1675-06-24_reetz_transcription.txt` (81 lines with groups; the clear
words in angle brackets); doubts: `1675-06-24_reetz_transcription_doubts.tsv`; mechanical decipherment:
`1675-06-24_reetz_decryption.txt` (`python decode_reetz.py 1675-06-24_reetz_key.tsv 1675-06-24_reetz_transcription.txt`
reproduces it exactly: 667 groups valued, 9 doubtful, 9 unvalued); count: `count_reetz.py` with
`1675-06-24_reetz_words_spec.txt`, holes in `1675-06-24_reetz_holes.tsv`; English translation:
`1675-06-24_reetz_translation.md`.

## Reading

Marks: cipher words in bold, the clear words (the heading, the phrases written in clear among the groups, the closing)
plain and not measured. `[?word]` a hole: a word holding a group with no value, a doubtful glyph (`?` in the
transcription), a value the contributor marks provisional (619 *quo*, 461 *he*, FRAMEDQ *b*, 231 *r*) or met once and
fitted to the word it stands in (PY, Csup, 21, 20, 600, 740), a letter corrected (*satisfait*, *toutes*, *intentions*,
*ceux*, *l'action*, *commencer*, *requisition*) or a letter supplied (*pour*, *effets*). `[206]`, `[241]`, `[54]`, `[658 18]`, `[137]`, `[201]`, `[435]` are groups with
no value; the word proposed beside them is the contributor's and is not adopted. Accents, apostrophes, capitals and
word division are added and not marked word by word; *auquels* is written as the cipher gives it.

À Monsieur George Reetz, du 24 de juin 1675. Monsieur, Sa Majesté arriva en cette ville il y a aujourd'hui huit jours,
ayant été visitée en chemin par M. le duc de Gottorp et traitée le lendemain à Dannewerk. Elle a reçu en chemin votre
relation du 5 de ce mois, par laquelle Votre Excellence mande la réponse que le duc d'Albe lui a donnée de la part de la
Reine touchant le **[?payement] des [?subsides]**. Sur quoi j'ai à vous faire savoir, Monsieur, qu'il est vrai que M. de
Lyra a **payé la [?quote-part] du Roy son maistre de l'argent stipulé pour les levées**, mais **en [206]e au lieu de les
payer à [241]** (Hambourg proposed), suivant ce **qui est porté par le traitté sans avoir** jusques icy **voulu acquitter
les frais qu'il a fallu faire pour les remises**. Et pour ce qui est des **[?subsides] stipulez pour la flotte il n'en
[?a]** encores **payé que la moitié**, nonobstant toutes les **instances que [54] luy a fait** tant de **[?bouche] que par
[?escrit] pour l'obliger à acquitter** semblablement **le reste**. Et mesme **des [?neuf] [658 18] que les [137] se sont
[?obligez] d'envoyer icy il** n'y **en a pas** encores **un seul qui soit arrivé au Sund**.

On ne laisse pas cependant de **presser Sa Majesté** tout de mesme comme si **les alliez [?avoient] tout accompli de
leur costé**. Et bienqu'elle **pourroit différer de faire [?aucun] pas du sien** jusques à ce que **préalablement les
alliez ayent** deüement **[?satisfait] à ce qu'ils ont promis**, elle a neantmoins bien voulu passer par dessus tous
**ces manquements** pour **faire voir de plus en plus le desir qu'elle a d'appuyer la cause commune** autant qu'il luy
est possible. C'est pour cela qu'elle a déjà **mis sur [?pied] les [?seize] mille hommes auquels elle s'est obligée par
le traitté**, et qu'à présent **elle [?prepare] [?toutes] choses pour faire voir en peu de temps par des [?effets] la
sincerité de ses [?intentions] pour les alliez**, et **qu'il** n'y **a point de mariage** ny **[?aucune] autre
consideration qui l'en puisse [?divertir]**.

Mais en **eschange elle se promet** aussy **que [?l'Espagne, 201] et [?les Estats, 137] luy payeront tout ce qui reste
des subsides**, tant **[?pour] la milice par terre que pour la [?flotte, 435]**, mais aussy **[?ceux] qui ont esté
stipulez pour [?l'action] à [?commencer] depuis la [?requisition]**, ou **du moins depuis le premier de ce mois que les
troupes ont esté prestes**. Monseig.r le grand Chancellier en a parlé fort sérieusement à M. l'Envoyé d'Espagne [the
closing paragraph, in clear, is on 252 right and is not transcribed here; the contributor's reading of it is in
`1675-06-24_reetz_translation.md`].

## Count (rule of 19 Nov 2026)

237 cipher words, 203 sure (0.857), 34 holes (`1675-06-24_reetz_holes.tsv`): 8 with a group that has no value (206, 241,
54, 658 18, 137 twice, 201, 435), 6 with a doubtful glyph, 11 with a provisional value (619 in *quote-part*, 461 in
*bouche*, 231 in *divertir*, FRAMEDQ in two *subsides*) or a value met once and fitted to its word (PY *payement*, Csup
*escrit*, 21 *neuf*, 20 *obligez*, 600 *pied*, 740 *seize*), 7 with a letter corrected (two of them also with a doubtful
glyph) and 2 with a letter supplied. The contributor's own count is 211 of 238 (0.887). The difference is the six
once-met values and the two *subsides* on the provisional FRAMEDQ (eight words) counted as holes here, against
*d'envoyer*, which the letters give in full and which is counted sure here, and one word of segmentation. With only the
contributor's four provisional values, the unvalued, doubtful, corrected and supplied words as holes, the count is 209
of 237 (0.882). All three are under the 0.95 bar: **read in part**. The words are sure in the sense of the rule (the
key gives them, nothing supplied); the key is the contributor's rebuilt one, not an archive key, so a sure word here
is as good as that key.

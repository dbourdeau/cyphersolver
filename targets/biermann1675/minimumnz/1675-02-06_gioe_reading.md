# Biermann to Marcus Gioë (England), Copenhagen 6 February 1675: cipher passage

Contributed by minimumnz (issue #1293), working with OpenAI Codex and a second, blind OpenAI Codex session. Recounted
and set in the folder's marks at the maintainer review of round 11 (5 Dec 2026, an AI agent for Daniel Bourdeau, not a
person).

Source: Rigsarkivet, TKUA Almindelig del, Conrad Biermanns kopibog 1675 (S-1418), pp. 42v-43, Arkivalieronline image 46;
the heading is on p. 42, image 45 (right). Key: TKUA "Chiffer" 1670-1709, image 55 (`key.tsv`), unchanged.
Transcription: `1675-02-06_gioe_transcription_v2.txt`; mechanical decipherment: `1675-02-06_gioe_decryption_v2.txt`
(`python decode.py minimumnz/1675-02-06_gioe_transcription_v2.txt`; the contributor's first files are kept beside them); English translation: `1675-02-06_gioe_translation.md`.

## Reading

Marks: `[?word]` a word that holds a code with no value (123);
`{+x}` a letter supplied or a digit corrected where the cipher gives another (*p{+a}rlement*: `579` *po* is written
where `576` *pa* is wanted, a one-digit slip of the clerk, seen on the image and read under the rule of 14 Nov 2026; *o{+u}*: the cipher writes
`20` *o* and not *où*). Cipher words are in bold; the clear words (the greeting, the clear phrases
written among the groups and the other paragraphs) are not measured. Accents, apostrophes, capitals and word division
are added and not marked word by word. The sign written alike for r, t and a (`9`) is settled by the word it stands in.

À Monsieur Gioë en Angleterre, du 6 de février 1675.

Monsieur, depuis ma précédente du 30 du passé j'ai reçu vos deux paquets du 19 et 26 du même mois, dont les relations
ont été lues à Sa Majesté. Celle de la dernière date marque **la disposition qu'il y a à la cour d'Angleterre pour un
grand changement dans les affaires** tant **pour les domestiques que pour les étrangères**. Cela ne pourrait sans
doute produire que des effets très avantageux si la chose **avait la suite qui serait à souhaiter**. Mais comme vous
jugez fort prudemment, Monsieur, il est à craindre que **ce ne soient que des artifices pour flatter le peuple dans la
nécessité o{+u} [?le roi d'Angleterre, 123] se voit de convoquer un p{+a}rlement pour avoir de l'argent**.

Le duc Auguste de Plön et M. de Knesebeck, que j'ai mandé par ma précédente être venus ici de la part de M. l'électeur
de Brandebourg, s'en sont retournés aujourd'hui, aussi bien qu'un courrier que l'Empereur avait dépêché ici sur le même
sujet. Il n'est pas nécessaire de vous rien dire de l'expédition qu'ils ont eue, puisqu'il vous sera aisé de juger que
**dans l'état présent des affaires elle ne saurait avoir été que dilatoire**.

Il paraît bien que l'envoyé de Suède en Angleterre n'a pas de trop bonnes correspondances, puisque les navires dont il a
parlé ne sont point suédois mais hollandais et que c'est M. Le Maire qui leur a défendu de passer en Suède, de peur
qu'ils n'y fussent saisis à cause des résolutions nouvellement prises en Hollande. Au reste, M. l'ambassadeur
extraordinaire de Suède qui est ici ne saurait être plus satisfait qu'il témoigne de l'être. Je suis avec passion et
respect.

## Measure

- Cipher groups: 205; the decoder gives a value to 204 (99.5%). The one without a value is `123` (42v.18).
- Cipher words: 67 in four blocks, 23, 7, 25 and 12 (the apostrophized forms one word, the clear phrases left out, 123
  one slot). Two holes: [123] and o{+u} (the `u` is not written). 65 are sure: **65 of 67 = 0.970** (30 Dec 2026, after
  a look at the scan, `../image_check/README.md`).
- Before, the count was 63 of 67 (0.940). Two holes are closed. *p{+a}rlement*: the scan has a plain 579 where the sheet's
  576 is wanted, one digit off, and the other groups of the word come from the key (rule of 14 Nov 2026). *changement*:
  the sign `?C` is the barred sign that the sheet gives for c (second row of signs).
- The contributor counted 64 of 67 (0.955) with *parlement* as one of three marked items and *où* sure.
- Group 123: no value on the sheet. The sentence needs a person who can convene Parliament: *la nécessité où 123 se
  voit de convoquer un parlement pour avoir de l'argent*. The contributor proposes the King of England (Charles II);
  it is a third place for the proposal already made for 123 in `new_values.tsv` (Høeg 9 January, Gioë 12 and 23
  January, here and 30 January). Kept as a hole.
- The last six groups, `589 368 497 651 17 601` (*que dilatoire*), are identical in the same-day letter to Høeg
  (`transcription_1675-02-06_hoeg.txt`), a check on both transcriptions.
- Two AI sessions transcribed the scan (the second before seeing the key); an AI agent compared all twenty lines with it
  on 30 Dec 2026, knowing the reading. No person has read the scan.

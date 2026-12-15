# Biermann to Marcus Gioë (England), Copenhagen 23 January 1675: cipher passage

Contributed by minimumnz (issue #1287), working with OpenAI Codex and a second, blind OpenAI session. Recounted and set
in the folder's marks at the maintainer review of round 11 (5 Dec 2026, an AI agent for Daniel Bourdeau, not a person).

Source: Rigsarkivet, TKUA Almindelig del, Conrad Biermanns kopibog 1675 (S-1418), p. 25 and 25v, Arkivalieronline
images 28 (right) and 29 (left). Key: TKUA "Chiffer" 1670-1709, image 55 (`key.tsv`), unchanged. Transcription:
`1675-01-23_gioe_transcription.txt`; mechanical decipherment: `1675-01-23_gioe_decryption.txt` (`python decode.py
minimumnz/1675-01-23_gioe_transcription.txt`); English translation: `1675-01-23_gioe_translation.md`.

## Reading

Marks: `[?word]` a word that holds a group or sign with no value on the sheet, or a letter that is not written;
`[123]` a code with no value. Cipher words are in bold; the clear words (the greeting and the clear paragraphs, and
the clear phrases written among the groups) are not measured. Accents, apostrophes, capitals and word division are
added and not marked word by word; the spelling *Paul* of the key is kept for the cipher (the clear text writes Paull).

Monsieur, comme je n'ai rien reçu de vous depuis votre relation du 29 du mois passé, dont je vous ai déjà mandé la
réception, celle-ci ne sera que pour vous dire que M. Paull, résident du roi de la Grande-Bretagne ici, ayant fait
entendre à Monseigneur le grand chancelier qu'il **pourroit [?bien] estre rappelé**, Son Excellence m'a commandé de vous
faire savoir que, comme **sa Majesté cognoit** désormais **ledit [?sieur] Paul et est accoustumé à sa personne**,
**[?elle] sera bien aise [?qu'il] demeure ici**, en cas que **[123] veuille tenir un ministre en cette cour**. Ou si
d'aventure **la résolution n'estoit** déjà absolument **prise de le faire revenir que** M. **Hinschaw fust renvoyé**,
comme **une personne qui a laissé fort bonne réputation ici**.

M. l'ambassadeur de Suède a donné sa proposition par écrit, dans laquelle il offre une plus étroite union avec Sa
Majesté et demande une jonction d'armes et de conseils pour le rétablissement de la paix en Allemagne, justifiant autant
qu'il est possible l'entrée des troupes du roi son maître dans les États de M. l'électeur de Brandebourg, laquelle il
dit n'être faite à autre fin que pour une si bonne œuvre. Il semble néanmoins que Son Altesse Électorale la prenne tout
autrement, puisqu'elle a déjà demandé assistance à Sa Majesté et qu'elle envoie encore ici le duc Auguste de Plön et
M. de Kneseback pour le même effet. Je suis avec passion et respect.

## Measure

- Cipher groups: 163; the decoder gives a value to 158 (96.9%). The five without: `34?` (p25.01, an overwritten
  group, 344 or 347), `Xbar`, `blot`, `sq` and `123`. `Xbar` (r) and `sq` (l) are values that `new_values.tsv` and
  `dudout/key_K55_additions.tsv` propose, not in `key.tsv`.
- Cipher words: 51 (counted again at the review; apostrophized forms one word, the clear phrases left out). Five are
  holes: [?bien] (the `34?` group), [?sieur] (`Xbar`), [?elle] (`blot`), [?qu'il] (`sq`) and [123]. 46 are sure:
  **46 of 51 = 0.902**, read in part. The contributor counted the same.
- Group 123: the key sheet has no value. The sentence has a king's minister: "en cas que 123 veuille tenir un ministre
  en cette cour", after the clear "M. Paull, résident du Roy de la Grande Bretagne". The contributor proposes the King
  of England (Charles II); kept as a hole here, and recorded as a probable value in `new_values.tsv`.
- *Hinschaw* is spelled out letter by letter (`447 III 10 E 445 q-l`: hi-n-s-c-ha-w); the contributor identifies
  Thomas Henshaw from the British Library catalogue of Coventry's correspondence (not checked here).
- Read-alike signs (671/673, 341/343, the long-tailed `q` and `9`) were settled on enlarged crops by the contributor;
  not checked on the images here.

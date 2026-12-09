# Bonnac to Saint-Contest, N° 43, 28 August 1753, ciphered passage: partial reading (French)

Convention: the reading normalises the unedited decryption (word division, accents, capitals, punctuation, groups joined
into words) in the French of the period. `[?word]` = a word restored by the reader (a group without a sure value filled
from the context, or a decoded value altered); `[...]` = one unread item (a group without a value, or decoded syllables
that do not make a word). Lines are those of the manuscript. Nothing here goes beyond the reader's file: where it
left a hole, the hole stays.
The reading is that of an independent model reader (Claude Opus 5.5) who saw only the decoded strings of the passages, not the images
or the table (validation/src/lecteur/LECTURE-P1.md, French, unchanged). The key is partial; the passage is decoded in part, not
read. AI work throughout, not checked by a person. No period clear text of this passage was found in the views
examined; one may exist elsewhere (other Fagel registers, the French foreign-affairs archives).

```
1. république. L'avant dernier article à [?souffert]
2. [...] quelque [?difficulté] hier et les [?commissaires] ont exigé
3. le [?changement] de [...] mots qui auroient été arrêtés
4. avec Messieurs d'Amsterdam et qui paroissoient plus convenables à
5. la république que [?ceux] qu'on y a [?substitués]
6. [...]
```

Reader's count: 36 words unmarked, 6 marked `[?]`, 3 unread (45 items; share unmarked 0.80). Elided forms (l', d', qu')
count as one word each.

Notes on the marked places (decryption_n43.txt gives the groups):
- l. 1 *à [?souffert]*: the key gives `à · sou · fi · fer · t`; « à » is kept as decoded (the sense wants « a »).
- l. 2 `[...]` = group 977; *[?difficulté]* = group 359, no value in the key (the reader calls this one less sure);
  *[?commissaires]*: the key gives `commiss`.
- l. 3 *[?changement]*: the key gives `chang`; `[...]` = group 330.
- l. 5 *[?ceux]* = group 667; *[?substitués]*: the key gives `su · [583] · s · ti · tu · ez` (583 = b, probable in the key).
- l. 6 `[...]` = group 1150, between two null groups, at the end of the passage.
- The passage opens with null groups and the word « republique » (`ø · republique · ø · ø`): the reader gives the word
  as it stands.
- Clear text of the register around the passage (not cipher; AI transcription): before, « […] encore jusqu'à la
  Ratification qui pour le plus tard Sera faite dans trois Mois. »; after, « Nous avons Celebré avanthier la St.
  Louis, nous etions Cinquante […] ».
- A second copy of the same 66 groups, in another hand, is on view 122 (transcription_n43_copy2.txt,
  decryption_n43_copy2.txt): same groups, same decoding.

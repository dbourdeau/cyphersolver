# Transcription doubts: dispatch of 12 September 1650 (BnF Clairambault 460, pp. 136-140)

The cipher was read twice from separately made enlargements of the Gallica images (pass 1: 4x plain; pass 2: 5x-6x,
contrast-stretched, with a pixel ruler above each strip). Every sign of pass 2 was then cut out singly and compared
with the other signs of its class without its word (`work/atlas.py`). The cipher of `transcription.txt` is the
file frozen before any key was applied (`work/target_cipher_v1.tsv`), with the one relabel listed under 8.
"checked: image" = looked at again at 6x-8x with no overlay; "decode" = compared with what the key gives;
"transcription" = compared with the other pass.

- 1. `?c` (p. 136 l. 9, first sign of the group before "perdu") - read: a c-shape with no dot, unlike the sign `e`
  (l), which always has one; checked: image, decode, transcription; the rest of the group spells "coup". The sign has
  no value: a slip, a null or a doubled c. Unresolved, keeps its mark.
- 2. `df` (p. 136 l. 9, last sign of the line, at the gutter) - read: `df` (p); checked: image, decode,
  transcription; pass 1 had `d`, the flag stroke across the top is visible at 8x; the word is "coup".
- 3. `10^` (p. 136 l. 13, end) - read: 1, 0 with the hook over the 0; checked: image, decode, transcription; pass 1
  had "minim + u with a hook". The word is "goute". Settled.
- 4. `[..]` (p. 136 l. 20, end of line) - read: a sign hidden in the binding after `76 d m x ob`; checked: image;
  the decode "maistr" wants a final e. Not visible, keeps its mark.
- 5. `df` (p. 136 l. 25, first sign) - read: `df` (p); checked: image, decode, transcription; flag stroke present;
  the word is "pied".
- 6. `11` (p. 137 l. 24) - read: two minims with no hook above, where p. 136 l. 9 has the same two minims with
  a hook in the same word; checked: image, transcription; kept as a separate token. Its value (ti) rests on this
  one word.
- 7. `?9 [..]` (p. 138 l. 7, end of line) - read: a 9 touching the gutter, its tail hooked to the left, with at
  least one sign hidden after it; checked: image, decode; "dernie" + 96 (re) would give "derniere", and a hidden 6
  fits the space. Not visible, keeps its mark.
- 8. `gs` (p. 139 l. 19, third sign of `44 gs 84 d x`) - read: a small circle with a long flat top stroke; frozen
  as `?g`; checked: image, decode; relabelled after the freeze, on shape, when the same form turned up three
  times in the dispatch of 8/9 September (chagrin, gain, en). Value n in both labels; the word is "connoit".
- 9. `?g` (p. 139 l. 15, third sign of `tt A ?g al ob vz e`) - read: 9-shape with a short, nearly straight tail;
  checked: image, decode; neither the long curved tail of `g` nor the flat top of `gs`. The word is "general".
  Keeps its mark.
- 10. `df` (p. 140 l. 3, third sign of `df h df o 71 42`) - read: `df` (p); checked: image, decode, transcription;
  pass 1 had `d?`; flag stroke visible at 8x; the word is "populace".
- 11. `50 / 12^ o x` (p. 139 l. 20) - read: two groups; checked: image, transcription; pass 1 ran them together;
  a gap after the zero is visible at 6x. "du tout".
- 12. `97` (p. 139 l. 20) and `98` (p. 137 l. 24) - read: as written; checked: image at 8x; both numbers are clear.
  The doubt is about the key, not the transcription: "re" is 96 in five other words, and 97, 98 occur once each.
- 13. Clear text, p. 139 l. 7 - two or three words added above the line between "pas" and "que la", and an
  insertion mark after "consternation": not read.
- 14. Clear text, p. 139 l. 10 - "qu'il touche" at the end of the line: reading uncertain.
- 15. Heading, p. 133 - read: "De Bourg ce xii.e Septembre 1650"; checked: image at 3x. The numeral is an x followed
  by two joined minims and a raised e. The sweep that found the item read it as the 20th. The text agrees with the
  12th: it opens with an account already sent "jusques au ix.e de ce mois", takes up the afternoon of that day,
  calls the day after the sortie "le lendemain dimanche" (11 September 1650 was a Sunday) and places the council
  "hier matin".

## Key and reading review
See the signed positions in words.tsv and the evidence in ../key_review.csv. Code 96 means re in the proposed September sense but ra in the November Amboise glosses. The four words depending on 96, the unattested 53=fi in deffioit, and the whole-word ce/se repair are excluded. S.E., Roy, et, 97=re and 98=ri are supported by the November glosses; unhooked 11 is not.

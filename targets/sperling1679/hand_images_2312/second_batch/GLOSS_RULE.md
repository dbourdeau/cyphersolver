# Rule for the comparison with period glosses (written before images 136 and 158 were opened)

1. Our reading of 134 is `reading_00134.tsv` as committed in 5097163db5b, before the glossed letter was available. It is not edited.
   The measured figures (score, sure words) stay as published, whatever the glosses say.
2. The glosses are copied by a separate agent that sees only the glossed image: no key, no reading, no English summary.
   The main agent then checks the doubtful places on the image. The main agent knows the reading, so its own look is not independent; changes it makes to the copy are listed.
3. Each cipher word of 134 gets one status: `agrees` (same word; spelling, accent, doubled letters and u/v/w do not matter), `differs` (another word or form
   that changes the meaning), `not glossed` (clear or absent in the glossed copy), `illegible`.
   Score: agrees / (agrees + differs), for sure words, and separately for probable and unresolved words.
4. A proposed value is `confirmed` if the period word above the same group is the proposed one, `refuted` if it is another, otherwise `open`.
5. 158: groups and glosses read the same way. A value found there is later than the measure and is marked so. The groups of 157L and 158 are compared.

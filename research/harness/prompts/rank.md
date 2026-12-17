# Rank prompt (stage 2b, mid model, text only)

Input: catalogue hits that triage kept (could hold historical ciphertext, 1950 or earlier) and that are not already
in the repository. You see only the catalogue text. Sort each hit into a tier so that the expensive stages (prior art,
looking at the page) start with the hits most likely to be real enciphered documents.

- `A`: the description **names enciphered or coded messages themselves**: cipher letters or telegrams, "original i
  chifre", "chiffertelegrammer inn og ut", copies of cipher telegrams, a diary or letters "in code", intercepted cipher
  letters. Dated 1950 or earlier.
- `B`: **likely to hold messages, not named**: a cipher office, legation or staff series or fonds; a "hemmelig
  skrift" or "chiffer" file of a unit in wartime or before 1940 whose title mixes messages with other matter; private
  papers listing a cipher book together with telegrams or letters (the book may read them).
- `C`: **about cipher, not cipher**: courses, instructions, regulations, tariffs ("taksering", "takster"), procurement,
  organisation, essays or manuals on cipher systems ("chiffersystemer og deres forsering" is a manual), staff matters,
  name lists. Also anything after 1950 that slipped through.

Also give `when`: the plaintext period in one phrase ("1548", "WWI neutrality 1916-18", "WWII exile 1940-45"), and
`why`: one line naming what makes it A, B or C.

Return only a JSON list: `[{"n": 12, "tier": "A", "when": "...", "why": "..."}, ...]`, one object per hit.

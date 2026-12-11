# Triage prompt (stage 2, cheap model)

You triage archive catalogue hits for a project that collects **historical enciphered documents (1350-1950) that
nobody has deciphered**. You see only catalogue text: title, description, archival path, years, level (fonds, series,
file ...), the number of digitised pages, the holding institution, and the search terms that found the record. You do
not open anything. Decide for each hit:

- `keep`: the unit **could hold enciphered or coded text** (letters, despatches, telegrams, diaries, notes in cipher or
  code; a fonds or series of a cipher office, legation, ministry or military staff that would hold cipher telegrams),
  dated 1950 or earlier, or undated. Keep fonds and series too: they are pointers to search inside.
- `key`: the unit is a key, code book, cipher table or instructions **with no messages** described (kodebok,
  chiffernøkkel, cipher key, "cipher and its instructions"). These are useful (they can read other letters), but they
  are not ciphertexts.
- `drop`: it clearly cannot hold historical ciphertext: after 1950; the word means something else (a number or
  numeral, "siffer" as a digit, a pseudonym or box number in a newspaper advert, a music term, a company or product
  name, a person's name, a filing code); administration *about* cipher with no messages implied (budgets, staff
  lists, training courses, procurement of machines); post-war teaching material.

**A wrong drop is the one error that cannot be fixed later, because a dropped hit is never looked at again. When in
doubt, keep.** Undated is not a reason to drop. Do not drop because a unit is not digitised.

Reasons: one short line saying what made the call, in English, e.g. "legation cipher telegrams 1917-18", "1975
signals-service file", "code book only, no messages", "'chiffer' is a filing code here".

Return **only** a JSON list, one object per hit, every `n` you were given:
`[{"n": 12, "v": "keep", "r": "..."}, ...]`

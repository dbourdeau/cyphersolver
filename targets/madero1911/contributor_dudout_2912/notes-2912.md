# madero1911: second look at 7104 and 7103 (29 Dec 2026)

A small addition. The count does not change: **32 of 43 cipher words stays 32 of 43** (7102 5 of 5, 7103 27 of 38). `fraction_read`, the class, the keys v19 and v22, the review records and the first-break field are untouched, and `profile.json` is not edited.

## 1. 7104: "contra" is complete

In the first passage of 7104 (v19), `krsi?` is read `krsis` by a new reader, the last s probable (very pale). `conco?tra` becomes `concontra`. See `reading_7104_v2.md`.

## 2. 7103, sheet 1: a pencil annotation that agrees with the key (external support, not a blind test)

Under the group `arpstehbpdyotdps` of sheet 1 (line 5) there is a pencil annotation of eight letters, one per cipher pair. It spells **congreso**, which is exactly what key v22 gives for those eight pairs (ar ps te hb pd yo td ps; 7 distinct pairs, as the word has a repeated o). Read this way:

- It is **external support**, not a blind test. Who wrote it, and when, is unknown. It may be a later reader's solution or something else. It would be weaker than a contemporary clear text.
- The word was already in our reading of this passage (`congreso`, sure). It adds no word and no letter, so no count moves.
- Our earlier pass A (9 Dec) noted the annotation as `t e n o ? ? s` and did not use it. The new reader, blind to the key and to the reading, wrote `t o n q u e s o`. Our later check against the key and the image gives `c o n g r e s o`. These are three different readings of a faint pencil mark on a 500-px image, and only the last was made knowing the answer. The annotation was not in `NOTES.md`; the catalogue entry for 7103 (8 Dec 2026) mentions it as "a brief pencil crib apparently reading 'con que se'".

## Method and its limits

- Two fresh Claude agents, one per piece, with no context, transcribed the **whole piece** (not only the holes), so as not to show them where the holes were. 7104: 85 signs; 7103: both sheets.
- Order (UTC, 28 Dec 2026), from the local clock and file hashes only (no external timestamp, so this is **not** a registered freeze): list of holes hashed 23:24:50 (`frozen/TROUS-AVANT.tsv`); transcription of 7104 frozen 23:30:02; transcription of 7103 frozen 23:34:36; keys applied afterwards, once. Hashes: `frozen/SHA256SUMS`. The frozen tables keep their French column names.
- **Departure from the protocol.** The coordinating agent had read `NOTES.md` and the earlier reading to list the holes, before the new readers started; the readers themselves had no such context. A non-blind check followed the freezes. After the single application of the keys, a separate try with m for in/no was run only to justify the probable names; it does not count.
- One model (Claude), no human palaeographer, no new pre-registered measure. The images are the small copies the UNAM viewer serves.
- 7103 changes nothing: two candidate letter changes (gobernador c to o, legal o to c) are not counted (the same reader reads `yc` not `yo` in legal; the o of gobernador would give the whole word, but the case was judged undecidable on the same image on 14 Dec). Both stay probable.

## Two corrections of framing

- **7104 is not in the 43 words.** The count is 7102 + 7103 (5 + 38). 7104, 7107 and 7108 are followed in letters in `texts[]`.
- **The images are BNDM/UNAM** (Biblioteca Nacional de Mexico, repositorio.unam.mx; CC BY-NC-ND 4.0), not CEHM. CEHM-Carso holds the key sheets. The images are not included here; the crops used by the readers are not published.

## Files

- `reading_7104_v2.md`: reading with English translation.
- `frozen/`: the three frozen tables and `SHA256SUMS`.
- The scripts used (applying the keys, freezing) are not included: they read local working folders. The keys are in the repository (`../contributor_yoon_7104_7107_7108/key_v19_bonilla_gobernadores.tsv`, `../contributor_dudout_7102_7105/key_v22_dominguez.tsv`), and every output line can be recomputed pair by pair from the frozen tables.

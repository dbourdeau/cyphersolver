# Count of Oñate to Cardinal Gil de Albornoz, Naples, 29 August 1648

The viceroy of Naples writes that he sees no way to relieve Orbetello until the fleet arrives. He discusses warning Pedro de la Puente about the dealings with a captain whom he hopes will have been arrested. The clear continuation concerns correspondence about Pontecorvo.

**Read: 68 of 68 cipher words (100%).** The [Spanish reading](reading_es.md) and [English translation](translation_en.md) include the clear prose and mark its remaining uncertainties. The [transcription](transcription.txt) covers the nine cipher lines across frames 152–153, with their clear context. The [literal decryption](decryption.txt), [key](key.json) and [word ledger](words.tsv) make the result checkable before editorial interpretation.

**Zenodo DOI:** [10.5281/zenodo.24965253](https://doi.org/10.5281/zenodo.24965253) (all versions; v1.0.0 is [10.5281/zenodo.24965254](https://doi.org/10.5281/zenodo.24965254)).

## Manuscript and method

Archivo Histórico de la Nobleza, OSUNA,CT.8,D.5(1–91), old item 44, PARES archival unit 3939460, frame 151 (docket), frames 152–153 (letter). [PARES description](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939460) · [Images](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3939460) · [Cyphersolver catalogue 4136](https://cyphersolver.com/solve/4136.html).

The published keys of Brice Dudout for the Albornoz correspondence (K1, K2 and K2b, [related work](https://github.com/dbourdeau/cyphersolver/pull/144)) are credited for their contribution to the study of the correspondence. This dispatch uses a different key; it was reconstructed from contemporary marginal decipherments of July–August letters in the Osuna unit, including the glossed Coloma copy. Frame 68 gives *a Orbitelo no veo forma de podersele embiar*, supporting the target's *no veo forma de poder socorrer a Orvitelo*. The same tailed 182 and crossed r give *socorrer* on frame 76; frame 108 gives *avisando*; frame 84 supplies the inflected *muchas* form for comparison with target *mucha*. See [key evidence](KEY_EVIDENCE.tsv).

## Evidence for the formerly unresolved words and limits

Frame 83 has the sequence 122 18 beside the abbreviated marginal *inconv.tes*, after “otros muchos” and before “no se que”. It fixes *inconveniente* plus plural s. The looped sign following *ha* on frame 152 matches the sign in *tenerle hecho una* on frame 68 and *hechos estos* on frame 45, establishing *hecho*. These two witnesses resolve the previously open words without relying on the differently ending form on frames 137–138. The crossed m after the second honorific on frame 153 gives *y*, as in frame 10 (*Don Juan y sin*, *Don Juan y ser*); the reading is *Y sin envargo*. The count treats each written abbreviation *V.Em.a* as one word and excludes the clear prose and nonlexical boundaries.

A masked retrospective comparison with frame 77 was made; the page's unmasked thumbnail had been seen earlier. It is not a blind held-out accuracy test. The supplied table excludes unsupported assignments; donor-only entries are not a claim of a complete key for every dispatch. See [transcription doubts](TRANSCRIPTION_DOUBTS.md).

The clear prose is a provisional collation with doubtful readings visibly marked. No earlier decipherment of this exact dispatch was identified in the searches recorded in [sources and rights](SOURCES_AND_RIGHTS.md); earlier unindexed editions or a clear copy of the letter remain possible. The reading is a candidate for independent review, not yet externally accepted.

## Reproduce the edition

Run `python3 code/reproduce.py` from a fresh clone. The standard-library Python script reapplies the corrected key to each transcribed line and checks the literal stream, word ledger, edited reading and count.

## AI disclosure

Google Gemini transcribed the cipher independently and extended the key using the marginal decipherments. OpenAI Codex audited the key and word count, corrected the edition and prepared the clear-prose collation. Anthropic Claude coordinated the work and independently identified the two additional marginal witnesses; Codex checked them against newly downloaded archive images. The checks were performed with AI tools; no human specialist checked each word. Craig Vander Galien directs the edition and takes responsibility for it.

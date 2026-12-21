# morillon1566: the "Chiffres de Morillon" key sheet (Besancon, Granvelle papers Ms 92), 1564-1566

Status: in progress. **Key only, no new reading: the plaintext is the contemporary interlinear decipherment (or Poullet's print).** Class: not read (decoded, not read). Method: read with known key (the key sheet kept in the same volume, transcribed and tested). No `reading_review` is recorded and none is claimed.

Credit: the Bibliotheque municipale de Besancon (Collection Granvelle, images on Memoire vive) for the volume; the contemporary key sheet and the interlinear decipherments, made at the time (the interlinear hand is often the cardinal's own, according to E. Poullet). Transcriptions and measure: Brice Dudout with Claude agents. **No image is in this folder:** the images are for private research; text transcriptions only, with shelfmark and view numbers.

## The key sheet

BM Besancon, Ms Granvelle 92, view 2: an unfoliated mounted sheet headed "Chiffres de Morillon" (Boisot ex-libris; an italic hand perhaps later than 1566, so possibly a copy). A nomenclator for the correspondence of provost Maximilien Morillon with Cardinal Granvelle, in four parts (analysis):

- a 21-symbol alphabet of geometric signs (circle-and-cross forms, brackets, triangles; no sign for j, k, v, w, y);
- 22 code words taken in order from Virgil, *Aeneid* I 1-4 and *Eclogue* I 1: Arma = bishops, Troiae = Council of State, vi superum = Brussels, et alto = Antwerp, Titire = Inquisition, Tu = Religion;
- capital letters and special signs for persons (A Margaret of Parma, B the King, C Aarschot, D Granvelle, F Viglius, Z the nobility, oo Alba...);
- numbers for persons (3 Egmont, 6 Orange, 9 Hornes, 24 Montigny, 27 Brederode, 45 Berlaymont, 46 Morillon, 47 Culemborg, 49 Louis of Nassau...).

`K0-chiffres-morillon.tsv` is our transcription (symbol ids describe the shape, not the value), frozen 4 Nov 2026 with SHA-256 `75f173853e2c8df9412402455dbb1af5b55cfdf11c8ae35c5593699be51ce15f` before any test. No value was learned from the letters.

## Prior art

Poullet, *Correspondance du cardinal de Granvelle 1565-1586*, t. I (1877), prints Morillon's letters from these originals with the cipher resolved, and its introduction gives a partial key in prose (A, B, D, Z, C, 3, 6, 49, 46; Fato, Italiam, Multum, Primus, Ille, Tu, Titire, Troiae, Qui, "etc.") with a specimen letter (no. VIII). It does not give the alphabet, most persons or the Virgilian source. We did not find the full sheet published elsewhere; Castan and Van Durme were not checked. Repository (clone 87f0c4ba, 18 Dec 2026): no target on Morillon; pull requests and issues: only #788 (Ms 1582 f. 2 and Ms 1580 f. 239, other folios) and the closed lead issues #259 and #993. Not searched site by site: Cryptiana, Lasry/Biermann, Schmeh blog.

## Catalogue link

Catalogue id 4275, "Maximilien Morillon to Simon Damblain, cipher passages" (Ms Granvelle 92, f. 223, Louvain, 28 July 1566), says no decipherment was located and asks for a comparison with any separate key. K0 is a key of the same correspondence and the same hand of the volume, valid on Ms 92 in 1566 (held-out sheet) and in probes of Ms 90, 1564. **It was not tested on f. 223**: views 406-409 were not opened in full, and an earlier inventory noted f. 223 as without cipher without a full check. That test is the next step.

## Measure (one, 4 Nov 2026)

Protocol `PROTOCOLE-M01.md` (French working file, not in this folder) hashed before any test: SHA-256 `a67e57b5c3074ba1eab4724872031267c2915e78e01c09a3817cf3efd8b1bae4`. Held-out sheet: Ms 92 view 126 (f. 69 recto, letter of 31 March 1566, Poullet XLVIII), never opened at full resolution before the freeze. Order imposed: cipher transcribed in K0 ids and frozen (`H-v126-chiffre.txt` `8d5b5ed2...`), then the interlinear gloss read and frozen (`H-v126-glose.txt` `b7fe94fa...`), then one measure (`measure_m01.py` `31d00df4...`).

- 107 symbols in 12 segments. Coverage of K0 **0.981**; character agreement with the gloss **0.861**; best of 200 shuffled keys (K0 values permuted, seed 1566) **0.188**, mean 0.008. Criterion (coverage >= 0.85, characters >= 0.85 and >= best witness + 0.30) met. Output: `MESURE-H-M01.json`.
- Losses: 2 unidentified signs (S3, S6), "lettres" against the gloss abbreviation "lres", "mille flor" cut at the edge, "namuret" (gloss cut). No error of a K0 value.
- Left out before computing: B2b (no gloss above) and C2 (gloss partly illegible).
- Caveat (honest): the gloss is on the same crops, and a few words ("verite", "malines", "namurcensis", "trahi") were glimpsed while the cipher was transcribed. The order of freezing was respected, but blindness is not total.
- Probes outside H, not counted: Ms 92 v124, v170 and Ms 90 v274 (11 Sep 1564) decode with the same key.

## Freeze: local only

The convention of pull request #1014 (the freeze manifest must have left the machine before the measure) was **not respected**: hashes were written to local files only; this pull request is their first public appearance.

## Three passages without a gloss

A survey of the unprinted billets (Ms 92 f. 78-97 of April 1566, f. 107-110 of 5 May 1566) found almost every enciphered word glossed at the time (so the text exists in the manuscript, unprinted but not undeciphered). Three passages have no gloss, listed in `M02-nonglose-chiffre.txt` (frozen `806bac7c...`) and decoded letter by letter with K0 by `decode_m02.py`: U1 = **Hames** (f. 78r, Nicolas de Hames, herald of the Golden Fleece; count sure 5 of 5, though the word was glimpsed before the freeze), U2 = **Hinc?rt** (f. 78r, probably Hincart, probable), U3 = ... **ennes** (f. 109v-110r, "for the reward ... the thousand"; unresolved, 2 signs not read). Numbers 40 and 2 are not in the key. This is three words, not a reading.

## Replay

`python3 -I replay_morillon.py` (standard library) checks seven frozen hashes, runs the frozen `measure_m01.py` (200 witnesses included), confirms its output is identical to `MESURE-H-M01.json` (coverage 0.9813, characters 0.8614, best witness 0.1881, valid) and decodes the three passages. It replays the measure of 4 Nov 2026; it is not a new one. On Windows run `python -I -X utf8 replay_morillon.py` (the frozen scripts open files with the locale encoding).

## Reservations

Model reader only, no human second reader; blindness partial (see Measure); K0 transcribed from one sheet that may be a later copy; some person entries blank or doubtful ("Strile (?)", "Portessain (?)"); a census of every enciphered word of Ms 92 at full resolution was not done.

## Files

`K0-chiffres-morillon.tsv` (the key), `H-v126-chiffre.txt` and `H-v126-glose.txt` (held-out cipher in K0 ids and its interlinear gloss), `M02-nonglose-chiffre.txt`, `measure_m01.py`, `decode_m02.py`, `MESURE-H-M01.json`, `replay_morillon.py`, `profile.json`, `SHA256SUMS`. Text only; nothing derived from an image.

## Remaining gaps

- enciphered passages of the other letters of Ms 92 (f. 78-97, 105-118, 129-136 and others) are not transcribed or compared with their glosses - blocker: workable; needs a line-by-line pass at full resolution; the glosses already give their text.
- Ms 92 f. 223 (Morillon to Damblain, catalogue id 4275) not tested with K0 - blocker: workable; views 406-409 to open in full.
- numbers 40 and 2 and a few person entries have no value in the key; two signs (S3, S6) of the held-out sheet unidentified - blocker: no-key-material.

## Escalation

- [x] siblings - the other letters of Ms 92 and probes of Ms 90 were surveyed at half-page resolution.
- [x] clear-pages - the interlinear decipherments and Poullet's print are the reference of the test.
- [x] known-keys - the key sheet of the same correspondence is the key tested; Poullet's partial key compared.
- [ ] print - Poullet t. I read through OCR only; Castan, Van Durme, Cryptiana, Lasry/Biermann and the Schmeh blog not searched site by site.
- [n/a] key-rebuild - the key is given by the sheet; no value learned from the letters.
- [n/a] retry - K0 was not re-fitted after the single measure, by protocol.

## Next

Open Ms 92 views 406-409 and test K0 on f. 223 (catalogue id 4275); census the enciphered words of Ms 92 against their glosses at full resolution; check Castan and Van Durme for a published key sheet.

Prepared with Claude agents.

# taphos415: Jerusalem, Taphos cod. 415 (1625/1626): the three words left unread in the cipher colophon of Laurentios of Cyprus

Status: finished (24-letter Greek Atbash applied unchanged to the printed catalogue text; 23/23 letters, 3/3 words).

Jerusalem, Library of the Greek Orthodox Patriarchate, Taphos (Panagios Taphos) cod. 415, colophon at the end of the *Life of St. John the Almsgiver*, dated 28 December 1625/1626. Printed by Athanasios Papadopoulos-Kerameus, *Ἱεροσολυμιτικὴ Βιβλιοθήκη* I (St. Petersburg, 1891), p. 415 (page image checked on Archive.org item `ierosolymitikes-bibliotheke-athanasios-papadopoulos-kerameus-2`, `pk1.pdf` p. 465).

## How the cipher works

24-letter Greek Atbash (`α↔ω, β↔ψ, γ↔χ, δ↔φ, ε↔υ, ζ↔τ, η↔σ, θ↔ρ, ι↔π, κ↔ο, λ↔ξ, μ↔ν`), a standard Byzantine/post-Byzantine reversal alphabet (Gardthausen, *Griechische Palaeographie* II, 1913, pp. 301–304). Every cipher letter maps one-for-one to its mirror letter in the 24-letter Greek alphabet, keeping the original accents and word stops:

- `ξωθυμζ´πκε` -> `ξ=λ, ω=α, θ=ρ, υ=ε, μ=ν, ζ=τ, π=ι, κ=ο, ε=υ` -> **Λαρεντίου** (vernacular spelling for Λαυρεντίου)
- `νκμωγκέ` -> `ν=μ, κ=ο, μ=ν, ω=α, γ=χ, κ=ο, ε=υ` -> **μοναχοῦ**
- `οειθύκε` -> `ο=κ, ε=υ, ι=π, θ=ρ, υ=ε, κ=ο, ε=υ` -> **Κυπρέου** (phonetic spelling for Κυπραίου)

## What was happening

In December 1625/1626, the Cypriot monk Laurentios copied a *Life of St. John the Almsgiver* (Patriarch of Alexandria, himself a Cypriot from Amathus) in a manuscript now preserved in the Taphos collection of the Greek Orthodox Patriarchate of Jerusalem. At the end stands a note which Papadopoulos-Kerameus calls cryptographic. He read it ("which I read thus"): the Life was written by Laurentios, hieromonk, of Cyprus, on 28 December 1625, and "you who read, pray also for me". There he printed three words as they stand (`ξωθυμζ´πκε· νκμωγκέ· οειθύκε`). In 24-letter Atbash they give the name, the rank and the homeland: "pray also for me, Laurentios, monk, of Cyprus". He does not say which cipher the rest of the note uses, and he does not print its cipher letters.

## Earlier work

Papadopoulos-Kerameus (1891, p. 415) read the cipher note and printed his reading. Only these three words he printed in cipher, without a word on them. The reading of the rest of the note is his. Upstream project sweep `research/sweep_2026-12-27_unread_in_print_2` noted the entry briefly under "After 1500" ("Saba [sic: Taphos] 415, a few words left"). No earlier decipherment was found in Papadopoulos-Kerameus, Gardthausen, DECODE, or web searches.

## Verification

- **Replay (`docs/_replay.py taphos415 --check`):** 23 of 23 letters (100%), 3 of 3 words exact, 0 unmarked differences.
- **Control (`control.py`):** tested against 20,000 random 24-letter involutions scored with `lang/lm.py` (`el-phonetic`): key -3.172/letter vs 20,000 random 24-letter involutions (median -8.054, best -3.106, 1/20,000 at or above, p = 0.0001).
- **Print witness:** verified directly against the rendered page image of Papadopoulos-Kerameus I (1891), p. 415 (Archive.org public scan; no image committed). The manuscript leaf itself (Jerusalem, Taphos 415, also filmed in the Library of Congress Jerusalem Patriarchate microfilm series) has not yet been inspected.

## Remaining gaps

- Original manuscript folio image of Taphos cod. 415 not yet checked against Papadopoulos-Kerameus's 1891 print — blocker: `needs-physical-access` (Library of Congress Jerusalem microfilm or Patriarchate photograph would confirm the printed accents and letterforms).

## Transcription doubts

- None in the printed text (`ξωθυμζ´πκε· νκμωγκέ· οειθύκε` is cleanly printed in P-K I, p. 415; accents and the raised prime on `ζ´` sit over the cipher letters where the plaintext vowels carry stress).

## Escalation

- [x] siblings: all five volumes of Papadopoulos-Kerameus (*Hierosolymitike Bibliotheke* I–V) checked via printed index images and text layers; sibling Greek Atbash note in `mpt562b` (linked).
- [x] clear-pages: the rest of the note, in the reading of Papadopoulos-Kerameus, names Laurentios, hieromonk, of Cyprus. This agrees with the decoded name, rank and homeland.
- [x] known-keys: 24-letter Greek Atbash fits 23/23 letters unchanged.
- [x] print: checked Papadopoulos-Kerameus I (1891) p. 415 page image; no prior reading found.
- [n/a] key-rebuild: standard published system.
- [x] retry: checked letter by letter on the rendered P-K I p. 415 scan.

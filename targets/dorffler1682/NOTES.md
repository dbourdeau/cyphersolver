# dorffler1682: Simon Dörffler to King Charles XI of Sweden, Kraków, 6 December 1682 (catalogue 1772)

**Status:** Read with the known original Riksarkivet key (`key_original.json`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and independently blind-verified by an independent AI session (the contributor's tooling) on fresh high-resolution Riksarkivet IIIF crops (`VERIFY.md`).

This target pairs with `targets/dorffler1689/` (catalogue `#1773`) and responds to the maintainer's 2 Dec 2026 note in `research/dudout_dorffler1773/original_key/README.md` (*"Catalogue 1772 (19/100, 1680-1683) and 1773 (19/102, 1686-1689) record this key in vetting.key_held. With the key held, 19/100-103 become candidates for a reading with the known key; no target has been opened"*).

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Kraków (*Crakaw*), 6 December 1682 (dated on `R0003594_00305` left)
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`), image `00304` (right) [closing & date on image `00305` left]
  - Image 304: <https://sok.riksarkivet.se/bildvisning/R0003594_00304>
  - Image 305: <https://sok.riksarkivet.se/bildvisning/R0003594_00305>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003594/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** Carries a contemporary Stockholm chancery interlinear decipherment in pale ink above the cipher lines. Direct mechanical decoding with `key.tsv` reproduces all 23 lines (268 tokens) independently and corrects earlier automated transcription errors (such as `261` *Brandenburg*, previously misread as `201` *ohn*, and `165` *er* in *erreget*, previously misread as `105` *lu*).

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20 (`1680- S. Dörfler (a=14)`), ordered copy RA-FF 2026/100525 (24 Nov 2026).
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (`data/key_original.json`, commit `5916c9a`, CC BY 4.0), copied from `research/dudout_dorffler1773/original_key/key_original.json` (sha256 `c75edf5c2b34e9442dfdc3bd050c8b578627dc32816f8923372ee134999b7db2`) into `key.tsv`.

## Prior-Print Check

Web searches for Simon Dörffler's 6 December 1682 Kraków despatch returned no published edition or transcript. *Svenskt Biografiskt Lexikon* notes only that Dörffler relocated to Kraków in 1682 and began using a cipher key in October 1682.

## Historical Significance

Written from Kraków in December 1682—just two months after Dörffler began encrypting his despatches and nine months before King John III Sobieski led the relief of Vienna (September 1683)—this despatch captures **Great Power diplomatic disinformation on the eve of the Great Turkish War**. Rumors had been circulating in Poland of an imminent Swedish–Polish alliance and Swedish war preparations against Muscovy (`304L`). Dörffler diagnoses the rumors as a deliberate *Eclat* engineered jointly by **Austria** (to alarm **France** and **Brandenburg**) and **Poland** (to pressure **Muscovy** ahead of the *Tractatus Pacis perpetuae* negotiations, which culminated in the 1686 Eternal Peace). He observes that if Warsaw genuinely (*tout de bon*) sought a Swedish alliance, they would have dropped him a discreet hint instead of staging public leaks—especially while *"almost incessantly one courier (`Goniec`) after another arrives from Moscow to spy out what Poland has in mind."*

## Contributor

Transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by an independent AI session (the contributor's tooling). Original key transcription by **Mike German (Steps Ventures)** (CC BY 4.0).

## Checked here (maintainer review, round 20, 7 Dec 2026)

- `key.tsv` equals `research/dudout_dorffler1773/original_key/key_original.json` on all 334 values (nulls 1-13, 155, 349 up are in `decode.py`).
- `decode.py` re-run on a copy reproduces `decryption_1682-12-06.txt` byte for byte; the transcription holds 268 code groups, 100 distinct (the `{}` bridges left out).
- Image `R0003594_00304` viewed at 1600 px (Riksarkivet IIIF): 23 numeric lines on the right page and the Stockholm clerk's interlinear decipherment above them; the gloss agrees with the reading where legible (nunmehr auf den schluss damit stünde, Politique, Brandenburg, raison, tout de bon, per indirectum, Gesantschafft, rebus sic stantibus, Goniec). Digits were not recounted line by line, and image 305 (date line and clear closing) was not viewed; the closing paragraph of the translation is the contributor's.
- Class "read" (this passage, image 304 right; the left page of the opening is not read): 94 cipher words (127 words less 33 clear, counted by whitespace, E. K. Mt. as three words; 13 clear bridges), none a hole; the one emended group (line 1, 15 on the image against the 16 the sense wants, `sc[h]lus`) is a one-digit slip against the surviving period key (README Conventions, 14 Nov 2026) and counts as read under that rule although the image shows 15 (the key value 16 is supplied by the rule, not confirmed on the image).
- The model name and version of the contributor's verifying tool, and a local file path, were removed from `NOTES.md` and `VERIFY.md`; `profile.json` credits the tool generically.

## Transcription doubts

- 15 (line 1, 4th group of `150.27.33.16.22.105...`) - read: 16 (c) in *Schluß*; checked: image (the 1600 px view and the blind second pass both lean to 15, giving `sbhlus`), decode (16 gives *schlus*, the gloss reads *schluss*); probable, a one-digit slip by the encipherer against the period key
- 165 or 105 (line 10, `33.165.122.87...`) - read: 165 (er) in *erreget*; checked: image (blind second pass: a horizontal stroke crosses the middle digit), decode (105 lu gives *slureget*); probable
- 34 or 54 (line 19, `87.126.28.34.33...`) - read: 34 (t) in *Gesantschaft*; checked: image (blind second pass prefers 34), decode, interlinear gloss (*Gesantschafft*); sure
- 105 or 103 (lines 12-13, *schlussen*) - read: 105 (lu) as written; checked: image (blind second pass: period spelling, or 103 li), decode; sure as a spelling, the word is *schlüssen* either way
- 261 (line 5) - read: 261 (brandenburg), not 201 (ohn); checked: image (upper stroke, the interlinear gloss reads Brandenburg), decode, blind second pass; sure

## Remaining gaps

None that bar the class: every cipher word reads. Not done: a person's comparison of the 268 groups with the images, and the clear closing paragraph (image 304 bottom, 305) is not transcribed here (blocker: needs-physical-access for a person's check; the transcription is by AI sessions only).

## Escalation

- [x] siblings: Diplomatica Polonica 19/100-103 hold more Dörffler despatches (catalogue 1772, 1773); 1773 is read in part in `targets/dorffler1689/`; the rest of the volumes are open, see `research/dudout_dorffler1773/`
- [x] clear-pages: the despatch has clear bridges and a clear close; the Stockholm interlinear decipherment is on the page and agrees
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied
- [x] print: the contributor's web searches found no edition; not repeated here
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the four doubtful digits were retried against the key (see Transcription doubts)

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0. Transcription, decipherment, reading and translation: minimumnz, with AI sessions (PR #1439); contemporary decipherment: the Stockholm chancery.

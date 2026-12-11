# Philip II to Juana of Austria, Brussels, 30 July 1556: the cipher panel aligned with Lobo Cabrera, opening and close read

Status: in progress (maintainer review of 9 Dec 2026, round 27: the reading stands as read in part, but the folder still lacks the unedited decryption, a consistent key file and the timestamp files; see « Maintainer review » and « Remaining gaps »).

Contributor's summary: read in part (Brice Dudout, 9 Dec 2026). About 93 cipher words: 76 certain (0.82), 8 probable, 9 unresolved. About 47 of the certain words are controlled by Lobo Cabrera's printed quotation. Key G is identified but NOT validated: one pre-registered measurement failed (0.747), and a second was not run (holdout too short). No reading_review is proposed.

Lead #4733 (Daniel Bourdeau, catalogue of 8 Dec 2026).

## Document
Archivo General de Simancas, Estado, Negociación de Flandes, leg. 513, docs. 20-23. Philip II to his sister Juana of Austria, Princess of Portugal and regent of Spain, Brussels, 30 July 1556 ("De Bruselas a XXX de Julio 1556").
- Seen only through the facsimile panel printed by Wanruo Luo, "Las cifras de Juana de Austria durante la regencia (1554-1559)", Estudios Románicos 34 (2025), pp. 105-114, figure on p. 113 (doi:10.6018/ER.615151). The panel is the end of the dispatch: 12 cipher lines between the clear salutation and the dated closing.
- No PARES description of leg. 513 was found, so the original leaves were not inspected. Whether docs. 20-23 include a contemporary decipherment is unknown. Lobo Cabrera quotes the dispatch in clear, which suggests that one exists.

## Prior work
- M. Lobo Cabrera, *Doña Juana de Austria. La princesa gobernadora* (Valladolid, EdUVa, 2020), p. 165, n. 644 ("A.G.S., Estado, leg. 513, fs. 20-23"). He quotes about 45 words: "… para intentar hazer algún salto hazia Navarra y aunque el no se afirma en ella todavía me ha paresçido scrivirlo a V.Al. para que luego mande avisar al duque de Alburqueque que esté con el recato que conviene y provea a las fronteras…". He paraphrases the context (an ambassador's report that "Monsieur Vendôme" is raising troops).
- Luo 2025 prints the reconstructed cipher G table and this panel, without a plaintext.
- Tomokiyo (Cryptiana, spanish3.htm) gives a provisional reconstruction of the same system from Gómez Suárez de Figueroa's letters of 4 Sept 1556. He identifies it with the Cardinal of Burgos–Philip II fragment printed by Meister (1906), p. 217.
- No reading of the panel was found in DECODE, Lasry or Cryptiana (Daniel's vetting of 7 Dec), nor in this repository.

## System
Luo's cipher G is a syllabic cipher. An Arabic-numeral base gives the vowel (9 8 7 6 10 = a e i o u for p/q/r/s/t; S 4 3 Z I for b/c/d/f/g), and dots and strokes give the consonant. There is a homophonic single-letter alphabet (ot = n, u+ = l, ∞/no = e, à = o, yo: = r, ꝛo = a), doubles (λe = ll, λu = rr), nulls with a diaeresis, and a nomenclator of Latin-looking codes (notug3 embaxador, Et Francia, rand Vuestra, effe aviso, Dar duque, Se para que, ta gente, potens Su Magestad, dum galera).
- It is the same cipher as Tomokiyo's "Suarez de Figueroa cipher (1556)" and as Meister p. 217. The glossed Figueroa letters AGS Estado 1385/39 and 1385/41-42 (PARES 3564683, 3564710) confirm potens = su Magestad and dum = galeras.
- It is not derived from the Imperial cipher of 1544-1554 or from the Imperial cipher of 1555 (Meister no. 76). Those use a consonant base with a vowel indicator; G inverts the principle.
- It fits the short interval between Philip's decision of 24 May 1556 to change his father's cipher and the general cipher Cg.1 of 8 Nov 1556.

## Reading
See reading.md. The new parts are the opening and the close:
- Opening: the chapter of the ambassador's letter, the warning that "Mosiur de Vandoma levanta … quantidad de gente".
- Close: "de manera que no pueda suceder algún inconveniente".
The middle (c05-c10) is aligned with Lobo's quotation. Spelling differences: Lobo has "paresçido" where the cipher gives "parescido", and "Alburqueque" where it gives "Alburquerque".

## Key and validation
- key_G_working.tsv is the working key, not frozen for this target.
- validation.txt records the two pre-registered single measurements on Figueroa's glossed letters. The first failed (S = 0.747, controls max 0.444). The second was not run because its holdout was too short (115 characters).
- The limiting factor is image resolution (about 22 px per line in the printed panel, 1283 px PARES views), not the structure of the key.

## Sign names
Digits with dot or stroke positions: "8." dot right, ".8" dot left, "8̇" dot above, "4̣" dot below, "8̄" bar. Letter-like signs are named by shape (ot:, uy+, yo:, ꝛo, mh, ẋ, x., Ḋ, Ꝥ). Nomenclator codes are written as they appear.

## Images
No images are included. PARES images (Archivos Estatales) are cited only. Luo's facsimile is in the open-access article.

## Maintainer review (9 Dec 2026, round 27: PR #1542)

- Not checked on the image: Luo's article (revistas.um.es) and PARES were not reachable from the maintainer's session, so the transcription of the panel and the alignment with Lobo Cabrera were not compared with the facsimile or the book here.
- Recount of `reading.md` (sure words; `{x}`, `‹x›` and the restored `[s]` of « fronteras » are holes; split words counted once; « {y de lo} » three words; each unresolved run one word, extent unknown): about 80 sure of about 95 cipher words (0.84). The contributor's 76 of 93 (0.82) is kept as the stated, more cautious figure. About 47 of the sure words (c05-c10) are aligned with Lobo Cabrera's printed text rather than read from the key alone.
- Method changed from « read after matching with key from external sources » to **« read with known key »**: Luo's table of cipher G is the key already identified for Juana's regency correspondence, and Luo prints this panel with it; Lobo Cabrera's quotation is known plaintext for half the panel. `first_break` changed from « unpublished prior » to false: part of the text (c05-c10) was printed in 2020.
- `key_G_working.tsv` is not consistent: `tt` is listed twice (« ? » unresolved and « no » certain) and `θ` twice (« no » and « pro », both probable). The key used by the reading has to be one file with one value (or stated alternatives) per sign.
- No unedited decryption (the key applied sign by sign to `transcription.txt`), so the reading cannot be replayed against the key (README Conventions, 16 Nov 2026); no `outcome.texts`; no `reading_review`.
- `validation.txt` quotes hashes truncated and keeps the `.tsq`/`.tsr` files « in the contributor's dossier »: the stamps cannot be checked from the repository. The failed measurement (S = 0.747 < 0.85) stays as a failure.
- Lead #4733 is in `research/leads.json` (not in `catalogue.json`); no catalogue change.

## Remaining gaps

- c03 unresolved run « s ti pi de s :8 me s re », c01 « cüy+ » and « ∓ », c03 « ra », c05 « ẋ » - blocker: illegible; the only image is Luo's printed panel (about 22 px per line); leg. 513 is not on PARES. Extent unknown.
- Probable words {y de lo}, {verá}, {tenido}, {Mosiur}, {quantidad}, {intentar}, {fronteras}, {inconveniente} - blocker: illegible; resolution of the printed panel; also needs the key file made consistent.
- Docs. 20-23 beyond the panel, and whether they hold a contemporary decipherment (Lobo Cabrera quotes the dispatch in clear) - blocker: needs-physical-access; AGS Estado leg. 513 is not digitised.
- Unedited decryption, consistent key file, timestamp files - blocker: not-attempted; asked of the contributor.

## Escalation

- [ ] siblings: Luo's other panels and the other letters of leg. 513 not examined here.
- [n/a] clear-pages: only the printed panel is available; the dispatch's clear salutation and closing are outside the cipher.
- [x] known-keys: Luo's cipher G, Tomokiyo's Suárez de Figueroa reconstruction and Meister p. 217; the Imperial ciphers of 1544-1554 and 1555 ruled out.
- [x] print: Lobo Cabrera 2020 p. 165 n. 644 (c05-c10 in clear), Luo 2025, Tomokiyo, DECODE, Lasry: no reading of the opening and close.
- [x] key-rebuild: Luo's table corrected by alignment with Lobo Cabrera and with Figueroa's glossed letters (one pre-registered measurement failed, one not run).
- [ ] retry: once the key file is consistent, decode the panel sign by sign and regrade the probable words against that decryption.

## Transcription doubts

- Unresolved signs listed above (c01, c03, c05) - read: kept as ‹x›; checked: image (printed panel, by the contributor's agents), decode; not checked by the maintainer (no access to the facsimile from this session).
- 8 / 8. / 8' and 9 (pa or ta) - read: by context and by Lobo's text where it overlaps; checked: decode, Lobo Cabrera (c05-c10); outside c05-c10 no independent transcription exists.

# Philip II to Juana of Austria, Brussels, 30 July 1556: the cipher panel aligned with Lobo Cabrera, opening and close read

Status: in progress (recount of 20 Dec 2026: key file made consistent, unedited decryption added, strict measured count 73 of 95 cipher words, 0.768, below the 0.80 of the open-avenues tier; ten of the holes are workable on Luo's facsimile, which this session could not reach; see « Recount of 20 Dec 2026 » and « Remaining gaps »). Earlier: maintainer review of 9 Dec 2026, round 27.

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
- key_G.tsv is the key used (20 Dec 2026, one value per sign); key_G_working.tsv is the contributor's working key, kept as sent, not frozen for this target.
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

## Recount of 20 Dec 2026 (key file, unedited decryption, strict count)

Files added: `key_G.tsv` (the key used, `outcome.key_file`), `scripts/decrypt.py` and its output `decryption.txt` (the
key applied sign by sign to `transcription.txt`, nothing corrected), `alignment.tsv` (every sign of the transcription
assigned to a word or a null), `scripts/count.py` and its output `count.txt`. `reading.md` rewritten with the holes
marked against the key. `key_G_working.tsv` is kept as the contributor's working file; it is not the key used.

- **Key file.** One row per transcribed sign (83 signs, all covered), one value each. Where Luo's table gives a value
  the key keeps it; where the reading needs another value for the same transcribed label, that value is listed in
  `panel_alternatives` and a word that needs it is a hole (README Conventions, 16 Nov 2026: a second value chosen for a
  sign). The duplicate rows of the review are resolved from Lobo Cabrera's text: tt = no (c07 «no»), θ = pro (c10
  «provea»; Luo's θ̣, the dot taken as missed).
- **The labels conflate signs.** Inside Lobo's passage his text needs three values for the label `8̄` (re in
  parescido and recato, que in aunque and «el recato que», te in Alteza and esté), three for `ż` (co, do, go), two for
  `8.` (se, ca), `Ḋ` (ze, zi) and `à` (o, a). Outside it the reading takes `9` as ta (carta, esta, levanta) where Luo
  and Lobo's «para», «parescido» give pa, and `8` as ca and te where Luo gives pe. In Luo's system the vowel is fixed
  by the base digit and the consonant by a dot or stroke, so these are most likely dot and stroke positions the
  transcription did not separate at about 22 px per line, not homophones. They can only be settled on the image.
- **Count** (`count.txt`): 95 cipher words, **73 read (0.768)**, 22 holes. Outside Lobo's passage 31 of 51 (0.608);
  inside 42 of 44 (intentar and fronteras hold a sign with no value). Inside the passage the key's first values spell
  32 of 44 words. The earlier 0.82 (contributor) and 0.84 (review) graded words by the transcriber's labels; ten of
  those words become holes here, and «y de lo» becomes read (ç = y is confirmed twice by Lobo's text).
- **Replay** (`replay.py`, `python docs/_replay.py philip1556`): 61 of 92 cipher words are the key's output, 3 differ
  with a mark, 20 unread; 2 unmarked rows are an alignment artefact at c09 «que esté» (`8̄ ∞ ρ 8̄`, one 8̄ more than
  Lobo's «esté» needs), not an emendation.
- **Image check not possible from this session.** revistas.um.es (Luo's article), doi.org and uvadoc.uva.es (Lobo
  Cabrera's book) were refused by the session's network proxy, and no browser was available; archive.org has no copy
  of the article PDF. This is a network limit of the session, not a bot check and not an outside blocker: the article
  is open access. Next session with access: open p. 113 at full resolution and separate the marks on 8̄, 8, 9, ż, 3.
- **Timestamp files.** The contributor's `.tsq`/`.tsr` files for the two pre-registrations of 8 Dec are not in the
  repository. The first test failed and is reported as failed; the second was not run. Neither supports any claim
  of the reading, so their chronology is not needed and no gap is kept for them. No new held-out test was made: the
  candidate passages (Figueroa's glossed letters, PARES 3564683, 3564710, 3564773) are on PARES, not reachable here.

## Remaining gaps

- Ten words that the key file does not spell as transcribed: capitulo, carta, recibido (c02), esta, Alteza (c03-c04), que (c04, c11), Vandoma, levanta (c05), suceder (c11) - blocker: workable; separate the dot and stroke positions on 8̄, 8, 9, ż and 3 (and value 4̇) on Luo's facsimile p. 113, which is open access but was refused by this session's network; if they cannot be told apart at the panel's resolution, the blocker becomes illegible.
- Words with an unvalued sign: vera (∝), tenido (r = ni panel-only, 8̄ = te), Mosiur (Ⱥ, ꝛ.), quantidad (ṡ, 7 = ti), intentar (∴8), fronteras (.9, no s), inconveniente (ẑ) - blocker: illegible; signs not in Luo's table as transcribed, resolution of the printed panel.
- c01 «cüy+» and «∓», the c03 run «s ti pi de s :8 me s re», c03 «ra», c05 «ẋ» - blocker: illegible; the only image is Luo's printed panel (about 22 px per line). Extent unknown.
- Docs. 20-23 beyond the panel, and whether they hold a contemporary decipherment (Lobo Cabrera quotes the dispatch in clear) - blocker: needs-physical-access; no PARES description or images of AGS Estado leg. 513 found (contributor; none in `research/pares_ags/hits.jsonl`); PARES not reachable from this session.

## Escalation

- [x] siblings: Figueroa's glossed letters in the same cipher (AGS Estado 1385/39, 41-42, 45) examined by the
  contributor and used for the key and the failed held-out test; Luo's other panel (philip1559) is cipher B, not G;
  the other letters of leg. 513 are not online as far as found.
- [n/a] clear-pages: only the printed panel is available; the dispatch's clear salutation and closing are outside the cipher.
- [x] known-keys: Luo's cipher G, Tomokiyo's Suárez de Figueroa reconstruction and Meister p. 217; the Imperial ciphers of 1544-1554 and 1555 ruled out.
- [x] print: Lobo Cabrera 2020 p. 165 n. 644 (c05-c10 in clear), Luo 2025, Tomokiyo, DECODE, Lasry: no reading of the opening and close.
- [x] key-rebuild: Luo's table corrected by alignment with Lobo Cabrera and with Figueroa's glossed letters; made into one consistent key file on 20 Dec 2026 (`key_G.tsv`). One pre-registered measurement failed, one not run.
- [x] retry: 20 Dec 2026, the panel decoded sign by sign with `key_G.tsv` (`decryption.txt`) and every word regraded against it (`alignment.tsv`, `count.txt`): 73 of 95.
- [ ] image: the doubtful marks re-checked on Luo's facsimile at full resolution (not reachable from this session).

## Transcription doubts

- Unresolved signs listed above (c01, c03, c05) - read: kept as ‹x›; checked: image (printed panel, by the contributor's agents), decode; not checked by the maintainer (no access to the facsimile from this session).
- 8 / 8. / 8' and 9 (pa or ta) - read: by context and by Lobo's text where it overlaps; checked: decode, Lobo Cabrera (c05-c10); outside c05-c10 no independent transcription exists.
- 8̄, 8, 9, ż, 3, 8., Ḋ, à (one label for two or three values; `key_G.tsv`, panel_alternatives) - read: the key's first value in `decryption.txt`, the other value in the reading as a hole; checked: decode, Lobo Cabrera (c05-c10); not checked on the image (facsimile not reachable on 20 Dec 2026). Kept as holes.

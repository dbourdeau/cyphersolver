# Philip II to Juana of Austria, Brussels, 30 July 1556: the cipher G panel deciphered with Luo's table and Lobo Cabrera's quotation

Status: read: 92 of 96 cipher words (0.958), recount of 27 Dec 2026 with Luo's single letters (p. 111; see the end of this file). Written up 20 Dec 2026 (docs/philip1556.html) at 90 of 96 (0.938). The 92/96 of the image check counted hazia and fronteras as read; the write-up recount makes both holes (see « Maintainer decisions, 20 Dec 2026 »).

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
See reading.md (revised 20 Dec 2026 on the facsimile). The new parts, beyond Lobo Cabrera's quotation of c05-c10, are the opening and the close:
- Opening: "Por el capítulo de una carta de mi embaxador en Francia que he recibido y de lo … deste mes, que yrá con esta, verá Vuestra Alteza el aviso que él havía tenido de que Mossiur de Vandoma levanta … quantidad de gente".
- Close: "de manera que no pueda suceder algún inconveniente".
Differences from Lobo's text: the cipher has "parescido" (Lobo "paresçido"), "Alburquerque" (Lobo "Alburqueque"), "escrivirlo" (Lobo "scrivirlo"), and a "de" after "intentar" that Lobo does not print.

## Key and validation
- key_G.tsv is the key used (20 Dec 2026, one value per sign); key_G_working.tsv is the contributor's working key, kept as sent, not frozen for this target.
- validation.txt records the two pre-registered single measurements on Figueroa's glossed letters. The first failed (S = 0.747, controls max 0.444). The second was not run because its holdout was too short (115 characters).
- Luo's printed table (p. 112) is the key applied; it was compared with the panel sign by sign on 20 Dec 2026. The held-out tests concerned the contributor's rebuilt key G and G2, not Luo's table as applied here; no held-out test covers key_G.tsv.

## Sign names
Digits with dot or stroke positions: "8." dot right, ".8" dot left, "8̇" dot above, "4̣" dot below, "8̄" bar. Letter-like signs are named by shape (ot:, uy+, yo:, ꝛo, mh, ẋ, x., Ḋ, Ꝥ). Nomenclator codes are written as they appear.

## Images
No images are included. PARES images (Archivos Estatales) are cited only. Luo's facsimile is in the open-access article. The page shows no image of the cipher: a crop of Luo's facsimile (p. 113) made for the write-up on 20 Dec 2026 was taken out on 23 Dec 2026, because the licence of the figure has not been checked.

## Maintainer review (9 Dec 2026, round 27: PR #1542)

- Not checked on the image: Luo's article (revistas.um.es) and PARES were not reachable from the maintainer's session, so the transcription of the panel and the alignment with Lobo Cabrera were not compared with the facsimile or the book here.
- Recount of `reading.md` (sure words; `{x}`, `‹x›` and the restored `[s]` of « fronteras » are holes; split words counted once; « {y de lo} » three words; each unresolved run one word, extent unknown): about 80 sure of about 95 cipher words (0.84). The contributor's 76 of 93 (0.82) is kept as the stated, more cautious figure. About 47 of the sure words (c05-c10) are aligned with Lobo Cabrera's printed text rather than read from the key alone.
- Method changed from « read after matching with key from external sources » to **« read with known key »**: Luo's table of cipher G is the key already identified for Juana's regency correspondence, and Luo prints this panel with it; Lobo Cabrera's quotation is known plaintext for half the panel. `first_break` changed from « unpublished prior » to false: part of the text (c05-c10) was printed in 2020.
- `key_G_working.tsv` is not consistent: `tt` is listed twice (« ? » unresolved and « no » certain) and `θ` twice (« no » and « pro », both probable). The key used by the reading has to be one file with one value (or stated alternatives) per sign.
- No unedited decryption (the key applied sign by sign to `transcription.txt`), so the reading cannot be replayed against the key (README Conventions, 16 Nov 2026); no `outcome.texts`; no `reading_review`.
- `validation.txt` quotes hashes truncated and keeps the `.tsq`/`.tsr` files « in the contributor's dossier »: the stamps cannot be checked from the repository. The failed measurement (S = 0.747 < 0.85) stays as a failure.
- Lead #4733 is in `research/leads.json` (not in `catalogue.json`); no catalogue change.

## First recount of 20 Dec 2026 (before the image check; superseded)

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

## Image check of 20 Dec 2026 (Luo's facsimile and table)

Once the session's network allowed revistas.um.es, Luo's PDF was fetched (`https://revistas.um.es/estudiosromanicos/article/download/615151/376631`)
and its embedded images extracted with `pdfimages`: the panel of p. 113 is a 798 x 322 px JPEG at 150 dpi (the same
image the contributor worked from), the table of cipher G on p. 112 a 551 x 473 px image. The images were looked at
enlarged (5 to 12 times, contrast stretched, no overlay); they are not committed (`.gitignore`, scratch only).

- **Luo's table settles the merged labels.** It prints, among others: ca as a slanted 8, pe an upright 8, que 8 with a
  dot above, re 8 with a dot below and a bar, se 8 with a dot right, te 8 with a dot left; pa a plain 9, ta a crossed
  9; co z with a dot above, do z with a dot below, go z with a colon; bi 3 (not di), ce 4 with a dot above, de 4 with a
  dot below; ve x with dots above and below; fro θ with a dot left, pro θ barred with a dot below; ss a barred A; and
  eight nulls, among them 8 with a diaeresis, «üꝑ», a triangle with a diaeresis, a z-shape with a diaeresis and «äꝑ».
- **The panel follows the table.** The hand draws a short stroke on top of most 8s, which the first transcription wrote
  as one label 8̄; the dot decides the value. Checked one by one: que in c03, c04 (twice), c06, c09, c10, c11 (dot or
  stroke above); re in c02 recibido, c07 parescido, c10 recato (dot below); te in c04 tenido, c08 and c03 Alteza, c09
  esté, c10 fronteras (dot left; c03, c05 and c12 show two dots, `:8`). At c09 the run that the first transcription
  wrote «8̇ 8̇ 8̄» is que, the null 8̈, que: the extra sign that left «esté» one 8 too long is Luo's first null. carta
  (c02), esta (c03), levanta and intentar (c05) have the crossed 9 (ta), para and parescido the plain one. The 8 of
  capitulo, carta and recato is the slanted ca. Vandoma (c05), parescido and recibido have z with the dot below (do),
  luego (c08) z with a colon (go). The first, second and last signs of c01 (every sign but «por»), and the last of c12, are Luo's nulls (the
  contributor's «cüy+», «v̈» and «∓»).
- **New readings.** c01 is null, null, por, null: the cipher opens «Por el capítulo…». c03 «4̣ δ :8 .n δ 8̇ ç 9.»
  reads de s te, me s, que, y ra: «deste mes, que yrá con esta»; «∝ 9.» is ẋ̣ ra, verá; the sign before «Al-» is the
  a-sign ꝕ, so Alteza is whole. suceder (c11) has Luo's ce (4̇). The first sign of intentar and of inconveniente is the
  same accented e, i. c04 «Mossiur» has Luo's ss sign. After «intentar» the key gives «de», which Lobo Cabrera's
  quotation does not print.
- **Count** (superseded by the write-up recount below): 96 cipher words, **92 read (0.958)**, 4 holes. Outside Lobo's passage 48 of 52; inside 44
  of 44 (the key alone spells 41: hazia needs Luo's zi for a sign not separable from ze, the cipher has escrivirlo for
  Lobo's scrivirlo, and the panel's right edge cuts fronteras after «ra»). Replay (`replay.py`): every difference marked.
- The first recount of the same day (73 of 95, below) was made on the first transcription before this check; its key
  file with stated alternatives was replaced by `key_G.tsv` on Luo's table.

## Remaining gaps

- c03 «2 7» between «de los» and «deste mes» - blocker: no-key-material; two signs with no dot, probably the plain figures 27, which the key does not give.
- c05 lone ẋ before quantidad - blocker: no-key-material; the lone va gives no sense; checked on the facsimile.
- hazia (c06), the D with a dot below (Ḍ) - blocker: no-key-material; Luo's table draws ze and zi both with a dot above, the panel's hazer has that D, hazia a D with the dot below; found once; zi comes only from Lobo Cabrera's text.
- fronteras (c10), the s - blocker: illegible; the facsimile cuts the line after «ra»; Lobo prints «fronteras»; the original (AGS Estado leg. 513) is not digitised.
- Docs. 20-23 beyond the panel, and whether they hold a contemporary decipherment - blocker: needs-physical-access; AGS Estado leg. 513 has no PARES description or images as far as found (contributor); not a gap in the reading of the panel.

## Escalation

- [x] siblings: Figueroa's glossed letters in the same cipher (AGS Estado 1385/39, 41-42, 45) examined by the
  contributor and used for the key and the failed held-out test; Luo's other panel (philip1559) is cipher B, not G;
  the other letters of leg. 513 are not online as far as found.
- [n/a] clear-pages: only the printed panel is available; the dispatch's clear salutation and closing are outside the cipher.
- [x] known-keys: Luo's cipher G, Tomokiyo's Suárez de Figueroa reconstruction and Meister p. 217; the Imperial ciphers of 1544-1554 and 1555 ruled out.
- [x] print: Lobo Cabrera 2020 p. 165 n. 644 (c05-c10 in clear), Luo 2025, Tomokiyo, DECODE, Lasry: no reading of the opening and close.
- [x] key-rebuild: Luo's table corrected by alignment with Lobo Cabrera and with Figueroa's glossed letters; made into one consistent key file on 20 Dec 2026 (`key_G.tsv`). One pre-registered measurement failed, one not run.
- [x] retry: 20 Dec 2026, every sign re-checked on Luo's facsimile and table, the panel decoded with `key_G.tsv` (`decryption.txt`) and every word regraded (`alignment.tsv`, `count.txt`): 92 of 96; the write-up recount the same day, with the two D signs of c06 separated and the supplied s of fronteras counted, 90 of 96.

## Transcription doubts

No independent transcription of the panel exists besides the contributor's first one (transcription_contributor.txt); Lobo Cabrera's quotation is the independent text for c05-c10.

- 8 with a top stroke (13 places, the first transcription's 8̄) - read: que, re or te by the dot (above, below, left), one 8̈ null at c09; checked: image (facsimile enlarged), decode, Lobo Cabrera (c06-c10 places); at 150 dpi the dot of c04 «tenido» and c10 «fronteras» is faint, both fit only te.
- 8 slanted vs upright (c02 twice, c10) - read: slanted, ca; checked: image, decode, Lobo (recato); no upright 8 (pe) in the panel.
- 9 crossed vs plain (6 places) - read: crossed = ta in carta, esta, levanta, intentar; plain = pa in para, parescido; checked: image, decode, Lobo (para, parescido).
- z with a dot above, below or a colon (10 places) - read: co (con twice, conviene, inconveniente, c03 run), do (recibido, tenido, Vandoma, parescido), go (luego); checked: image, decode, Lobo (con, conviene, parescido, luego). The c03 run sign shows no dot at this resolution; read co by its form, kept inside the hole.
- c01 every sign but «por» (first, second and last), c12 last sign - read: nulls (Luo's «üꝑ» and z-shaped null with diaeresis); checked: image, decode, Luo's null list; c01 «por» then begins the sentence that c02 continues.
- c03 «:8» and «8̇» in «deste mes que» - read: te, que; checked: image, decode; the same two-dot te is in intentar (Lobo) and inconveniente.
- c03 «∝» - read: ẋ̣ (x with dots above and below), ve; checked: image, Luo's table, decode (verá).
- c03 v̈ꝕ before «Al-» - read: ꝕ (a), no diaeresis visible; checked: image, decode (Alteza), the same sign in havia and «provea a las» (Lobo).
- c05 sign after ṡ in quantidad - read: unlike mh, no value; checked: image, decode (qua n ti da …); kept as a hole.
- c04 ꝛ. in Mossiur - read: no value; checked: image, decode (mo ss … u r), Luo's table; kept as a hole.
- c08 «6mo» - read: δ (s) and mo (c); checked: image, decode (escrivirlo), Lobo (scrivirlo).
- c10 end - read: the panel's edge cuts after «ra»; checked: image, decode (fro n te ra), transcription (Lobo Cabrera's text); Lobo gives «fronteras»; counted a hole (supplied s).
- c06 D of hazer vs D of hazia - read: Ḋ (dot above, ze) and Ḍ (dot below, no value in Luo's table); checked: image (facsimile enlarged 16x, write-up session), decode (ha ze r; ha <Ḍ> a), Luo's table (ze and zi both drawn with a dot above), Lobo (hazer, hazia); hazia counted a hole.

## Maintainer decisions, 20 Dec 2026

Write-up session (swarm, branch swarm/philip1556). Luo's PDF was fetched again and the panel (p. 113) and the table
(p. 112) looked at enlarged (up to 16 times, native pixels); images in scratch only, not committed.

- **hazia is a hole.** The two D signs of c06 differ on the panel: hazer has the dot above, hazia a dot below. Luo's
  table draws ze and zi both with a dot above (they differ in the shape of the D), so the dot-below D has no value in
  her table, and zi is taken from Lobo Cabrera's text. The transcription now writes it Ḍ (`transcription.txt`,
  `key_G.tsv`: `?`, alternative zi); `Ḋ` keeps ze with no alternative. By README Conventions (16 Nov 2026, a second
  value chosen for a sign or a value taken from context is marked and is a hole) the word is a hole. The image check
  had counted it read because every sign had some key value; `key_G.tsv`'s own header already said such a word is a hole.
- **fronteras is a hole.** The facsimile's right edge cuts the line after «ra»; the s is not seen and is supplied from
  Lobo's text. A letter supplied inside a word is a hole (README Conventions, 19 Nov 2026); the 9 Dec review counted it
  so. `alignment.tsv` writes «frontera[s]»; `scripts/count.py` and `replay.py` treat a bracketed letter as a hole.
- **escrivirlo** is listed in `alignment.tsv` with the cipher's spelling (it was «scrivirlo», Lobo's); it is read
  either way, and the replay no longer shows it as marked.
- **Count and class.** 90 of 96 (0.938): under the 95% bar, so the class is **read in part**, not read. Every one of
  the six holes has an outside blocker (no key material, illegible, image edge; the original is not digitised), so the
  target is finished as read in part, not in the open-avenues tier. Method unchanged: read with known key.

- **DECODE.** No DECODE record is known for AGS Estado leg. 513 docs. 20-23 (lead 4733 carries no DECODE id, and the
  vetting of 7 Dec 2026 found none), so `decode_updates/queue.json` records a skip, not an entry.
- **Write-up.** `docs/philip1556.html` (new page, 20 Dec 2026), with one crop of Luo's facsimile (lines c04-c09),
  a reveal of the whole panel from `alignment.tsv` and `key_G.tsv`, portraits of Philip II (reused) and Juana of
  Austria (Commons, Sofonisba Anguissola), a key-web node for Luo's cipher G (`k-luo-g1556`, "adapted"). The claims
  review is owed (coordinator).

## Recount of 27 Dec 2026: Luo's page 111

The revision of 20 Dec used Luo's syllable table (p. 112) and says that her table lacks the single letters. She prints them
on the page before, p. 111, under the same heading « Cifrario G ». Compared with the facsimile of p. 113, enlarged:

| place | sign | Luo | before | now |
|---|---|---|---|---|
| c04 | e with a stroke to the left, dot to the right (ꝛ.) | i (p. 111, third form) | no value | Mossiur read |
| c05 | m with a dot and a crossed tail (mẏ) | d (p. 111; the same in Tomokiyo) | no value | quantidad read |
| c03 | a with a tail, one dot | o (p. 111); the null of p. 112 has two dots | null | oy, with the y that follows |
| c03 | z and 7, no dot on either | co and qui need a dot above | co, qui | probably the figures 27: a hole |

c03 now runs «que he recibido oy, de los ‹27› deste mes, que yrá con esta». The count is 92 of 96 whether the first sign of
c03 is o or the null (oy or y, one word either way). hazia, frontera[s], the lone ẋ and 27 are holes; with 27 it would be 93.

Limits: the comparison was not blind; it was made by an AI agent on a 150 dpi facsimile. Luo does not say which letter each
form comes from, so her i may rest on this very word; the d is found independently by Tomokiyo in Figueroa's letters. No
held-out test covers this key.

**27 Dec 2026, recount.** This was not a blind test: no rule for these signs was written beforehand, and we decided how to count them after we saw the result.

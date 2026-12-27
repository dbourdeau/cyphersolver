# BnF Hébreu 882 and Hébreu 881: French and Latin written in a Hebrew-derived letter alphabet (c. 1600)

Status: in progress. Hébreu 881 pp. 33-54 are read (issue #3913, 25 Dec 2026) and so is p. 1 of 882 in part; the sign table has 25 values. The rest (881 views f60-f79, 245 pages of 882) is transcription work that can be done from Gallica, so no piece is blocked from outside and the target is not closed. Next step: 881 from view f60, with the printed Arbatel beside it.

**Not a cipher in the strong sense.** Both volumes are written in a secret alphabet: French (882) and Latin (881)
are spelt letter for letter in signs taken from Hebrew letters, from left to right. The alphabet is the whole key.
**The script was already read by H. Zotenberg in his 1866 catalogue, who quotes the incipits** of both texts in
clear and names their languages. What this folder adds is the sign table, a sign-by-sign transcription and reading
of the first lines of each text, and the identification of 882 as an alchemical treatise.

## Documents

Images: Gallica, Source gallica.bnf.fr / BnF. None are committed here.

- **Hébreu 882**: [ark:/12148/btv1b10546350j](https://gallica.bnf.fr/ark:/12148/btv1b10546350j) (267 views);
  page 1 = [view f6](https://gallica.bnf.fr/ark:/12148/btv1b10546350j/f6.item). Parchment binding; old notes
  "St mart.", "fond saint-martin des champs, N° 105" (provenance: abbey of Saint-Martin-des-Champs). About 246
  written pages (view f258 is numbered 246), all in the sign alphabet, with marginal notes in the same signs,
  signs such as +, Σ, ≡, Arabic numerals and apothecary weight signs, as expected in alchemical recipes.
  BnF notice: [cc12424k](https://archivesetmanuscrits.bnf.fr/ark:/12148/cc12424k).
- **Hébreu 881**: [ark:/12148/btv1b10550794r](https://gallica.bnf.fr/ark:/12148/btv1b10550794r) (91 views);
  page 33 = [view f38](https://gallica.bnf.fr/ark:/12148/btv1b10550794r/f38.item). Pp. 1-32 are in clear: the
  *Sefer Yetsirah* in Hebrew with a Latin version, and Latin commentaries ("Finis et Deo sit gloria", p. 32). The
  sign text begins on p. 33 ("Arcanum sacrorum cabal."), alternates with longer and longer Hebrew passages in clear
  (view f50: a conjuration with the 72 names of angels), and runs on to a second pagination 1-24 (views f51-f79).
  BnF notice: [cc12423b](https://archivesetmanuscrits.bnf.fr/ark:/12148/cc12423b).

## The script (key.tsv)

- Most signs are Hebrew letters keeping their sound: shin = s, lamed = l, nun = n, tav = t, mem = m, bet = b,
  gimel = g, dalet = d, pe = p, qof = q, kaf = c. Vowels are written as full signs, as in Yiddish spelling
  (ayin = e, vav = u/v), or with altered vowel marks (vav with an accent = o, two dots = i, a stroke = e, a T = a).
  A barred shin stands for "st" and a pointed V for "ai".
- **Direction: left to right**, with European punctuation and line-end hyphens. The Hebrew in clear in 881 is
  written right to left in the normal way. A first reading of 881 taken right to left was an artefact of the
  bidirectional display of Hebrew letters; word crops settle it. The transcriptions therefore use Latin letter
  codes only.
- One alphabet for both volumes, monoalphabetic. The second e, second l, "ai" and "st" are variants, not
  deliberate homophones.
- Not met in the passages read: y, z, k, a j distinct from i. No separate capitals.

## How the values were found

Frequencies of 882 p. 1 (304 signs) fit French (e about 18 %, then s, i, r, a, u, n; final -e and -s). The run
`DV ST P:VRR- DVW WTGVW` was taken as *de la pierre des sages*, which gave d, e, l, a, p, i, r, s, g; the short words
(la, de, ie, ne, ni, et, les, des, par, qui, que, mon) gave the rest. The same table reads 881 p. 33 as Latin
(endings -um, -em; *ad* five times) and was checked by direct reading on 881 views f75, f77, f79 and at the end of
882. Zotenberg's incipits were seen only after this (see Prior work).

## Hébreu 881, pp. 33-54 (Andrew Sabo, issue #3913, 25 Dec 2026)

All the sign text of views f38 to f59, 9,186 signs, transcribed and read with Brice Dudout's table by Claude (Anthropic) agents for
Andrew Sabo. No value of the table was changed; h was settled and two signs were added (J = ch, a c with an inner bar; Z = x, a tall
m-like sign). Files: `transcription_881_p033-054.txt`, `decode_881.py`, `decryption_881_p033-054.txt`,
`reading_881_p033-054.md` (Latin and English), `collation_arbatel.md`.

| part | Latin words in signs | supplied, doubtful or lost | share |
|---|---|---|---|
| pp. 33-49, the ritual | 1465 | 20 | 98.6% |
| pp. 51-54, the Arbatel shortened | 368 | 6 | 98.4% |

- **Pp. 33-49** are a Christian cabalist ritual for calling good angels: a holy place, confession, a fast of 30 to 40 days, a daily
  ritual bath, a circle on deerskin with four rings of names, priestly linen, incense and oil after Exodus 30, long Hebrew prayers in
  clear, and the dismissal of the spirits. No source text was found; its plan resembles part of the *Liber quartus* printed under Agrippa's name.
- **Pp. 51-54** are the opening and Aphorisms I to IX of the *Arbatel de magia veterum* (Basel, 1575), shortened and reworded: 301 of 365
  words stand in the print in the same order (J. H. Peterson's transcription of the 1575 Latin,
  https://esotericarchives.com/solomon/arbatel.htm; page images of the book not opened). F. Secret's *Les kabbalistes chrétiens de la
  Renaissance* (1964, p. 191) was not seen, so this identification may not be new. By S. Campanini's account Secret gave the manuscript to Pierre-Victor
  Palma Cayet; also not seen.
- Abbreviations the scribe marks (a bar, a hook) are expanded in ( ) and are not counted as holes. The Hebrew in clear is not
  transcribed, and the gists given for it are unchecked.
- Checking: views f44 and f49 were read again from smaller images, 838 of 862 signs the same (submitter's account). In the review
  (25 Dec 2026) the script was rerun and gives the stated counts, and parts of views f39, f53 and f58 were compared with the Gallica
  images and agree. The reader had the table in view, so this is not a blind test of it. No person has checked the reading.

## What is read

- **Hébreu 882 p. 1** (`reading_882_p001.md`, `translation_882_p001.md`): "A [?Iersando]. Préface du livre. Mon
  fils, ie vous escris sans ambiguïté la pratiq[ue] de la pierre des sages, qui contie[n]t les plus belles
  cognoissances de la nature..." An alchemical preface: a father to his son, on the stone of the sages and "our
  first matter". 74 words, 62 unmarked.
- **Hébreu 881 p. 33, lines 1-5** (`reading_881_p033.md`, `translation_881_p033.md`): "Arcanum s[a]crorum
  cabal[ae]. Operare in loco ad orientem [?sito], versa facie ad occidentem. Ad [?hoc] sis sanctus, vel ad minus
  בעל תשובה [?n.] penitens, et iam ad [...]". The opening of a ritual. 26 cipher words, 20 unmarked.

Each passage has its transcription (letter codes), the unedited decryption and the reading. Marks: `[x]` supplied
by the reader, `[?word]` probable, `[...]` unread. The transcriptions and readings were made by an AI agent
(Claude Fable 5.2) from the Gallica images and have not been checked by a person. The `reading_review` blocks are
the author's preliminary ones and are to be replaced by the maintainer's.

## Prior work

- **H. Zotenberg, *Catalogues des manuscrits hébreux et samaritains de la Bibliothèque impériale* (Paris, 1866),
  nos. 881, 882, 1294.** Quoted from the OCR of the archive.org copy (`manuscritsorien00bibl`), to be checked
  against the page image:
  - no. 881, 5° (p. 33): "Arcanum sacrorum cabal.", beginning "Operare in loco ad orientem sito versa facie ad
    occidentem..."; "Ce traité est écrit en langue latine et en caractères cryptographiques." Zotenberg ascribes
    the pieces of the volume to a monk of Saint-Martin-des-Champs living after Guillaume Postel.
  - no. 882: "A Iersando... Mon fils, je vous escris sans ambiguité la pratique de la pierre des sages, qui
    contient les plus belles connaissances de la nature..."; "Ce traité cabalistique, appartenant sans doute au
    même auteur que les traités contenus dans le n° précédent, est écrit en français et en caractères
    cryptographiques."
  - So Zotenberg read the script, at least for the incipits. No sign table, transcription or translation of
    either text was found in print or online.
- **BnF notices** (Archives et manuscrits, read 7 Dec 2026). They repeat Zotenberg's incipits, and they disagree with
  him in places:
  - 881: "Guillaume Postel. Recueil d'œuvres diverses", c. 1600, "écriture cryptographique".
  - 882: "Traité de kabbale chrétienne", **18th century**, "en français ? en caractères cryptographiques".
  - Points of disagreement:
    - date: the 882 notice gives the 18th century, while Zotenberg gives the same hand and author as 881, which
      the BnF dates c. 1600;
    - language: the notice queries French, which Zotenberg states and the reading confirms;
    - contents: both catalogues call 882 cabbalistic, while its first page is alchemical.
- **Author.** The BnF notice of 881 reports a signature in Hebrew, כיפס מסלע לבן ("Peter of the White Rock"). It
  cites G. Vajda's identification of the signer with Pierre d'Aulberoche and judges that identification
  improbable. The signature was not located on the views examined here; nothing is claimed about the author.
- Repository: neither shelfmark is in `catalogue.json`, `research/leads.json`, the solved ledgers or DECODE.
  `research/sweep_2026-11_arabic/README.md` notes Hébreu 881 (BnF Archives et manuscrits pass of 6 Nov 2026) as
  out of range for that sweep.
- **Not consulted**:
  - the page image of Zotenberg's catalogue (only the OCR was read);
  - G. Vajda (the source of his identification is not cited by the BnF);
  - C. Sirat;
  - the literature on Postel's circle (F. Secret, *Les Kabbalistes chrétiens de la Renaissance*, and his notes on
    Postel);
  - the Ktiv catalogue (microfilm IMHM F 23086).

  A study of the script may exist there, so this folder makes no claim of a first transcription.
- **Related manuscript** (not seen for the first version of this folder; two pages tested on 8 Dec 2026, section
  below): Zotenberg no. 1294 (formerly Supplément 153, Saint-Martin-des-Champs 105
  bis), described as written in the same hand and the same signs (Latin), including a list of Postel's works.

## Transcription doubts

- `?` in *choses* (882 p. 1 l. 8) - read: h; checked: image, decode. One occurrence, unresolved.
- `M`/`K` (both volumes) - read: by the sense where they are confused (881 p. 33 l. 2 `MO` read *[?to]* of *sito*); checked: image, decode, Zotenberg's incipit (OCR). Shapes not yet separated. This one reading leans on Zotenberg's incipit, so it is not an independent test of the key.
- `DANRE` (882 p. 1 l. 12) - read: none (decodes `dainre`, no word); checked: image, decode. Unresolved.
- `?` in the title (882 p. 1 l. 1) - read: d (*A Iersando*); checked: image, decode, Zotenberg's incipit (OCR). The value d for this sign comes from Zotenberg's incipit, not from the text.
- `A`, pointed V (882 p. 1 l. 8, 17) - read: ai; checked: image, decode (dirai, apprendrai). Two occurrences.
- `H` (881 p. 33 l. 4) - read: h (*hoc*); checked: image, decode. Settled by many occurrences on pp. 33-38 (issue #3913).
- `·N·` (881 p. 33 l. 5) - read: none (abbreviation between the Hebrew *baʿal teshuvah* and its gloss *penitens*); checked: image, decode. Read *n(empe)* on 25 Dec 2026, from its repeated use on pp. 33-54 (issue #3913).
- Right margin of 882 p. 1 (level with l. 15), 5-7 signs beginning `DRVICW` - read: none; checked: image, decode. Not transcribed.

## Validation of the key (maintainer, 8 Dec 2026)

- The 22 values were fitted to 882 p. 1 (304 signs) and then applied to the same text, so the 84 % of words read there
  (62 of 74 unmarked) measure how well the table fits its own training page, not a test. Every `sure` in key.tsv is
  "gives the expected word at the places checked", with no count of occurrences or counter-examples.
- The only text read with the key and not fitted on is 881 p. 33 l. 1-5 (110 signs, Latin, 20 of 26 words unmarked),
  and one of its values (M read as t) was settled with Zotenberg's incipit in view. The checks on 881 f75, f77, f79 and
  the end of 882 are not recorded as transcriptions, so they cannot be re-run.
- No pre-registered held-out test exists (`tools/holdout/check.py` has nothing for this target). Because the script is a
  letter-for-letter substitution into French and Latin, the readings are coherent running text, and nothing here
  suggests they are wrong; but the key's status is "fits two short passages", not "validated". A fair test: transcribe a
  page of 882 and a page of 881 not yet seen, freeze the transcription, decode with key.tsv unchanged, and score the
  result by lexicon against shuffled keys.
- The read bar is not met (84 % and 77 % of words unmarked in the two passages, about 0.5 % of the sign text).
- `Z06` (1294 p. 7, every occurrence, 776 px image) - read: r in the reading, l in the decryption; checked: image, decode; the blind transcriber warned it could be the sign R, and the decode reads Latin only with r (oligiuibus / origiuibus). Changed after the failed test; unresolved on a better image.
- open c with an inner bar (1294 p. 7, four times: Noachi twice, Hanochi, Brachmanum) - read: [?ch]; checked: image, decode. Not in key.tsv; candidate only.
- tall S with a closed upper loop (1294 p. 7, coded P by the transcriber: patino, pitelalum, piblis, apumnolum) - read: [l]; checked: image, decode. Probably the sign Y of key.tsv (l, probable); candidate only.
- large barred sign (1294 p. 7, where *per* is expected in Persarum) - read: [?Pe]; checked: image, decode. Unresolved.
- `T`/`D` (1294 p. 9 l. 5, Iudaeorum) - read: [d]; checked: image, decode; the transcriber noted D as possible. Unresolved.
- `M` for x (1294 p. 9 l. 17, empressam) - read: expressam (unmarked in the reading's text, noted below it); checked: image, decode. x is not in key.tsv.

## Remaining gaps

- The rest of both volumes: about 245 pages of 882, and 881 views f60-f79 (pp. 5-24 of the second pagination) - blocker: not-attempted; transcription work with key.tsv, not cryptanalysis, images on Gallica.
- 26 doubtful, supplied or lost words on 881 pp. 33-54 - blocker: not-attempted; listed page by page in `reading_881_p033-054.md`, the worst on p. 41 ll. 19-20.
- Rare signs: y, z, and the doubts listed above on 882 - blocker: too-short; one or two occurrences each in the passages transcribed, more pages are needed.
- Zotenberg's quotations on the page image; Vajda, Sirat and Secret - blocker: not-attempted; a library check, not yet done.
- Hébreu 1294: the sign text of pp. 3-29 except pp. 7 and 9 - blocker: not-attempted; transcription work from Gallica (btv1b105468151); the candidate signs ch, a second l and *per* to be settled there.

## Files

- `key.tsv`: sign table (code, shape, probable Hebrew model, value, status, evidence).
- `transcription_882_p001.txt`, `decryption_882_p001.txt`, `reading_882_p001.md`, `translation_882_p001.md`.
- `transcription_881_p033.txt`, `decryption_881_p033.txt`, `reading_881_p033.md`, `translation_881_p033.md`.

## Escalation

- [x] siblings: Zotenberg no. 1294 (Supplément 153) is described as the same hand and signs; opened on 8 Dec 2026, two pages
  tested (section below).
- [n/a] clear-pages: no clear copy of either text is known; 881 pp. 1-32 are in clear but are a different work.
- [x] known-keys: none exists in print or online as far as searched; Zotenberg (1866) gives incipits only.
- [ ] print: Vajda, Sirat, Secret (Postel's circle), the Ktiv catalogue and the page image of Zotenberg are not
  consulted.
- [x] key-rebuild: table built from 882 p. 1 and checked on 881 p. 33; no re-fit from a second page yet.
- [ ] retry: 881 pp. 33-54 done with the table (issue #3913); still to transcribe: 882 from view f7 and 881 from view f60, and a
  blind test of the frozen key.

## Hébreu 1294: the same alphabet, two pre-registered tests (8 Dec 2026)

Zotenberg (1866, no. 1294) describes a third manuscript in the same hand: 1° "Guilelmi Postelli opera, ex
Bibliotheca Gesneri", a list of Postel's works in Latin "en caractères cryptographiques". The sign text runs from
p. 3 to about p. 29 (Gallica btv1b105468151); from p. 30 the volume is in clear Latin. The table of `key.tsv` was
applied to it **unchanged**, on two pages transcribed blind (the transcriber had the sign shapes under neutral codes,
not the values) and frozen before decoding. Neither test validates the table by its own bar:

| test | page | measure | controls | verdict by the bar |
|---|---|---|---|---|
| PREREG-1294 | p. 7 (f12), 776 px image | 0.1458 of 48 words are in a closed list of 46 Latin function words | best of 200 permuted tables 0.1458, mean 0.0100 | **failed** (bar: 0.20 and best control + 0.10) |
| PREREG-1294b | p. 9 (f14), 1500 px image | 0.3333 of 33 words of four signs or more end in one of 13 Latin endings | 95th percentile of 1000 permuted tables 0.1212, mean 0.0396, max 0.3636 | **indeterminate** (bar: 0.35 and 95th percentile + 0.15) |

Timestamps (RFC 3161, DigiCert, GMT, 8 Dec 2026): PREREG-1294 05:18:57, transcription frozen 05:26:27; PREREG-1294b
05:31:01, transcription frozen 05:40:10. One measurement each; the bars were not moved. Files, in French, in
`h1294_validation/` (pre-registrations, hashes, timestamp requests and replies, scripts, results, the frozen
transcriptions under neutral codes and the code table).

What the tests do and do not show:
- the first bar was badly designed: a list of short function words can be matched by a permuted table that happens to
  send a frequent two-sign group to "in" or "et", and a page of book titles has few function words;
- the second bar is missed by one word: endings in -e for -ae ("doctrine aristotelice"), abbreviations ("pleraq"),
  words cut at line ends and words run together by the transcriber are Latin words the list of endings does not count;
- the unedited decoding of p. 9 (`decryption_1294_p009.txt`) is nevertheless continuous Latin: "... iuaeorum clau
  sorum seu ?? tri buum israel sub tur carum et istaelitarm potiam redactarum his toria", "... pleraq doctrine
  aristotelice ... placi ta suntcontra sensum". These are titles of works of Postel, as Zotenberg says;
- p. 7 reads only after one change made after the failed test (one sign read r instead of l, on a low-resolution
  image); it is given as such in `reading_1294_p007.md`.

So Hébreu 1294 is written in the alphabet of 881 and 882, which Zotenberg had already stated; the table is **not**
validated on it in the sense of the pre-registrations. Candidate signs seen on these pages, **not added to
`key.tsv`**: an open c with an inner bar, probably *ch* (Noachi, Hanochi, Brachmanum); a tall S with a closed upper
loop for *l* (probably the sign Y); a large barred sign where *per* is expected; a short vertical stroke not resolved.
The first transcriber opened once a contact sheet of thumbnails of other pages of the volume, outside its
instructions; it reports no use of it.

### Maintainer review of PR #1483 (round 23, 8 Dec 2026)

- Cherry-picked with its author kept. The four RFC 3161 tokens were re-read with `openssl ts -reply`: each imprint
  matches the file it stamps (PREREG-1294.sha256 05:18:57, GEL-1294.sha256 05:26:27, PREREG-1294b.sha256 05:31:01,
  GEL-1294b.sha256 05:40:10 GMT; chain not verified). The two result files carry no token of their own. These are the
  contributor's own kit, not `tools/holdout`, and no freeze was posted to the registry issue.
- **Both tests are recorded as they came out: PREREG-1294 failed, PREREG-1294b indeterminate.** Neither validates
  key.tsv on Hébreu 1294; the bars were not moved and are not moved here.
- The texts of both pages are re-classed "decoded, not read" (they were "read in part"). P. 7 builds sentences only
  after a change made after its failed test and has about 40 % of its words unmarked; p. 9 has about 57 % and a
  restoration in every title. Neither meets "coherent sentences with scattered holes". They stay in the profile for
  checking.
- Observation made after the tests, not a test: the reading of p. 7 matches, as far as this reviewer recalls it, the
  printed title of Postel's *De originibus seu de varia et potissimum orbi Latino ad hanc diem incognita aut
  inconsyderata historia ... Tartarorum, Persarum, Turcarum et omnium Abrahami et Noachi alumnorum origines et
  mysteria Brachmanum retegente* (Basel, 1553). That would be a clear text for p. 7 from outside the folder; the
  printed title has not been collated here (to do, escalation step "print").
- Status stays in progress: the open pieces are untranscribed pages and unconsulted literature, none blocked from
  outside.

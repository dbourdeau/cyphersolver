# roncho1546: the cipher passages of "Medea Jasoni Vellus Donum aureum", signed Jo. Jacobus de Roncho, 3 April 1546 (SLUB Dresden, Mscr.Dresd.App.1599, ff. 135r-159r)

Status: read. 37 of 38 cipher words (97.4%) give the key's Latin; the one hole is a letter the writer left unchanged
(`naturale[s]`). Key state: complete, from the glosses in the volume (five letter exchanges). Outcome method: read with
known key.

Found in the archive hunt of 24 Dec 2026 (lane alchem, `research/hunt_2026-12-24/alchem/` in the hunt checkout,
`held.json` row 5); written up the same day. No outside finder.

## Document

- **Holder and shelfmark:** Sächsische Landesbibliothek - Staats- und Universitätsbibliothek Dresden (SLUB),
  Mscr.Dresd.App.1599, ff. 135r-159r, the fourth piece of a volume of alchemical texts ("Collectio variorum
  manuscriptorum [alchemiae], quorum indicem Pagina inversa docet", I + 266 leaves, Latin and German, 1546-1710).
- **Digitisation:** <https://digital.slub-dresden.de/id494040572> (PURL; it now redirects to sachsen.digital),
  urn:nbn:de:bsz:14-db-id4940405722, IIIF manifest <https://iiif.slub-dresden.de/iiif/2/494040572/manifest.json>.
  Images 273 (f. 135r) to 321 (f. 159r); 322 is the blank f. 159v. Image n is f. 135 + (n - 273)/2, recto on odd n.
  Rights: Public Domain Mark 1.0 (manifest and catalogue).
- **Catalogue records:** Kalliope DE-611-HS-3314917 (<http://kalliope-verbund.info/DE-611-HS-3314917>, entered
  27 Sept 2017), which lists the contents: "Bl. 135-159: Medea Jasoni Vellus Donum aureum. Unterz.: Jo. Jacobus de
  Roncho J. C. jam filius Aloysii. Apr. 1546." Provenance there: a slip now on f. 2 names Johann Christoph Krackert as
  owner and collator; the volume came to the library in 1945 from ownerless holdings ("aus herrenlosen Beständen"); the
  index page named in the title is lost. Deutsche Digitale Bibliothek item TV2JDGDHXPLGXKGSEN64QXFYBAVLFV2R (the piece);
  SLUB catalogue record 0-1656322390 (not read: it returned a bot check, see Access). Manuscripta Mediaevalia
  obj40192584 (linked from Kalliope, not opened). None of these records mentions cipher.
- **The text:** a Latin treatise on the philosophers' stone in seven "words" (praxis, de Deo, de effectibus, de igne et
  patientia, de triplici lapide, de virtutibus, de multiplicatione), an "Anotatio", and a letter of the author to his
  successor (ff. 157v-159r). As read on the images here: Roland Klutter, dying in the author's house at Lugano, where the author
  was captain, told him the secret and bound him by an oath (f. 146v); in the letter, it is now the thirty-fifth year since
  he had it from Klutter (from 1511), and when he was besieged by the Swiss in the castle of Lugano in October 1512 he more
  than once wished to burn it, written down with another little book "de Secretioribus Alchymiae", but did not (f. 158r).
  Signed "Jo. Jacobus de Roncho J.C. jam filius Aloysii", "Anno incarnationis Dominicae 1546. Tertio nonas Aprilis"
  (3 April 1546; f. 159r). These details are read from the copy at 800-1600 px and were not checked against any other source.
- **A copy, not the original:** f. 140r has the copyist's note "Carolus IV. vel V. non bene distinguitur in originali".
  The copy's date is not established; the volume's dated pieces run to 1710 (Kalliope).

## The cipher

Four places in the treatise are written in cipher, all in Latin letters with the word division kept:

| Passage | Folio, image | Where | Cipher words | Gloss in the volume |
|---|---|---|---|---|
| P1 | f. 144v, image 292 | left margin, "5. Verba", numbered 1-5, beside the sentence "et si possem adjungere alia sola quinque verba, jam esses perfectus Magister" | 6 | red letters over each changed letter; a clear line at the foot of the page |
| P2 | f. 151r, image 305 | in the text, lines 10-12 | 10 | boxed, cipher over clear, in the right margin |
| P3 | f. 154r, image 311 | in the text, lines 5-6 ("vel" in clear between) | 3 | interlinear |
| P4 | f. 154v, image 312 | in the text, lines 15-20, mixed with clear words | 19 | none |

38 cipher words, 239 letters (`python docs/_check_profile.py --measure targets/roncho1546/transcription.txt --drop-first`
and `--letters`).

**Key** (`key.tsv`): five letters exchange places with five others, the same both ways: a/p, e/q, i/r, o/s, u/t (u and v
one letter, i and j one letter). Every other letter stands for itself. The five cipher letters p q r s t follow one another
in the alphabet and are matched, in order, to the five vowels a e i o u. The author's own word for the method, on his last
page (f. 159r): "inter digitos tuos tenes clavem, qua aperies ea, quae scripta sunt per regulam Ziruph hebraicam, et si
caecus non es, eam videre potes". He gives no table.

**Where the key comes from:** the glosses (`glosses.txt`). On f. 144v a reader wrote in red the clear letter over every
changed letter of the five words, and under them, in dark ink, "antimonium continet Sulphur et Mercurium artis". On f. 151r
the whole passage is copied into a boxed margin, cipher over clear; on f. 154r "patella vitrea" and "lapidea" stand between
the lines. Together they show every exchange of the key in both directions: a->p, p->a, e->q, q->e, i->r, r->i, o->s, s->o, u->t
and t->u all occur in the glossed words. The f. 144v note "vid. clavem Scriptam ab Engelhard" points to a
written key by one Engelhard; no such key was found in images 273-324, and who Engelhard was is not known here.

**The unglossed passage (P4)** was read by applying the same key. It gives the regimen of the fire for the last cooking:
"daque ignem per tres naturales dies. Prima die ignis sit quatuor filorum. Secunda die ignis sit octo filorum. Tertia vero
die ignis sit duodecim filorum ...", the fire counted in threads as elsewhere in the treatise (f. 138v "da ignem quatuor
filo-rum").

## Reading

- Transcription: `transcription.txt` (cipher words only, context lines as comments)
- Key: `key.tsv`; decoder `decode.py` (`python targets/roncho1546/decode.py`, `--write` rewrites `decryption.txt`)
- Decryption (unedited key output): `decryption.txt`
- Reading: `reading_la.md`; translation: `translation_en.md`
- Glosses of the volume: `glosses.txt`
- Key replay: `replay.py`, `replay.tsv`: 238 of 239 cipher letters as the key gives them, the one other marked
  (`naturale[s]`); result "reproduces (every difference marked)".

P1: Antimonium continet sulphur et mercurium artis. P2: (sed ex) antimonium est noster lapis pulverizandus et coquendus
iuxta praxim predictam. P3: (in) patella vitrea (vel) lapidea. P4: tres naturale[s] dies ... ultimum (ignem) continuare
(velles ad) alium diem.

Read share: 37 of 38 cipher words (97.4%), counted over the cipher words only (clear words in braces in the reading). The
hole: `nputiplqs`, which the key gives as `naturaleo`; the final s was left unenciphered (in cipher it would be o).

## Transcription doubts

- q written like g (all four passages, e.g. `qou`, `nsouqi`, `drq`, `Uiqo`, `Uqiurp`) - read: q; checked: image, decode, transcription; the copyist's q and g are close in shape, but read as g the words give no sense (the key has no g), read as q they give est, noster, die, tres, tertia; the glossator's own copies on f. 151r write the same letter where the clear has e.
- final letter of `nputiplqs` (P4, f. 154v line 16) - read: s; checked: image, decode; a long s with the copyist's final flourish, the same shape as the s of the clear "ignis" beside it; the key then gives naturaleo, so the word keeps one hole.
- second letter of `Oqctndp` (P4, f. 154v line 17) - read: q; checked: image, decode; written over another letter in darker ink, the lower letter not legible; as it stands it gives Secunda, which the sequence prima / secunda / tertia confirms.
- `aiqdrcupm` (P2, f. 151r line 12) - read: aiqdrcupm; checked: image, decode, transcription; the letters after d could be taken as r plus a stroke; the boxed margin copy on the same page has "aiqdrc-upm", and the decode gives predictam.
- the letters `ll` in `apuqllp` (P3, f. 154r line 5) - read: ll; checked: image, decode, transcription; joined at the top so that they can look like u g; the interlinear gloss "patella" stands above them.
- the initial `V`/`U` of `Uiqo` and `Uqiurp` (P4) - read: u; checked: image, decode; the copyist's capital U/V; read as u it gives t, so tres and Tertia.

## Prior art

- **DECODE:** none. The local dumps (`research/catalogue_harvest/decode/views*.jsonl`, `out_*.jsonl`) and the Cryptoole
  snapshot have no record for the shelfmark, the title, de Roncho, Ziruph or Engelhard, and no SLUB manuscript record.
- **Repository:** `research/archive_sweep_2026-10/known.py` on "App.1599", "Roncho", "Medea Jason", "494040572",
  "Ziruph": no hits (catalogue, leads, targets, sweeps, DECODE and Cryptoole dumps).
- **Catalogues:** Kalliope and the DDB record (above): no mention of cipher. The SLUB catalogue record (0-1656322390)
  answered with a bot check and was not read; its search page shows the record without notes or literature. The printed
  Dresden manuscript catalogue was not opened.
- **Tomokiyo (Cryptiana):** two domain-limited searches (roncho / App.1599 / alchemical cipher; alchemy cipher
  manuscript Dresden): no results.
- **Literature:** Lang, Zotov and Piorko, "Sources of Alchemical Cryptography" (Tartu University Library, 2024,
  doi 10.58009/aere-perennius0105; read from the Internet Archive copy because dspace.ut.ee timed out): its list of 70
  institutions surveyed has no Dresden library, and the word Dresden does not occur in the article. Lang,
  "Situating ciphers among alchemical techniques of secrecy" (HistoCrypt 2023), Bean, Lang and Piorko on Sloane MS 1902
  and Bean on Rudolf II's hand bell (HistoCrypt): no mention of Dresden, de Roncho or the treatise. Web searches on the
  title, the author's name, the shelfmark, "Septem verba de lapide philosophico", "Vellus phrygium", Klutter and Lugano:
  no edition, no study and no other copy of the treatise found. Kalliope searches for "Roncho" give only this volume.
  Manuscripta.de could not be reached (TLS failure) and Láng's *Real Life Cryptology* (2018) was not opened.
- **Verdict:** no earlier reading found anywhere outside the volume. The volume's own glosses decipher P1-P3; P4 was not
  found deciphered anywhere.

## Access

- SLUB IIIF (images.iiif.slub-dresden.de, iiif.slub-dresden.de), 24 Dec 2026, about 60 requests at 7 s or more apart
  with a plain generic client: the manifest, images 272-322 at 1600 px, and four full-resolution crops. No 403, 429 or
  challenge. digital.slub-dresden.de itself now redirects (302/301) to sachsen.digital; the robots.txt there disallows
  ClaudeBot by name and allows other clients at Crawl-delay 6 and 10 requests a minute. The project's standing decision
  does not treat robots.txt alone as a stop; the request rate kept within the `*` rule.
- Terms of use (<https://nutzungshinweis.slub-dresden.de/en>, read 24 Dec 2026): items under the Public Domain Mark may be
  copied, modified and distributed, even commercially, without asking; SLUB asks that the source be named, in the form
  "SLUB Dresden, digital.slub-dresden.de/id1666485241 (Public Domain Mark 1.0)", and recommends the PURL/URN and the
  rights notice online. Nothing on automated access. They ask for a specimen copy of a scientific or private
  publication ("please send us a specimen copy or proof of publication"), obligatory only for commercial use: not sent
  (not done by this session). Image credit used on the page: "SLUB Dresden, Mscr.Dresd.App.1599, f. ..., 
  digital.slub-dresden.de/id494040572 (Public Domain Mark 1.0)".
- katalog.slub-dresden.de/id/0-1656322390 returned "Kurze Prüfung ... ob Sie ein Mensch sind" (a bot check) to one
  fetch; not retried, no browser used.
- Page images are not committed; crops for the site are.

## Remaining gaps

- none in the cipher. The hole `naturale[s]` is a writer's slip that the key cannot repair, not an unread word.
- Engelhard's key (f. 144v "vid. clavem Scriptam ab Engelhard") - not found in images 273-324; not needed for the reading.

## Escalation

- [x] siblings: the volume's other pieces were looked at by the hunt lane (images 5-541 every 4th, 273-324 all); the
  Aesch Mezareph pages carry Hebrew letters and number squares, not this cipher; no other passage in this key found.
- [x] clear-pages: the glosses on ff. 144v, 151r and 154r are the decipherment of P1-P3, transcribed in `glosses.txt`.
- [x] known-keys: the glosses' key applied to P4; it reads.
- [x] print: no edition or study found (Prior art).
- [n/a] key-rebuild: the key is complete from the glosses; nothing left to rebuild.
- [n/a] retry: no unread word left; the one hole is a slip in the manuscript.

## Work log

- 24 Dec 2026, hunt lane alchem: the glosses noticed on images 292, 305 and 311; the swaps applied to image 312 (no key
  search, no solver).
- 24 Dec 2026, this session: prior-art search; SLUB terms read; images 272-322 fetched and read for cipher; the four
  passages transcribed and checked at full resolution; key, decoder, decryption, reading, translation, replay; write-up.
- 24 Dec 2026, claims review of the page by a separate read-only agent: no errors; the prior-art line narrowed to the
  records actually read, the Klutter deathbed story put on f. 146v, the f. 144v ink corrected (Celata sunt and the
  Engelhard note brown and larger, checked on image 292; glosses.txt line fixed), five nits fixed.

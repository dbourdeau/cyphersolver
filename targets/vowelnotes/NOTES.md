# vowelnotes: six notes in the medieval vowel cipher (Paris, Troyes, Arras, Le Puy)

Status: finished (48 of 48 coded words read, one name without its beginning; write-up `docs/vowelnotes.html`, sent for review by pull request)

Six short notes, each in another book, found by the deeper search of CoMMA (`research/comma_deep_2027-01-01/`, 1 Jan 2027) and read on the library images. One key, so one folder; the same key as `bnfvowels` (nine other books), `saintomer1413` (a dated note, own page) and `clairvauxfool` (a French saying, own page).

**The cipher.** a e i o u = b f k p x, other letters unchanged (Bischoff 1954, MIÖG 62, p. 4, no. 11a). b f k p x can also stand for themselves: 20 times in 283 letters.

| Manuscript | Date of the book | Where | Words | Text |
|---|---|---|---|---|
| BnF Latin 10600 (Jerome on the Minor Prophets, Echternach) | 9th c. | f. 160r, last leaf (Gallica view 325) | 6 | *[.]rubertus prepositus solitus legere librum Bocium* |
| BnF Latin 16505 | 13th c. | Gallica view 102, right page | 7 | *Scriptor qui scripsit cum Cristo viuere possit* |
| Troyes 1182 (Peter Lombard, *Sentences*) | 2nd half 13th c. | outer margin (image vryqlnaktmg6; no folio number given) | 7 | *generans et generatum differunt numero et conueniunt in specie* |
| Arras 890 (IRHT 0446; Porphyry, Aristotle; Saint-Vaast) | 14th c. | f. 27r, lower margin (image vy7udrsivhq3) | 6 | *Uuautiers* // *magister Iacobus nonquam facit questionem* |
| BnF Latin 15105 (schoolbook, Saint-Victor) | 1402 (BnF notice) | last leaf, numbered 221 (Gallica view 233) | 19 | *Exemplum do, karissime* // *Nec mapa tu terge nasum occulosque fluentes* (twice) |
| Le Puy 4 (missal of Le Puy) | 15th c. | f. 288v, foot of a column, red (image vrpn1f5o5uau) | 3 | *Iohannes de Pererio* |

The dates are those of the books. Only the lines in Latin 16505 and Le Puy 4 look like part of the making of the book; the hands of the other four notes were not dated.

- **Latin 10600.** The first letter or letters of the name are lost; part of a stroke is left. An Echternach scribe Ruotpertus of the 11th century is known, but no source seen calls him provost; no identification is made.
- **Latin 16505.** Below the coded lines nearly the same sentence stands in clear, abbreviated and faint: *Script.. qui scripsit cum Christo viuere possit*. About two letters after *possit*, behind a long line, are not understood (*av* or *am*). A common scribe's prayer.
- **Troyes 1182.** Under the coded lines two more in clear begin *Forma recipitur in materia*. The two signs for *et* and the sign for *con* are ordinary abbreviations. The first search had listed the words *nxmfrp ... spfcbe* from machine text as a possible (`research/comma_pilot_2026-12-28/`).
- **Arras 890.** Whether *Uuautiers* belongs with the remark is not known. *questio* is also the word for the formal question of the schools; whether the remark is a joke is a guess. The f of *facit* is the plain letter.
- **Le Puy 4.** The first letter looks like N and the last but one like h; the key asks for k in both places. Taken together they may be the writer's form of k, though the two shapes differ and the h looks like the true h in the same name; or they are mistakes. An S and a flourish follow. Whether he was the scribe is not known. The surname is a Latin form; no identification is made.

- **Latin 15105.** Added 1 Jan 2027. Pen trials: a heading, the verse, a plain alphabet *a* to *y*, the verse again. In the first copy the last word stands at the end of the alphabet line, with crossed-out letters above it. *mapa* for *mappa*, a napkin or tablecloth. It sounds like a verse on table manners; it does not scan cleanly as a hexameter. The first letter of both copies is a capital read N, so *nec*, a prohibition; our first note of 1 Jan (commit 2d76a69d5) read H, *hec*, and so the opposite sense. That was a guess from the sense, and the enlarged letter does not support it. Heading: *kbrksskmf*, *karissime* for *carissime*, "dearest", with the first k as the plain letter. We first read the third letter as v (*iavissime*, no sense); the AI agent that reviewed the page proposed r, and the enlarged letter, one stroke with a hooked shoulder, allows it. In clear on the page: a line with *sancti Vincencii*, and *Vincent de Vaulx*; the name stands again on the facing page. Nobody is shown to be the writer. Contents by the BnF notice: Proportiones, Floretus, prose with glosses, glosses on John Joscius of Marville, Principia grammatice. Listed as a possible in the first search.

Not included: Berlin Phill. 1689 (printed and solved by V. Rose, 1893), Français 344 (already read by others), Latin 8307 (a known gloss manuscript, one of two glosses read), Le Mans 157 (machine text only).

## Earlier knowledge

- The first five: archive.org full text for the coded words (an error for Latin 16505; nothing for the others).
- Latin 15105: BnF notice cc75817t read, no mention; its bibliographic cards not read. Web searches (two) and archive.org searches for *nasum oculosque fluentes* and *terge nasum*: nothing. Not seen: G. Ouy, *Les manuscrits de l'abbaye de Saint-Victor* (1999), II, pp. 496-497 and 600-601; H. Walther's lists of Latin verses and proverbs; editions of the Latin poems on table manners.
- Latin 10600: BnF notice cc723169 and its six bibliographic cards, S. Corbin in *Annuaire EPHE* IVe section 1971-72, p. 376 (describes the music on the back of this leaf, not the coded lines), Reiners 1889: no mention. Not seen: J. Schroeder, *Bibliothek und Schule der Abtei Echternach* (1977), p. 164, which cites this manuscript and is the first page to check; M. C. Ferrari 1994 and 1999; others in the sweep's `finds.json`.
- Latin 16505: BnF notice cc76938s read in part; studies not checked. The clear copy means the sentence was never lost.
- Arras 890: Catalogue général (quarto IV, 1872), no mention; studies not searched.
- Troyes 1182: entry in the Catalogue général (quarto II, 1855) not found in its machine text.
- Le Puy 4: one web search; no scribe named in the record found. Not seen: *Colophons de manuscrits occidentaux*, Leroquais's catalogue of missals, the Catalogue général.

So no first reading is claimed for any of the six.

## How the words were read

Found, transcribed and translated by an AI model (Claude) with the scripts of the sweep; a separate AI agent checked the page against these notes and the image crops. No person has checked the reading yet.
Each was read on the library image and again enlarged during the write-up. No second, independent transcription was made. IRHT images: CC BY-NC 3.0 (manifests). During the write-up the pages were fetched singly by script; IRHT does not want bots: use a browser.

## Transcription doubts

- [.]rxbfrtxs (Latin 10600) - read: rxbfrtxs with part of a stroke before it; checked: image, decode; the beginning of the name is not read.
- crkstpo (Latin 16505 line 2) - read: crkstpo; checked: image, decode, clear copy; p and a plain o for one o; *Cristo*.
- vkxfrf (Latin 16505 lines 2-3) - read: vkxfrf; checked: image, decode, clear copy; the f at the line end looks like e; *viuere*.
- dksffrnt (Troyes) - read: s for the first f; checked: image, decode; long s and f differ by the bar; *differunt*.
- Nfc (Latin 15105, both copies) - read: N; checked: image, decode; two arches on a base stroke, no tall stem as in an h; H (*hec*) not wholly excluded; *nec*.
- pccxlps, occxlps (Latin 15105) - read: two c; checked: image, decode; the second c could be t; *occulos*, in the second copy with a plain o.
- flxfntfs (Latin 15105, both copies) - read: flxfntfs; checked: image, decode; in the first copy the end lies at the damaged edge and the last s is not clear, in the second it is smudged; *fluentes*.
- kbrksskmf (Latin 15105, heading) - read: r; checked: image, decode, a second AI reader; v possible by shape; only r gives a word; *karissime*.
- Nphb̃nfs (Le Puy) - read: N; checked: image, decode; k expected; *Iohannes*.
- pfrfrhp (Le Puy) - read: h; checked: image, decode; k expected; *Pererio*.

## Remaining gaps

- Latin 10600, the start of the name - blocker: illegible; only part of a stroke is left.
- Latin 16505, about two letters after *possit* - blocker: too-short; visible but not understood; perhaps *amen*.

## Escalation

- [x] siblings: the machine text of the six books was searched with the same key; nothing else.
- [x] clear-pages: clear copy below the coded lines in Latin 16505 only; a plain alphabet in Latin 15105.
- [x] known-keys: the common vowel cipher fits.
- [x] print: see Earlier knowledge.
- [n/a] key-rebuild: the key is complete.
- [x] retry: doubtful letters read again on enlarged images.

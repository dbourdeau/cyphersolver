# BnF Latin 2819, f. 84v: thirty red letters in a margin are a line of Old Occitan (lead 12317)

Status: finished (28 Dec 2026). Not a cipher: plain Old Occitan written one letter below another. All 30 letters are used. The last twenty letters read easily (24, 21 and 18 are not certain by shape); the division of the first ten is probable. Not checked by an Occitan scholar.

Paris, Bibliothèque nationale de France, Latin 2819. Works of the Church Fathers and a processional, 87 ff., 245 x 180 mm; the last part (ff. 78-86v) is a processional
for the abbey of Saint-Maurin in the Agenais, a dependency of Moissac, with Aquitanian notation. BnF: end of the 11th or beginning of the 12th century.
Image: Gallica btv1b84272311, view 180 (colour, 1456 x 2009 px, largest size offered).

BnF notice (read through its copy in Biblissima; the BnF page itself did not load on 28 Dec 2026): on f. 84v, in the margin, a vertical
inscription of the 13th century in red letters, "probablement formule magique cryptographique : 'Era, vada, pascant [...]'".

## Reading

    e R a | v a | d a P a s | c a n t a z | s E i o R | k e | F E S T A | E S
    Era va d'a pas: cantaz, seior, ke festa es.
    Now go at a walking pace: sing, lords, for it is a feast.

- The step that opened it: letter 22, taken for h(x?) on 25 Dec 2026, is k. The same letter, a tall stem with an arch and a tick, begins "karismatum" in the main text of the same page.
- `cantaz`: "sing!", plural command (usual later spelling cantatz). `ke festa es`: "for it is a feast".
- `seior`: lords (senhor, the plural form of address; the singular would be senher); this spelling was not found in the texts searched, seinor and senior are common.
- `d'a pas`: "at walking pace, slowly". Levy, Provenzalisches Supplement-Wörterbuch VI (1910), s.v. pas 4 ("im Schritt, langsam, gemächlich"), with quotations.
  The Song of the Albigensian Crusade has "tot suau e d'a pas" (line 2163, quoted by Levy VII s.v. suau 10, "langsam").
- `era`: "now", as in Bernart de Ventadorn's "Era·m cosselhatz, senhor", "Now give me your advice, my lords", which has the same build: era, a command, senhor.
- `va`: "go!" (singular) or "he/she/it goes". Beside plural `cantaz` this is uneven. `va d'a pas` may be said to one person, or of the procession.
- Alternatives for letters 1-10: letter 8 could be r ("... aras cantaz", "now sing"); `vad' a pas` (vada, "let him / it go", with a pas, which Levy lists beside d'a pas): it would remove the clash of singular and plural and means nearly the same, but Raynouard gives the subjunctive as vaza. No division found that explains the first five letters better.
- Language: Occitan, not French (Catalan is close and was not tested; the Agenais speaks for Occitan): cantaz and festa keep the a that French changes (chantez, feste). Not Gascon as later written (Gascon has hesta).

The book is a processional: its chants are sung while walking. The page has chants for the time after Easter, for Pentecost and for summer ("De estate").
So a line that says "go slowly, sing, it is a feast" suits the place. Whether it is a joke, an instruction or the start of a song is not known.

Date: BnF says 13th century. The letter forms look like those of the red headings of the same page (E, F, S, T); this is an observation from the scan, not a dating.

A small faint grey mark sits just below nearly every red letter, evenly spaced (about 48 px): perhaps pricking or ruling marks with one letter written at each. Not explained further.

## Checks

- Blind transcription by a second AI agent (shapes only): 30 of 30 letters the same; it marked 8, 10, 18, 21, 24, 25 as less sure (`transcription_blind.txt`).
- Word-division test (`test_segment.py`): the 30 letters are cut into known words of a language, and the score is compared with 500 shuffles of the same letters.
  Word lists: Raynouard, Lexique roman I (1838), the medieval texts at 25-53% of the OCR (59,698 words) and at 75-100% (53,817 words); Gutenberg Latin and Italian (`lang/corpora`);
  Old French: Cloetta, Poème moral, and Foerster, Li sermon saint Bernart (OCR, 195,023 words).

      Occitan (epic, romance)   z 3.5   no shuffle as good     era va d a pas cant a Z sei or K e fes ta es
      Occitan (lyric, didactic) z 2.8   best shuffle better    era va d a pas cant a Z se I or K e fes ta es
      Old French                z 3.2   no shuffle as good     er a va da pas cant az se ior ke fest aes
      Italian                   z 2.5   best shuffle better
      Latin                     z 1.9   best shuffle better

  The test finds the words but cannot tell Occitan from Old French; the word forms do that (above). The word lists are OCR and contain scraps.
- Letter 24 is F and not E: it has the flourish of the large red F that ends the heading "DE P..." on this page.

## Prior art

- BnF notice: the transcription "Era, vada, pascant [...]" and the guess of a magic formula. No reading.
- J. Dufour, "Les manuscrits liturgiques de Moissac", Cahiers de Fanjeaux 17 (1982), 129: describes the book, not the line (Persée text searched).
- Clunypedia, Saint-Maurin; MMMO source 13130: no mention. Bischoff 1954: no. Project lists (`known.py`, DECODE harvest included): no entry. Web searches 25 and 28 Dec 2026: nothing.
- Not opened: Dufour, La bibliothèque et le scriptorium de Moissac (1972); Huglo, RISM B XIV/2, pp. 116-117; J. Delvert, M. Goullet and G. Dumas, Que vive la mémoire: Abbaye bénédictine de Saint-Maurin, la légende et les chants de processions (1996), pp. 63-71. One of them may already read the line.

## Remaining gaps

- letters 1-10 (era va d'a pas): word division probable, not certain; blocker: too short. An Occitan scholar could judge it.

## Escalation

- siblings: the openings before and after (ff. 83v-84r, 85v-86r) have no matching column.
- clear pages: the page's own headings and main text were used to settle k, F, E and R.
- known keys: none needed; the vowels stand in place.
- print: dictionaries of Levy and Raynouard searched; the three books above are not online.
- key rebuild: not applicable, plain text.
- retry: the reading was redone after the blind transcription; no letter changed.

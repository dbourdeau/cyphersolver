# lang/ — shared language models

Every target used to build its own character n-gram model: about 25 `lm.py` / `build_lm.py` scripts, each with its own
normaliser and smoothing, several reaching into another target's folder for its corpus (`../targets/beale/lmcorpus`,
`../targets/bethune/xivrey`, `../targets/adfgvx/corpus`). This directory replaces that with one registry and one engine. New targets
should start here; the old per-folder scripts stay where they are so past results reproduce exactly.

| file | what it is |
|---|---|
| `sources.json` | every corpus: language, period, genre, and how to get it (Gutenberg ids, Internet Archive ids, URLs, or files a target already downloaded) |
| `models.json` | every model: which sources, which normalisation, order, spaces or not, what it is for, which old scripts it replaces |
| `lm.py` | normaliser, the two engines (`DenseLM` numpy, order ≤ 5; `SparseLM` dict, order 6–8), `load()` and `best_language()` |
| `corpora.py` | fetches a source into `lang/corpora/<id>.txt` |
| `corpora/`, `cache/` | fetched text and built tables; git-ignored, rebuilt on demand |

## Using it from a target

```python
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from lang import lm

m = lm.load('fr-1600-letters')           # first call fetches + builds (seconds), later calls load the cache
m.per_char(lm.norm(decrypt, 'early'))     # mean log-prob per char: real text ≈ -1.1 to -1.8, gibberish ≈ -6
x = m.encode(candidate); m.score_idx(x)   # int-array form for annealing inner loops
lm.best_language(decrypt)                 # [(score, model), ...] over the language-ID set
lm.load('it-modern', order=4, spaces=False)   # any order/spacing variant, cached separately
```

From the shell: `python -m lang.lm <model> "some text"` scores text; `python -m lang.corpora` lists sources and which
are cached; `python -m lang.lm <model> --rebuild` rebuilds.

## Normalisation schemes (`lm.norm`)

| scheme | rule | use for |
|---|---|---|
| `modern` | lowercase, accents stripped, a–z | anything after c. 1700; WW1/WW2 |
| `early` | as modern, plus j→i, v→u | 15th–17th-c. vernacular: the cipher clerks did not distinguish them |
| `latin` | as early, plus k→c, y→i, w→u | Latin |
| `enigma` | umlauts ae/oe/ue, ß→sz, ch/ck→q | German Enigma/Wehrmacht traffic |
| `hebrew` | Hebrew script: points, cantillation and maqqef dropped, final forms folded; 22 consonants | Hebrew letter ciphers |
| `ja` | Arabic-script text mapped letter by letter to Hebrew letters (th to t, dh to d, kh to h, dad to tsade, za to tet, ghayn to ayin): 22 letters | Judaeo-Arabic in Hebrew script |
| `greek` | Greek script by sound: η υ ει οι → ι, αι → ε, ω → ο, ου → υ, αυ/ευ → αβ/εβ, doubles single; 22 letters | phonetically spelled Greek |
| `arabic` | Arabic script: vowel signs, shadda, tatweel and hamza dropped, alif variants and alif maqṣūra → alif, ta marbūṭa kept; 29 letters | Arabic letter ciphers |

Always normalise candidate plaintext with the same scheme as the model (`models.json` → `norm`).

## The models

| id | language, period | corpus | use for |
|---|---|---|---|
| `en-modern` | English 1600–1920 | 24 Gutenberg classics, 15 M | default English |
| `en-1640s` | English 1640–1700 | Carisbrooke histories + above | Civil War / Restoration |
| `en-elgar` | English 1890–1930 | Elgar's 23 letters + quoted speech from Powell 1937 (49 k, ×30) over en-gutenberg | Elgar's private register (dorabella) |
| `fr-modern` | French 1700–1920 | 28 Gutenberg texts, 11 M | later French, language ID |
| `fr-1530-despatches` | French 1525–1600 | Du Bellay, Nevers, League letters + fr-modern | François I – Henri III despatches |
| `fr-1600-letters` | French 1570–1640 | Lettres missives de Henri IV, 7.9 M | default for 1570–1640 French |
| `fr-1650-rome` | French 1600–1670 | Guizot's Bordeaux despatches + Henri IV, order 7, no spaces | code-group work, mid-17th c. |
| `fr-grand-siecle` | French 1630–1700 | Sévigné, Retz, Pascal, Corneille, quadgram | literary 17th-c. French |
| `fro-1200` | Old French 1100–1300 | Walloon and Picard prose and verse (Li sermon saint Bernart, Li Dialoge Gregoire lo pape with the Latin lines dropped, Poème moral, Aucassin), the Oxford Roland and Oxford Psalter, Pannier's lapidaries, and two recipe collections at triple weight (Salmon's Cambrai remedies 1891, Meyer's *Recettes médicales en français* 1908), all Internet Archive OCR of pre-1900 editions, 2.65 M; norm `early`. `totes fevres garir et de nostre dame et des sains` scores −1.36 (fr-1600-letters −1.75), gibberish −6.5 | 12th–13th-c. charms and recipes (vienna1134) |
| `la-recipes` | Latin medical recipes 500–1550 | Antidotarium Nicolai (van den Berg 1917, ×3), Sigerist 1923 receptaria (×2), Theodorus Priscianus, Mesue 1513, Collectio Salernitana I-II, IV, Dispensarium Nicolai Praepositi, Medici antiqui 1547 (with Trotula), Macer 1515, Leechdoms I Latin; Latin-only paragraphs, 8.3 M. Two sources are local files under `targets/vienna1134/work/crib/` (git-ignored): rebuild with `targets/vienna1134/tools/build_la_recipes.py`. Recipe Latin ≈ −1.1/char, Caesar −1.5, gibberish −4.1 | receptaria, antidotaria (vienna1134) |
| `de-modern` | German 1780–1945 | Gutenberg, 3.2 M | ADFGVX, Abwehr, Orpo |
| `de-1500s` | German 1470–1610 | DTA prints 1472–1609 | 16th-c. chancery German |
| `de-1640s` | German 1600–1670 | DTA: Theatrum Europaeum I (1635), Olearius (1647), Simplicissimus (1669) + the 1470–1610 prints | Thirty Years' War letters (baner1640) |
| `de-1740s` | German 1720–1770 | DTA: 202 texts of 1724–1767, Berlin newspapers 1737–41, Hamburgischer Correspondent, Bayreuth 1752, military and state writing, 23.6 M | Austrian Succession / Seven Years' War letters (waldeck1744) |
| `de-enigma` | German 1930–1945 | same, Enigma conventions | Wehrmacht traffic |
| `nl-modern` | Dutch | Gutenberg | Thurloe, Abwehr |
| `nl-1600` | Dutch 1570-1650 | DBNL prose (Marnix, Coornhert, Van Mander, Bredero, Hooft), built by `python -m lang.build_nl1600` | casimir1618 (Willem Lodewijk 1594) |
| `pl-1790` | Polish 1780-1795 | pl-gutenberg respelled to 1780s spelling (iest, moie, wczoray, -cya) + the Deboli clear despatches, built by `python -m lang.build_pl1790` | Stanislavian Polish (deboli1789) |
| `es-modern` | Spanish | Gutenberg incl. Quijote, 6 M | default Spanish |
| `es-golden-age` | Spanish 1490–1650 | Quijote + Memorias (Villa) | Habsburg-era Spanish |
| `ca-modern` | Catalan | Gutenberg + Tirant lo Blanc | Crown of Aragon |
| `it-modern` | Italian 1800–1920 | Gutenberg, 9.4 M | default Italian |
| `it-cinquecento` | Italian 1490–1620 | Guicciardini/Machiavelli + Nuntiaturberichte, 31 M | Renaissance diplomatic Italian |
| `it-venezia` | Italian 1520–1620 | it-cinquecento + Albèri's *Relazioni degli ambasciatori veneti* (9 vols, double weight), 47 M | Venetian Senate letters and despatches (ottobon) |
| `la` | Latin | 27 Gutenberg texts, 6.8 M | papal, imperial, humanist |
| `la-letters` | Latin letters, classical-1520 | Latin Library (CLTK mirror on GitHub): Piccolomini, Poggio, Petrarch, Erasmus, Cicero letters, 1.9 M | 15th-c. diplomatic Latin; reachable when Gutenberg is not (buda1490) |
| `ar-jahiz` | Arabic, 9th century | OpenITI, al-Jahiz, *Rasail* (Hindawi selection), 451,970 normalized characters including spaces and editorial matter, norm `arabic` | Abbasid literary prose comparison (vindob11016) |
| `ar-mamluk` | Arabic c. 1320–1370 | OpenITI: diwans of Ṣafī al-Dīn al-Ḥillī and Ibn Nubāta, al-Ṣafadī's *Kashf al-ḥāl* and *Alḥān al-sawājiʿ*, al-ʿUmarī's *al-Taʿrīf*, 2.2 M letters, norm `arabic` | Mamluk chancery and adab Arabic (qaysarani1350) |
| `he-tanakh` | Hebrew, biblical | 24 books of the Hebrew Bible from the Sefaria API (21,800 verses, 1.4 M consonants), norm `hebrew` (22 consonants, finals folded), built by `python -m lang.build_he_tanakh` | Hebrew-script ciphers; rough fit for Geniza prose (tsk2424, tsk2437) |
| `ja-from-arabic` | Arabic read as Judaeo-Arabic in Hebrew letters | the `ar-mamluk` corpora through the usual Arabic-to-Hebrew letter mapping (28 letters merge into 22), norm `ja` | proxy for Judaeo-Arabic in Hebrew script; real spelling differs (matres lectionis, final alif) (tsk2424, tsk2437) |
| `el-phonetic` | Greek, demotic, 1885–1910, respelled by sound | 8 Gutenberg books (Karkavitsas, Eftaliotis, Delta), 1.5 M letters, norm `greek` | vernacular Greek charms, recipes and notes spelled by sound (grec1038); not learned Greek |
| `pt-`, `da-`, `sv-`, `pl-`, `hu-`, `cy-modern` | | ~1–6 M each | language ID, northern/eastern targets |

The `nl` word list of `docs/_check_reading.py` also has the words of `nl-1670-prose` (Dutch political and diplomatic prose of 1650-1700, `python -m lang.build_nl1670`). Run that after any `--build-lexicons` that rewrites `nl`. `lang/lexicons/borrowed/nl.json.gz` is the former list, the only one a sentence of another language may borrow.

The `es` word list has the words of `es-1600-documents` in the same way (Spanish letters, reports and acts of 1480-1650, `python -m lang.build_es1600`; former list in `lang/lexicons/borrowed/es.json.gz`). Run that after any `--build-lexicons` that rewrites `es`. With the longer list some short Portuguese and Italian files are taken for Spanish; for those, read the language in the output before the verdict.

**"Marginal" on a text without spaces is not evidence of a reading.** With the longer list, random text made of Dutch four-letter runs comes out "marginal" in 25 of 30 cases (4 of 30 before), and a Dutch text with one pair of letters exchanged in 44 of 127 (16 before); figures from the review of #3419. The German, French and Italian lists do the same. With spaces between the words, all these controls still fail. For Dutch, cite the verdict given with the present list (since #3419), not an older one.

The `pt` word list has the words of `pt-documents` as well (Portuguese letters, diplomatic papers and reports, `python -m lang.build_pt1900`; former list in `lang/lexicons/borrowed/pt.json.gz`). Run that after any `--build-lexicons` that rewrites `pt`. Some unspaced Spanish output is taken for Portuguese with it; read the language in the output before the verdict.

## Known gaps

- `fr-rome-1600s`: the 6.1 M-char Recueil des instructions … Rome t. II text that `targets/chaulnes/lm.py` was trained on is no
  longer on disk in any checkout. `fr-1650-rome` is Guizot + Henri IV until it is re-fetched (then add an `ia`/`url`
  recipe to `sources.json` so it survives).
- `fr-1520s-diplomatic` and `fr-rome-1600s` have no remote recipe; they build only in a checkout that has the files.
  Corpora are found in this checkout, in `../cypher` (so worktrees see the main checkout's downloads), and in any
  directory listed in `CYPHER_CORPUS_ROOTS`.
- Not migrated, because they are not character n-gram models: `targets/sunyatsen/` (Chinese word dictionary),
  `targets/milroy/word_lm.json` and `targets/bethune/lm.py`'s word model, `targets/enigma/lm_build.py` (built from the bomm Enigma trigram
  tables).

## Adding a corpus or a model

1. Add the source to `sources.json`, with a remote recipe if one exists (so it rebuilds on a fresh clone) and a
   `local` glob if a target already holds the file. Raw OCR (Internet Archive djvu text) can take `"dehyphenate": true`, which joins words split at line ends;
   `"lines": [a, b]` keeps only lines a..b of the fetched text (one article out of a journal volume, or an edition without its
   introduction and glossary); `"drop_latin": true` drops OCR lines that read as Latin (an edition printing the Latin original).
2. Add the model to `models.json`: `language`, `period`, `norm`, `order`, `spaces`, `sources`, `use_for`, `replaces`.
   Set `"language_id": false` for period- or genre-specific models so `best_language()` compares one model per language.
   A source listed twice counts at double weight (`it-venezia` does this with the Relazioni).
3. `python -m lang.lm <id> "a sentence you expect to score well"` and a line of gibberish as the control.

# Vatican, Reg. lat. 314, f. 117r-v: Latin with most letters left out (9th century)

Status: in progress

A leaf of short texts in which each word keeps only a few of its letters. Bernhard Bischoff (MIÖG 62, 1954, p. 4, no. 7)
named the parts and resolved the opening of one formula. He was not sure that secrecy was meant. Found through
`research/sweep_2026-12-26_bischoff_unread/`. Wilmart (*Codices Reginenses Latini* II, 1945, p. 190, as given on DigiVatLib) calls it *Sex crypticae
formulae*, dates it to the last quarter of the 9th century, and sends the reader to Bethmann.

## Result so far (26 Dec 2026)

| Part | Place | State |
|---|---|---|
| Months | 117r, lines 1-12 | Month, hours of daylight and sign read; **a zodiac-man text**: each sign ends with its part of the body. The words between are unread |
| Characters | 117r, lines 13-17 | **Read against a known text**: one word for the boy born on each moon, from the *puer natus* clauses of the collective lunar. Moons 5, 13 and 21 still open |
| Dreams | 117r, lines 18-26 | **Read against known texts**: the dream lunar of Cambridge, CCCC 391, and the dream clauses of the same collective lunar |
| Charter | 117r, foot | Not read; badly rubbed. Bethmann read the opening: *In nomine sanctae Trinitatis. UO. par. in ho. scae marie* |
| Formula A | 117v, lines 1-14 | Letter asking for prayers. Some clauses proposed |
| Formula B | 117v, lines 15-22 | Thanks for an ornate letter. Some clauses proposed |

`python check_reading.py` counts `reading.txt` token by token (charter not included). Moon numbers and hours count as tokens, so
the share for the first three parts is higher than the share of their real words: of the 33 character words, 17 are supported,
12 proposed and 4 unread.

    section      supported proposed unread  share supported / with proposals
    months              62        7    121  33% / 36%  of 190
    characters          77       12      4  83% / 96%  of 93
    dreams             166       17     14  84% / 93%  of 197
    formula A           14       44    141  7% / 29%  of 199
    formula B            2       50     57  2% / 48%  of 109
    all                321      130    337  41% / 57%  of 788

- **Supported** (`=`): given by a parallel text, a fixed list (months, signs, moon numbers) or a set phrase.
- **Proposed** (`~`): fits the letters and the context only, or fits a parallel after a letter was corrected with the parallel in view.

## The dream lunar

The parallel is text 9.2.4/6 in L. S. Chardonnens, *Anglo-Saxon Prognostics* (thesis, Leiden 2006, hdl 1887/4439), from CCCC 391,
pp. 718-720. Examples:

| Moon | Leaf | CCCC 391 |
|---|---|---|
| 1 | `qqu ig cur` | quicquid uideris in gaudium conuertitur |
| 2-3 | `nl ef ho nian pon` | nullum effectum habent nec in animo ponas |
| 4-5 | `ef h snh nc` | effectum habent sed nichil nocent |
| 12 | `qq ud c e s c e` | quicquid uideris certissimum esse scias caue |
| 14-15 | `ef h & br tm pr` | effectum habent & in breui tempore fiet |
| 16 | `pt ml t f s e d e` | post tempus fiet dolus erit |
| 18-19 | `i d x f s t` | intra dies .x. fiet |

- **Check.** `lunar_check.py` scores the letters of each moon against every entry of the edited text. In the true order the mean
  excess score is 0.220; the best of 20,000 shuffles reaches 0.127.
- **Independence.** The letters of moons 1 to 5 were transcribed and committed (3232cc2fbb4) before the edition was opened, with one
  letter different (`nb ef`, now `nl ef`). The rest were transcribed or re-read with the edition known, so the score is not blind.
- **It is not the same copy.** Moon 10 differs, moons 27-29 are grouped where CCCC 391 has 27-28, and the leaf has no psalm verses.

## The collective lunar: characters and the rest of the dreams

The second parallel is the collective lunar edited in the same thesis as 9.1/1 (London, Cotton Tiberius A.iii) and 9.1/3 (Sloane 475).
For each moon it says what to do, what a boy and a girl born on it will be like, how the sick will fare, and what dreams mean. The leaf
has the boy's character and the dream as two separate lists.

| Moon | Leaf, characters | Edition | Moon | Leaf, dreams | Edition |
|---|---|---|---|---|---|
| 8 | `ignt` | ignotus | 1 | `nh db s nb nm` | nihil dubius sis quia neque bonum neque malum erit |
| 10 | `ngl` | neglegens | 6 | `cu eo in coso to eao npr` | cautus esto utere consilio tuo & alio eum ne prodas |
| 12 | `bn ama` | bonus amabilis | 11 | `c e` | cautus esto |
| 14 | `mrct` | mercator | 12 | `c e sc e` | certum securus esto |
| 20 | `agrcl` | agricola | 25 | `p h pe iug` | per omines peregrinos iniunguntur |
| 23 | `pplr` | popularis | 27 | `es ac ft e` | & scias eum actum esse futurum |
| 30 | `flc` | felicissimus | 30 | `cau age` | caute agendum est |

- **Check.** `char_check.py` uses the letters exactly as committed in 052063bacf8, before this parallel was known. 15 of 28 moons fit the
  edition strictly. With the moons shuffled the mean is 0.9 and the best of 100,000 is 7.
- **Letters corrected with the edition known** are marked `~` in `reading.txt` (for example moon 24, committed as `pqns`, now `pgns` pugnans;
  moon 25 `cptl`, now `cpd` cupidus). They are not independent evidence.
- **Moon 9** reads `gran.`. Both manuscripts of the edition have *granosus*, a copying error for *gratiosus*. If the leaf has it too, it
  shares their error; the letters after *n* are not certain.
- An earlier note here said the birth lunars in Chardonnens were a different text. That was true of his separate birth lunars (9.2.2), and I
  had not compared the collective ones.

## How letters are dropped

From the lunar: the first letter of the word is nearly always kept; then the first letter of some later syllables, mostly consonants
(`cg` cogites, `nc` nocent, `tmpr` tempore); the ending is usually lost. Set phrases shrink to one letter a word (`i d` intra
dies, `f s t` fiet somnium tuum). No letter is replaced by another. This is extreme abbreviation, so the text can be recovered only
where the wording is known or very predictable. The lunar gives no sign that the aim was secrecy.

## Months

Hours run from 9 in January to 15 in July and back. Parts of the body, in the usual head-to-foot order: Aries `..ut` (caput?), Taurus
`crux` ceruix, Gemini `bro` brachia, Cancer `lat` (latus?), Leo `pct` pectus, Virgo `umb` umbilicus, Libra not found, Scorpio `spa`
unread, Sagittarius `..ona` unread, Capricorn `gnuum` genuum, Aquarius not certain, Pisces `pd e plne` pedes et plantae. Bischoff had seen the months,
hours and signs and asked "Prognostica?". No parallel text was found, so the repeated phrase `qn us qd es e im d` stays open
(*quando ...*?).

## The two formulas: clauses proposed

Not verified by any parallel. `...` marks what is skipped.

- **A, end:** *... gratie ... uestre spero ... orationum uestrarum suffragiis ... mei memores esse dignemini; concedat mihi deus diu uidere
  ...* and the close *eo affectu quo ualeo salute persoluo*. The strongest is `mi mmrs ee dgnmi`, *mei memores esse dignemini*.
- **A, opening:** Bischoff read *Almificus atque summus caelestis deus in sacrae religionis auctoritate [?]*. Bethmann saw `rlgn arc pdt et ime
  uults` there; the words are blurred now. `arc` fits *arce* letter by letter and does not fit *auctoritate*. *Religionis arce* is found
  once in the texts searched (*summa religionis arce conspicui*, PL 129). A proposal.
- **B, opening:** *... coruscantibus gemmis insertam ... refertam florentibus uerborum uestrorum ideis, necnon quasi margaritarum apicibus
  decoratam, uernantem atque ... splendente iacincto afferente redolentem, tuis mellifluis fluctibus armatam ...*: thanks for a letter "set with
  glittering gems, filled with the blooming images of your words, and adorned as if with points of pearls".
- **B, later:** *mox ... Christo retuli gratias innumeras eo quod ...*, then *innumerabilia dona*.

## Bethmann's transcription

L. Bethmann, *Archiv der Gesellschaft für ältere deutsche Geschichtskunde* 12, p. 274, printed the openings of the month notes, the charter
and both formulas as "Briefe in Geheimschrift" (letters in secret writing). His notes are from 1854, and he saw letters that are now lost or covered by a repair. He offered no reading.

| Place | Bethmann | My first copy | Now |
|---|---|---|---|
| Months, l. 1 | `nctREΓA mmr` | `..ETA mmr` | `nctR` is under the repair strip today. Unread |
| Formula A, l. 1 | `rlgn arc pdt et ime uults crds acna plrm` | `rlgn ... uuilts crds acnu plrm` | four words added |
| Formula B, l. 15 | `crscnb gmm` | `crrcnb gmm` | *coruscantibus gemmis*, also in Aldhelm on St Agnes and in the Life of St Livinus |
| Formula B, l. 15 | `ideis` | `idcr` | *ideis* |
| Formula B, l. 16 | `nn qsi mrgtr apcb` | `nn ii.. rgtr apcb` | *necnon quasi margaritarum apicibus* |
| Formula B, l. 17 | `tuis` | `cuis` | *tuis* |

The ultraviolet image agrees with him on these words as far as the letters can still be seen. It does not on two others: `mlfr` is `mlfs` on the leaf,
and `pg URin` looks like `pgllRm` or `pgllpm` (*pagellam*?), still open.

## Remaining gaps

- Month notes, the words between sign and body part: `workable`, no parallel text found yet.
- Character list, moons 5, 13 and 21 and `lpi` in moon 28: `workable`, other copies of the collective lunar may have the words.
- Dreams, 14 tokens (moons 2-5, 7-9, 20-21, 23-24): `workable`, the same.
- Formulas A and B, most words: `workable`, need a parallel; not in Zeumer or the other 36 texts searched.
- Charter at the foot of f. 117r: `illegible` on the normal and ultraviolet images.

## Escalation

- Siblings: Cambridge 391, Tiberius A.iii and Sloane 475 used. Continental copies not searched (Svenberg 1936 and 1963, Weisser 1982).
- Clear pages: the Festus glosses on f. 117v are plain Latin and unrelated. Ff. 116 and 118 not viewed.
- Print: Bischoff 1954, Bischoff 1973 and Bethmann read; Wilmart read as DigiVatLib gives him. Bischoff 1981 not seen (no readable copy online).

## Tried and failed

- Substitution and next-letter methods: not applicable, letters are missing and not changed.
- Web searches for *almificus atque summus*, for the month text and for the character list: no source found (26 Dec 2026).
- **Formulas A and B in printed collections: no source found.** `skeleton_search.py` was run on 36 texts, 10.3 million words of
  archive.org OCR and openMGH files:
  - **Zeumer, *Formulae Merowingici et Karolini aevi*** (MGH, Legum sectio V, 1886; 412,631 words), the standard edition. It is on archive.org as
    `sim_monumenta-germaniae-historica_1886`, a title that does not name it. Also Rockinger, *Drei Formelsammlungen* (1857), and Rozière,
    *Formules inédites* from Munich and Copenhagen (1859);
  - Rozière, *Recueil général des formules*, part 2 (letters and church formulas), and his *Formules inédites* from St. Gallen; the *Formelbuch* of
    Salomo III of Constance;
  - MGH *Epistolae* II (Gregory), IV (Alcuin and others), V, VII and VIII; Lupus of Ferrières (Paris edition);
  - Migne PL 88, 89, 96, 98, 99, 106, 112, 119, 121, 124, 126 and 129; openMGH Fortunatus, Symmachus, Avitus, Ennodius, Sidonius, Cassiodorus,
    Dracontius and Eugenius, Aldhelm, and three volumes of Merovingian lives.
  - Best scores, A: 33 in Zeumer (shuffled order reaches 34), 38 in any text (shuffled 41).
  - Best scores, B: 40 in Zeumer's text and 44 in his notes (shuffled 33). Both fall on one letter of recommendation, *Collectio Sangallensis*
    24, at *redolentium more flagrantissimorum aromatum*; the notes print the phrase twice. Without the tokens `rdolntm`, `flgrns` and
    `armtm` the passage drops to 15 and 14, below shuffled order. It shares three scent words with the leaf and nothing else: not the source.
    It does show the three words together, so `armtm` (l. 17, proposed *armatam*) may be a form of *aroma*. Not decided.
  - A word search for *almificus* near *summus* or *religio*, and for *apices* near *decoratus*, *vernans* or *redolens*, gave no parallel.
  - The search does find what is there: it scores 220 on the dream lunar, and finds 10 of 10 test passages of 100 words even with 60% of the
    tokens misread. The test drops letters as the lunar does; formula B may drop more.
- **Bischoff, *Salzburger Formelbücher und Briefe* (1973)**, found through DigiVatLib's bibliography. P. 63 lists the leaf as "two letter
  formulas strongly shortened by leaving out many letters", with no reading or source beyond his 1954 note. Neither formula is among the letters he
  edits: A scores 31 (shuffled 27) on letter III,22, whose opening and close do not agree with the leaf; B scores 25 (shuffled 26). Letter II,1 also
  begins *Almifico*, but goes on differently. It opens a collection in alphabetical order; the leaf's two formulas begin with A and B,
  so they may come from such a collection. Nothing proves it.
- Formula B again in all 37 texts after the corrections from Bethmann: best 43, on the same three
  scent words in Zeumer's notes and in the other editions of that letter; nothing else passes shuffled order (at most 36).
- Charter: 86 rough tokens against Rozière part 2, Salomo's book, *Leechdoms* III and Chardonnens: 44, shuffled 43. Against Zeumer: 37, shuffled 39.
  Against 5,207 charters, 1.3 million words, of the Hamburg project *Formulae - Litterae - Chartae* (GitHub, `formulae-open`): 35, shuffled 44. Nothing.
- Months against *Leechdoms* III and Chardonnens: 58, shuffled 55. Against Zeumer: 49, shuffled 48, on his modern commentary. Nothing.
- A word-by-word expansion of all of A and B by a language model was not attempted: without a parallel it could not be checked.

## Next

1. Bischoff, *Mittelalterliche Studien* III (1981) 120-148, no. 7, in a library: does it add anything to 1954?
2. Ganz (ed.), *Tironische Noten* (1990), cites the manuscript (Saint Louis bibliography of Vatican manuscripts); page and reason not known.
3. Svenberg 1936 and 1963 and Weisser 1982 for a copy of the collective lunar closer to the leaf.
4. For the formulas: MGH *Epistolae* III and VI and Rozière part 1 are not searched (not found as text). Formula letters edited since 1886 are the
   other place to look. Run `python skeleton_search.py A <text>` and `B`. The MGH site (dmgh.de) shuts out AI crawlers by name in its robots.txt: do not
   fetch its texts by script.
5. Ff. 116r-v and 118r-v on DigiVatLib have special images: check for more of the same hand.

## Images

DigiVatLib `MSS_Reg.lat.314`, canvases 0246 (117r), 0247 (117r UV), 0248 (117v), 0249 (117v UV). No image is kept in git.

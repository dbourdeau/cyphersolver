# Vatican, Reg. lat. 314, f. 117r-v: Latin with most letters left out (9th century)

Status: in progress

A leaf of short texts in which each word keeps only a few of its letters. Bernhard Bischoff (MIÖG 62, 1954, p. 4, no. 7)
named the parts and resolved the opening of one formula. He was not sure that secrecy was meant. Found through
`research/sweep_2026-12-26_bischoff_unread/`.

## Result so far (26 Dec 2026)

| Part | Place | State |
|---|---|---|
| Months | 117r, lines 1-12 | Month, hours of daylight and sign read; **a zodiac-man text**: each sign ends with its part of the body. The words between are unread |
| Characters | 117r, lines 13-17 | One word for each of 30 moons, probably the character of a child born on it. 12 of 33 words have a proposed reading (*mercator*, *agricola*, *eruditus* ...); none is checked against a parallel |
| Dreams | 117r, lines 18-26 | **Read against a known text**: the dream lunar of Cambridge, Corpus Christi College 391, moon by moon |
| Charter | 117r, foot | Not read; badly rubbed. Opens *In nomine sancte ...* |
| Formula A | 117v, lines 1-14 | Letter asking for prayers. Some clauses proposed |
| Formula B | 117v, lines 15-22 | Thanks for an ornate letter. Some clauses proposed |

`python check_reading.py` counts `reading.txt` token by token (charter not included). Moon numbers and hours count as tokens, so
the share for the first three parts is higher than the share of their real words.

    section      supported proposed unread  share supported / with proposals
    months              62        7    121  33% / 36%  of 190
    characters          56       12     21  63% / 76%  of 89
    dreams             146       16     36  74% / 82%  of 198
    formula A           13       43    139  7% / 29%  of 195
    formula B            0       46     63  0% / 42%  of 109
    all                277      124    380  35% / 51%  of 781

- **Supported** (`=`): given by a parallel text, a fixed list (months, signs, moon numbers) or a set phrase.
- **Proposed** (`~`): fits the letters and the context, nothing more. Not a reading.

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
- **B:** *... gemmis insertam ... refertam ... uerborum uestrorum ... apicibus decoratam uernantem atque ... splendente iacincto afferente
  redolentem, cuius mellifluis fluctibus armatam ...* and *mox ... Christo retuli gratias innumeras eo quod ...*, then *innumerabilia dona*.

## Remaining gaps

- Month notes, the words between sign and body part: `workable`, no parallel text found yet.
- Character list, 21 of the 33 words: `workable`, needs a birth lunar in single words.
- Formulas A and B, most words: `workable`, need a parallel in a Carolingian letter collection.
- Charter at the foot of f. 117r: `illegible` on the normal and ultraviolet images.

## Escalation

- Siblings: Cambridge 391 used. Other dream and birth lunars not searched one by one (Svenberg, Weisser).
- Clear pages: the Festus glosses on f. 117v are plain Latin and unrelated. Ff. 116 and 118 not viewed.
- Print: Bischoff 1954 read; Bischoff 1981, Wilmart and Bethmann not opened.

## Tried and failed

- Substitution and next-letter methods: not applicable, letters are missing and not changed.
- Web searches for *almificus atque summus*, for the month text and for the character list: no source found (26 Dec 2026).
- The birth lunars in Chardonnens 9.2.2 against the character list: a different text (*Luna iii infirmus erit* there, moon 5 here).
- A word-by-word expansion of all of A and B by a language model was not attempted: without a parallel it could not be checked.

## Next

1. Wilmart, *Codices Reginenses Latini* II 190, and Bethmann, *Archiv* 12, 274: may print more. Not opened.
2. Bischoff, *Mittelalterliche Studien* III (1981) 120-148, for additions to no. 7. Not opened.
3. Svenberg 1936 and Weisser 1982 for a birth lunar in single words and a closer dream lunar.
4. Carolingian letter collections (MGH Epistolae, Formulae) for *gemmis ... insertam*, *apicibus decoratam*.
5. Ff. 116r-v and 118r-v on DigiVatLib have special images: check for more of the same hand.

## Images

DigiVatLib `MSS_Reg.lat.314`, canvases 0246 (117r), 0247 (117r UV), 0248 (117v), 0249 (117v UV). No image is kept in git.

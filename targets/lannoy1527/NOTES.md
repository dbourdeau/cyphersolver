# Lope de Soria (Genoa) to Charles de Lannoy, viceroy of Naples, 7 March 1527 — Estense, Autografoteca Campori (catalogue 1562)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Outcome (6 Nov 2026): key recovered from ciphertext-only; 95.5% of cipher tokens measured; read in part by the cipher-word count of 16 Nov 2026 (732 of 783 cipher words, 93.5%).** Letter key recovered by
joint annealing with no crib; code groups valued by context; 14 single code groups (names, rare words) open.

Catalogue entry 1562. Worked from 6 Nov 2026 (Claude Opus 5.5, in Daniel Bourdeau's session).

## The document

Biblioteca Estense Universitaria, Modena, Autografoteca Campori, Lettera L, "Lope de Soria", cc. 9-12. Record:
https://lodovico.medialibrary.it/media/schedadl.aspx?id=3409a92a-8c78-44bc-a7c4-920fbacb3126 ("Lettera parzialmente
cifrata"). IIIF manifest https://edl-jarvis.cultura.gov.it/meta/iiif/3409a92a-8c78-44bc-a7c4-920fbacb3126/manifest,
licence CC BY-NC-SA. The image server refuses regions over about 1600 px ("Request exceeds server image size limit"):
the full-size leaves (about 3170 x 4480) were stitched from 1500-px tiles (`img/`, git-ignored).

Addressed "Ill.mo y Ex.mo Señor" (Lannoy, prince of Sulmona); signed at Genoa, "De Genoua a vij de março M.D.xxvij".

| side | content |
|---|---|
| 9r | clear: Soria's last letter was of the 23rd of last month "por via de" + a short cipher run; Captain Bracamonte bears this letter; the viceroy's letter of 3 December received; saltpetre (salitre) sent for the galleys, seven mule-loads of gunpowder sent to the Duke of Bourbon near Piacenza, the saltpetre convoy taken by the enemy at the mouth of the [Tesino?]; "Aca se han sentido estos dias diversas nuevas"; "Aqui estamos agora libre de trigo porque es entrada una carraca cargada dello" |
| 9v | "de manera que de la hambre pasamos fuera por agora, pero" + about 28 lines of cipher; then clear "Segun aca hacemos entendido" + about 12 lines of cipher |
| 10r | clear: the Duke [of Genoa] and the Comunidad have spoken to Soria about the remedy for this land, the French fleet at Savona doing harm; the remedy is to have many galleys, to be strong at sea so their ships and merchandise may come safely; "la determinacion es que" + cipher; the prince [Doria?] will arm three galleys, "hasta XX cuerpos de galeras"; + about 18 lines of cipher; "y han me dicho el dicho duque y los de la Comunidad que es menester para que se haga breve que" + 3 lines of cipher |
| 10v | about 22 lines of cipher; clear "el señor duque de Borbon con el exercito arribo junto a Rezo a los xxvij del passado ..., el duque de Ferrara ..., caminar hazia Florencia y si fuere necessario hazia Roma"; cipher; "el s. Antonio de Leyva queda a la guarda y govierno de Milan"; Count Lodron's campaign ... |
| 11r | clear "de Lodron anda con su campillo por el Monferrat haziendo algunos daños; en Ast hay obra de dos mil hombres y cien lanzas francesas ... el Rey es ydo en Picardia para tractar la conclusion de casarse con la hija del Rey de Inglaterra" + 7 lines of cipher; clear "porque el dicho Bracamonte esta cada hora para partir en una carraca que va para Sicilia ... por letras de Francia de los [?] del ponte se entiende que" + 4 lines of cipher; closing, date and signature "A. V. Ill.ma y Ex.ma S.a" |
| 11v, 12r, 12v | bleed-through only; the address leaf |

The catalogue vetting (3 Nov 2026) saw cipher on 10r and 11r only; 9v and 10v are also nearly all cipher.

## Prior work and key search (6 Nov 2026)

- No decipherment on the leaves (no interlinear or marginal plaintext) and no clear copy filed with them.
- DECODE: no record of this letter, of the Autografoteca Campori, or of any Lannoy-Soria letter (list dump and view
  dumps searched for Soria, Lannoy, Sulmona and RAH 9/29-9/41).
- **Soria's keys in the repo do not fit.** Key B (`targets/soria1523/keyB.md`, Soria-Charles V 1523-27; code initials
  z, y, x, t, s, p: zog = de, sub = que) and key A (cap = que, lod = de) have different code groups. This letter's
  groups are lab, leb, den, dan, dri, pre, ral, gis, ges, mor, mur, com, cem, fip, sim, ... (initials b c d f g l m p r s t z).
- **Lannoy's own cipher with Charles V** (Kolosova's Ko.5; O. Kolosova, *El lenguaje secreto de la diplomacia de
  Carlos V (1521-1527)*, master's thesis (Máster en Investigación en Lenguas y Literaturas), Valencia, May 2016
  (title page of `prior/kolosova2017.txt`; corrected 20 Dec 2026 from "thesis, Valencia 2017"), http://hdl.handle.net/10550/66216, pp. 63-89;
  the Ko numbering is her doctoral thesis's, 2017, TESEO 34168, per Cryptiana spanish2C.htm via the 6 Dec 2026 sweep): its letter table
  (p. 65) shares several signs with this letter (11 and oo = a, 4 = c, 3 = d, 7 = l, ∠ = g, ff / g# / # = u-v,
  + = n), but its code groups (initials 3/z n m g f p t s: mnr = con, mop = en, nn = de, poo = para, pio = por,
  te = sobre) are not this letter's. Ko.6 is probably key B: the master's thesis prints Soria's de = z-o-g (p. 98), and the Ko numbering is the
  doctoral thesis's.
  The thesis PDF is in `prior/` (git-ignored).
- **BRAH 9/15 key book** (DECODE R9815-R9832, images in `targets/soria1523/keys/`): looked through again for these
  groups; its tables are Ferdinand-era keys (Cabrero, Castile, Naples c. 1500-1516); none has them.
- Tomokiyo, cryptiana `spanish2.htm` (fetched 6 Nov 2026) and Galende Diaz 1992 (as summarised there): Soria's keys
  with Charles V (Ciphers 1, 2), with King Ferdinand, with the viceroy of Sicily (two-letter codes) and with Leyva
  (syllabic); no Soria-Lannoy key is described. Galende Diaz 1992 itself not seen (no open copy found).
- CSP Spain III.2 (Feb-Apr 1527) calendars Lannoy to Soria, Florence 13 Apr 1527 ("your worship's two letters of the
  5th inst; one of them in cipher") and Siena 25 Apr 1527, both from Soria's archive copies (RAH Salazar A-40), clear.
  It does not calendar this letter. Villa's *Memorias* (1875) prints Soria to the Emperor of 15 March 1527 (p. 71);
  the OCR copy in `lang/corpora` does not carry its text legibly; not used.

## How the key was recovered (6 Nov 2026)

Ciphertext-only: no crib, no key, no clear copy. Claude Opus 5.5.

1. **Transcription.** Sign legend (`transcription/LEGEND.md`); two sub-agents transcribed 9r/9v/11r and 10r/10v from
   full-resolution line crops, one token per sign or code group (`transcription/00*.txt`; 2494 tokens with 53 frame
   marks, `ciphertext.txt`). No human has checked it.
2. **Control.** The joint sign/code-group annealer of cardona1517 (`solve/wsa5.c`, compiled under WSL; driver
   `solve/ann.py`) scored on a 5-gram model of 1520s chancery Spanish (`solve/build_lm.py`: Villa's *Memorias* letters
   of 1526-27, Danvila MHE 37, Soria's own 1523/1527 readings). Matched control, Danvila MHE 38 enciphered with 40
   signs and 70 groups (1408 tokens): 100% of sign tokens; noisy control (43 signs, 110 groups, 5% misread signs,
   1001 tokens): 93-95% of sign tokens in every top run (`solve/control_noisy.log`).
3. **Letters.** On the first 687 tokens the top 3 of 16 runs agreed on 96-99% of sign tokens and the output read as
   Spanish. On the full transcription (22 runs x 6M) the top 4 runs agree on 100% of sign tokens. Two transcription
   splits came out of the decode and were checked in the images: a closed 4 (= o) and an open 4 (`4s`, = s), from
   c-o-s-a / o-d-i-o-s-a; agent A's footed z (= u, n-u-estras) against agent B's crossed z (= d, meata-d).
4. **Code groups.** Valued from the decoded context (`solve/kwic.py`), whole words and syllables as in Soria's key B:
   dri que, leb de (se de-clare), den no (Ge-no-ua), lue es (nu-es-tras, es men-es-ter), ral con (con-tribuyan,
   con-tra), lab las, fip galeras, muc/mur la, moc/mor los, mic/mir lo, lie esto, loe esta/este, gis haze, ges ha,
   cem para, zer muy, sem todo, sim toda, fib porque, dan si (si-n duda, si-endo), pre Su Magestad, lae el, nat
   papa, pof como, goq Francia, cam por, tin aqui, bil fab hasta aqui, dun aunque, zir mas, fob orden, zar mucho,
   pif assi, lee ello. Key: `key.tsv`.
5. **Polyvalent signs and frame marks.** `to` = g (gasto, governarse) and a (armada, buena), checked in the images of
   10r L07, L25, L29; `#` = e (tienen) and q (q-u-itar, q-u-ien, q-u-al); `ff` = i/e; `V` = rr (Fe-rr-ara, Nava-rr-o);
   `o^` = ie (qualquiera). Soria's key A of 1523 has the same kind of variant (P = a/g, targets/soria1523).
   `11`, `g#`, `-o-` open and close each cipher run (9r: "por via de | Ferrara |"); g# is also ha in the text
   (a ha-zia = hazia). Lannoy's cipher has such markers (Kolosova 2016 p. 64).
6. **Reading and measure.** `reading_aligned.txt` (run by run), aligned to the decode token by token by
   `solve/measure.py`: **2332 of 2441 counted cipher tokens read = 95.5%** (frame marks not counted; doubtful
   words [?], unvalued groups and signs unread). Running text with the clear passages `reading.md`, translation
   `reading_en.md`, raw decode `reading_raw.txt`.
7. **Validation** (`docs/_validate.py`, `validation.tsv`, 2325 read tokens): reading -1.917 per letter, random keys
   -4.566 (z 7.0), keys fitted to shuffled text -2.785 (z 79.4): pass.

## What the letter says

Soria reports, in cipher, that some citizens are talking with the Pope of a union of the city's factions, of
governing as a republic and of neutrality, which he has opposed; that the draft agreement negotiated with the Pope
leaves each side what it holds in Italy, so Savona and the riviera would stay French, and Genoa asks that any
settlement restore them; that the Duke [the doge Antoniotto Adorno] and the Commune will arm galleys (three of the
prince's, three more, His Majesty's three = nine) if Charles V pays half, and want the six imperial galleys at Naples
to join them: fifteen together would break the French galleys anywhere; that the commune is poor and tired and its
bad elements talk of changing sides; that the King of France has sent money to fortify Savona, which has invited
him, and orders Pedro Navarro with the galleys towards Naples; and that the King and the Venetians offered someone
([riz]) the kingdom of Naples, who wants Milan too. Bourbon's army, near Reggio, has "muy poco dinero".

## Read share over cipher words only (16 Nov 2026)

README Conventions (16 Nov 2026): the read share counts the words written in cipher only. `reading.md` sets the
enciphered passages between ⟨ ⟩ inside the clear Spanish; the count is taken over the words between ⟨ ⟩ (text before
`## Open`), the clear text and the `## Open` notes left out.

- The letter: no read_share was recorded (the scan's whole-file 0.968 included the `## Open` notes) -> **0.935**
  (732 of 783 cipher words). Unread, 51 words: the code groups with no value (`[lir]`, `[tmi]`, `[rez]`, `[lax pax]`
  twice, `[zaz]`, `[giq]`, `[xup]`, `[fub]`, `[bel]`, `[lex]`, `[4]`, `[gas]s`, `[riz]`), the sign `{/}`, the bare `[?]`
  marks, every word marked `word[?]`, the unmarked words inside two doubtful spots named under `## Open` (*es* in
  "algd es", 9v L12-13; *comen* in the water-washed last line of 9v) and the ellipsis that ends that line (one word,
  extent unknown). The valued code group `[zir = mas]` is read; the gloss `[= riberas]` after *rimeras* is not a word.
- Class: read -> **read in part** (under 95%). The token measure (2332 of 2441 cipher tokens, 95.5%, `solve/measure.py`)
  is unchanged: it counts signs, not words, and the code groups and doubtful words are short words in many signs'
  company. Remaining gaps and Escalation already list every unread piece with its blocker.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py lannoy1527` apply key.tsv to `solve/tokens.txt`, run by run, and compare it with
`reading_aligned.txt`, with `solve/measure.py`'s rules. The frame marks 11, -o- and ny are left out; g# is read as *ha*
wherever it stands, as the reading reads it. Polyvalent signs (to = g/a, ff = i/e, # = e/q, loe = esta/este) are
declared as polyphony. Result: 744 of 781 words of the reading are the key's output (95.3%; 97.3% with the declared
polyphony). 11 words differ with a mark and none without, so the replay reproduces. The differences were unmarked before; 34
brackets were added to `reading_aligned.txt`. They cover a `j`/`z` (d) read *de*, a doubled sign or letter left out (*capitul[o]s*), a sign read
with another letter (*nue[u]e*, *[u]erdad*, *conser[u]acion*), and the unvalued sign `ep` read *f* (*e[f]ecto*). No word
of the reading changed. `solve/measure.py` ignores these brackets, so the measure is unchanged (2332 of 2441 tokens).
`reading.md`, the polished prose, is not marked: it already departs from `reading_aligned.txt` in places (*de esto de
algun* there is *de algun*).

## Second look at 9v lines 1-5 (issue 2373, 15 Dec 2026)

Craig Vander Galien (issue #2373, 14 Dec 2026; Gemini and OpenAI Codex as tools under his direction, all model work internal; he reports reviewing the check) checked the first five lines of the second paragraph of c. 9v (after *Segũ aca hauemos entendido*, through `den 7 tz`) and one group on c. 10v. He proposes no key value:

- **9v L3, token 87**: he favors `tin` for the group recorded as `tmi`. Between `s` and `zer` the cross-stroke of t leads into three short downstrokes with one dot near the right end, the same sequence as the group transcribed `tin` before the closing `11` in `0010v_L06` (10v, about 525-620, 1285). He finds no fourth downstroke on 9v; in his first pass the preceding s and the small group ran together. With the existing `tin = aqui` the text reads *estan aqui muy esca[n]dalezados*, parallel to *que ternemos aqui* in the other passage; the n of *esca[n]dalezados* is still supplied.
- **9v L4, tokens 109-110**: after the raised 3 at position 108 he cannot separate a free-standing open 4 before `fib` (111); he would mark `g# 4s` as uncertain and leave *ha[?] s[?]* open.

Our look (15 Dec 2026, an AI agent for the maintainers, one reader, crops of the 9v group and of the 10v `tin` on the Estense IIIF images) : both groups show a crossed t, three short downstrokes and a dot, and look alike at that crop. Tokens 109-110 were not looked at. Not applied: `tmi` stays an unvalued code group (it is one of the 14 unread types under Remaining gaps), and the key, the replay, the counts and the read share are unchanged. If a second reader accepts `tin`, that token moves from unread to read as *aqui*.

## Remaining gaps
- code groups lax pax, zaz, giq, xup, fub, gas, lex, tri, tmi, lir, rez, riz, bel, ten (14 types, 17 tokens; each once or twice: places, owners of galleys, rare words) - blocker: too-short; each group occurs once or twice, so the letter holds too little text to fix a value by context or by frequency, and no repeat or sibling letter in the same code exists (2026-11-21 re-run of solve/kwic.py on all 14: the contexts give at most a candidate resting on one occurrence, e.g. tri = otr in "entre otros" as a syllable group, and a person, place or title for lir, riz and rez; none is adopted, so the reading and the counts are unchanged)
- 9v L25 blotted sign under a superscript 3, and 9v L34 the water-washed last line - blocker: illegible; one image, the ink is gone
- doubtful words 9v L02 (algun go), L08 (ca lo cosa), L12-13 ([mur]s, algd es), L15 (`/` and `.4s.`), 10r L12 (sunydas), L15 (por es), 10v L02 (a [?] y al s. [?] de Borbon), 11r L07-08 (con [?] ... debaxo de l [?] dauana) - blocker: too-short; each doubtful word occurs once, the signs are read, and one occurrence gives no second context to test a reading or a sign value against

## Escalation
- [x] siblings: no other Soria-Lannoy letter in the Estense record or on DECODE; the five other Soria records in the Estense (Lettera L cc. 1-8: to Ferrante Gonzaga 1534, 1539, 1541, to Giovanni Mahona 1541; Gonzaga's draft to Soria 1539) hold no cipher at all, only clear Italian and Spanish; Lannoy's replies of 13 and 25 Apr 1527 (CSP Spain III.2 nos. 49, 54) survive only as clear copies in RAH Salazar A-40
- [x] clear-pages: the clear passages of the letter itself used as context (Bracamonte, galleys, Savona); no decipherment on the leaves
- [x] known-keys: Soria's keys A and B (targets/soria1523), Lannoy's Ko.5 (Kolosova 2016), the BRAH 9/15 key book (R9815-R9832): none fits
- [x] print: CSP Spain III.2 Feb-Apr 1527, Villa's Memorias (1875) index, Tomokiyo spanish2.htm (Galende Diaz 1992): no copy or key
- [x] key-rebuild: letter key recovered ciphertext-only by joint annealing; code groups valued by context
- [x] retry: every unread group run again through solve/kwic.py with the full key; images checked for 10r L07, L17-18, L25, L29 and 9v L08, L11

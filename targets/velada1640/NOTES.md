# Catalogue 372: Philip IV to the Marquis of Velada, Madrid, 17 December 1640 (KHA G016-A0572)

Status: read in part (11 of 18 cipher words read without supply, 61%, measured over the reading; 36 of 43 units given a
value by the table; five labels open, none in the published key: blocker no-key-material).

Contributed by Joshua Wicoff (GitHub jowicoff, ORCID 0009-0004-8884-2305), issue #2698, 18 Dec 2026: transcription
of both runs, the match with Mikel García Larragan's published reconstruction of the Siruela cipher, the alignment and
the partial reading, with OpenAI ChatGPT (GPT-6 family, Codex Work Mode) under his direction. Checked here the same day
(PR review of #2698) and taken in through the integration branch.

## Document

Koninklijk Huisarchief, The Hague, Collectie Handschriften 2e serie, G016-A0572 (Koninklijke Verzamelingen; seven
scans, KHA image ids 96169-96174 as the catalogue gives them). Scan 1 is the recto: Philip IV to Antonio Sancho
Dávila, Marquis of Velada, ambassador extraordinary in England, Madrid, 17 December 1640, countersigned Andrés de
Rozas. Clear Spanish recalling Velada from London to Flanders. Scan 3 has the address and docket. Two short cipher
runs on scan 1, body lines 3-4 and 10-11 counting from "Marques de Velada".

## The cipher

Figures, signs and syllable marks (the catalogue's "figures 4-171, signs, syllables"). Labels describe shapes
(`transcription.txt`): Run A 19 units, Run B 24, 43 in all. Both runs end in the same eight groups,
`121 50 ta na te 6 Q X` (the catalogue's `so` is the 50 shape).

## Key

Mikel García Larragan, "Criptografía (CCCXXXII): las cifras de ...", El blog de García Larragan y Cía, 22 Feb 2026
(https://mikelgarcialarragan.blogspot.com/2026/02/criptografia-cccxxxii-las-cifras-de.html): his reconstruction of the
cipher of Philip IV's letter of 10 Dec 1644 to the Count of Siruela, ambassador in Rome, with three nomenclator
images. The table is his; the contributor matched it to this 1640 letter.

Holding of the Siruela letter, as given, not checked here: the blog's text says the Archivo General de Simancas; the
PARES link in the same post (description 3911325) is the record the issue cites as Archivo Histórico de la Nobleza,
OSUNA, CT.7, D.16 (1-2), cipher and deciphered copy. The contributor says the two links are the same record. The
blog is cited for the table.

`key_siruela1644.tsv`: the labels used, with their table values and status (28 close matches including the two
probable nulls X, 7 shape-dependent units on the crossed 9 = n, the 4-like sign = o and the large bow Q = a, 1
compound `171=` = `1)` *tra* + `1=` *ta*, 7 open units on five labels). PR review: every close match checked against
García Larragan's three images; n's third form is the crossed 9, o is the t-shaped sign, a's forms include the large
bow.

Three places in the Siruela images the contributor points to: hoja 8, eighth row (`51 p 62 42 xi t x 50`,
*disposicion de*); hoja 1 (`171= 8 50`, *tratar de*); hoja 3, last line (`50 m 171= hi 15 x 6 t`, *del tratamiento*).

## Decode and reading

`decryption.txt` (replay.py): Run A `e n la [Lon=] ci o n | co n e [Y] [121] de la ua le t a ∅`; Run B
`di s po si ci o n e s [80] [ff] se trata do | [80] l [121] de la ua le t a ∅`.

Reading (`reading.md`, `translation.md`):

- Run A: *en la [?negociación] con [?el] [?duque] de la Valeta*, "concerning the [negotiation] with [the] [Duke] of La
  Valette".
- Run B: *disposiciones [?de] [?ese] tratado [?del] [?duque] de la Valeta*, "the arrangements [for] [those]
  negotiations [involving the] [Duke] of La Valette".

18 cipher words, 7 need a supply: 11 of 18 = 61% (measured; under the 80% of the open-avenues tier). The repeated
ending counts once as a clue, but both runs are counted. Without the ending, Run B still gives *disposiciones* and
*tratado*. Reading the crossed 9 as d instead gives *disposiciodes* and *ed la*.

Check from outside the text: *Correspondance de la Cour d'Espagne* III, p. 391, no. 1171 (Brussels, Secrétairerie
d'État et de Guerre, reg. 226, f. 250): in a separate letter of the same day Philip tells the Cardinal-Infante that Velada and
Malvezzi have been ordered to the Low Countries, and that Malvezzi will advise him, above all on the dealings with
the Duke of La Valette and the other French partisans. The contributor consulted it after proposing the name. It supports the name and the
assignment; it does not give the Spanish words.

`python docs/_replay.py velada1640`: 14 of 14 words with values exact; 7 open-code units.

## Transcription doubts

- `9` (Run A units 2 and 9, Run B unit 7) - read: crossed 9 = n; checked: image, decode; the table's third form of n; d instead gives *ed la* and *disposiciodes*.
- `4` (Run A unit 6, Run B unit 6) - read: 4-like sign = o; checked: image, decode; the table's t-shaped sign for o; gives *-ción* and *disposiciones*.
- `Q` (Run A unit 18, Run B unit 23) - read: large bow = a; checked: image, decode; one of the table's forms of a; gives *Valeta*.
- `x` / `X` (Run A units 7 and 19, Run B unit 24) - read: looped x = n, barred final X = null; checked: image, decode; the two shapes are distinct on scan 1.
- `171=` (Run B unit 13) - read: tra + ta; checked: image, decode, table (1) tra, 1= ta); gives *tratado* with 52 do.

## Remaining gaps

- Lon= (Run A unit 4, once) - blocker: no-key-material; not in García Larragan's published table; context suggests *negocia-* before *-ción*, kept as a supply.
- Y (Run A unit 11, once) - blocker: no-key-material; not in the published table; context suggests l, giving *el* with the e before it.
- 121 (Run A unit 12, Run B unit 17) - blocker: no-key-material; not in the published table; *duque* fits both places and the same-day calendar letter, kept as a supply.
- 80 (Run B units 10 and 15) - blocker: no-key-material; not in the published table; *de* fits both places ("de ese", "del"), kept as probable; would be a second form of *de* beside 50.
- ff (Run B unit 11, once) - blocker: no-key-material; not in the published table; *e* fits "de ese" (*desse*, *dese* possible).

## Escalation

- [x] siblings: catalogue 2118 (Morgan Library, 35 letters of Philip IV to Velada 1636-41, two cipher copies of 17 Dec 1640 to the Infante Fernando) is a reading-room item with no scan online; the contributor has asked the Morgan for a sample (issue #2698, 18 Dec 2026). KHA scans 2-7 hold the address, docket and guard sheets only.
- [x] clear-pages: no decipherment on the leaf or the dorse; the same-day letter to the Cardinal-Infante (CCE III no. 1171) is a calendar summary, consulted: it gives the name, not the words.
- [x] known-keys: García Larragan's Siruela 1644 table applied (fits); catalogue 755 and 843 (other Velada series, Milan years and an AHNOB register of 1645) are other systems and years, not applied (catalogue vetting, 2 Nov 2026).
- [x] print: no print of this letter found (catalogue vetting 2 Nov 2026; issue; web search 18 Dec 2026); CCE III no. 1171 consulted.
- [x] key-rebuild: the five labels occur 7 times in 43 units; the Siruela table has no entry for them, and there is no other text in this key here to test a value on; the context values are recorded as supplies, not as key values.
- [x] retry: the shape-dependent 9, 4, Q and the compound 171= were checked against the table images in the PR review; no other reading of the runs improves on them.

## Prior art

Catalogue vetting of 2 Nov 2026 (DECODE, Tomokiyo, Lasry, edition, literature): nothing. The issue found no earlier
aligned reading and no earlier application of García Larragan's table to this letter; a web search on 18 Dec 2026
found nothing more. The project's Nationaal Archief survey (`research/nationaal_archief/`) had identified the recall
and the repeated ending. Contamination: the key table was published on 22 Feb 2026; the match is new (18 Dec 2026).

## Who

Joshua Wicoff (issue #2698) transcribed the runs, matched García Larragan's table, aligned and read them, with OpenAI
ChatGPT under his direction. Mikel García Larragan published the table. The project checked the runs on scan 1, every
close match against the table images and the counts (Anthropic Claude Opus 5.5).

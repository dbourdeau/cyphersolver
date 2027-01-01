# One report from the Veracruz front in two tables, 28 April 1914 (CEHM DLXXIII.2.41.1-41 and 2.41.19-41; catalogue 1468)

Status: read (bar of 75% of 1 January 2027; before that read in part). Cipher words, sure words only (strict count of the read bar): Clave nº 99 16 of 19,
the presidential table 26 of 32; 42 of 51 in all (0.824). Each text is under 40 cipher words but has more than two
holes, so the floor for short texts does not apply. Key recovered based on plaintext from external sources (each
table from the other telegram's clear words); key state: partial (6 groups with no value).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by agp1p7 (Feng-Yi (Hamilton) Wang), PR #2592, 17 Dec 2026, with an AI model he does not name. His files
are kept unchanged in `pr2592/`. This folder supersedes the PR, which put the files inside Brice Dudout's
[rubio1913](../rubio1913/NOTES.md), the target for the printed Clave núm. 109; these telegrams use two other tables.

**One target for two tables.** The writeup rule is one key, one entry. The two tables are kept together here because
neither was recovered alone: each was read from the other telegram's clear words, and the two texts are one report.
If the maintainer prefers, split into `veracruz1914c99` and `veracruz1914pres` with a page each.

## Documents

[Centro de Estudios de Historia de México, Fundación Carlos Slim](https://www.cehm.org.mx/), Fondo DLXXIII
(*Manuscritos del General Guillermo Rubio Navarrete*). Images: CEHM public viewer; no explicit licence; no page image
is copied here (one crop for the site, credited).

| CEHM record | Scans | Heading | Sure cipher words |
|---|---|---|---|
| DLXXIII.2.41.1-41, 3 forms | [p.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/1-41/DLXXIII.2.41.1-41.0001.jpg), [p.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/1-41/DLXXIII.2.41.1-41.0002.jpg), [p.3](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/1-41/DLXXIII.2.41.1-41.0003.jpg) | "Sr. Gral. Srio. de Guerra y Marina", "Clave nº 99"; day left blank | 16 of 19 |
| DLXXIII.2.41.19-41, 3 forms | [p.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/19-41/DLXXIII.2.41.19-41.0001.jpg), [p.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/19-41/DLXXIII.2.41.19-41.0002.jpg), [p.3](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/19-41/DLXXIII.2.41.19-41.0003.jpg) | "Tamarindo el 28 de Abril de 1914", "Sr. Gral. V. Huerta Pte. de la Rep." | 26 of 32 |

Both are pencil drafts on Modelo C-1 telegram forms, in what looks like one hand, unsigned on these pages. The sender is taken
from the fonds (Rubio Navarrete's papers) and the PR; the Secretary of War and Navy in April 1914 is named Aureliano
Blanquet in the PR (not checked here). The date of 2.41.1-41 is that of its parallel.

Files: `clave99-transcription.txt`, `huerta-transcription.txt` (clear text in {braces}, groups as written);
`clave99-key.tsv`, `huerta-key.tsv` (the PR's tables, evidence column corrected where the scans show slips);
`*-decryption.tsv` (the key applied unchanged, written by `replay.py --write`); `*-reading.txt` (cipher in ⟦ ⟧);
`*-translation.txt`; `texts/*.groups.txt` (the groups only, for the counts); `validation.tsv`.

## What it says

Rubio Navarrete reports that the Veracruz Volunteers, under an assimilated artillery captain, González García, made
first contact with the enemy near La Antigua; an American cavalry patrol was repulsed, leaving six dead and a horse
[..]pla[..]. The enemy is reconnoitring from La Antigua to Puente Nacional; enemy forces of the three arms are at
Vergara and seem to advance; a party of about two thousand is repairing the Interoceanic line; at Buenavista a
transport and a warship are landing forces at the bar of La Antigua. His scouts have not found Maass's column, said
to have withdrawn to Chiquihuite; the enemy advance seems to follow the camino real to Jalapa; on the Mexicano line
there are no enemy outposts. The two versions differ in a few clear words (*efectuarlo* / *situarse*; "un transporte
enemigo"), and the presidential copy breaks off at *por Camino*.

Context from the PR, not checked here: the American landing at Veracruz of 21 April 1914, and General Gustavo Maass
as the commander of the column. (This background is not from the sources and was not checked here.)

## System and key

Two tables of numbers, each number a letter or a syllable, joined by dashes in the plain text; the words that matter
are enciphered and the rest left clear.

- **Clave nº 99** (2.41.1-41): 39 values recovered. Vowels 3 e, 11 u, 15 i, 27 o, and three for a (49-51), the
  consonants in alphabetical order from 63 c to 87 z, syllables from 91 (91 da, 93 ba, 98 ma ... 140 ri). The
  consonant block is the layout of the printed Clave núm. 109 (rubio1913: 61 d to 93 z), which suggests the same
  family; no value was fitted to that layout.
- **The presidential table** (2.41.19-41; the PR calls it "Huerta 1914 presidential syllabary"): 46 values, letters
  and syllables mixed with no order seen (3 o, 27 a, 48 r, 141 n, 102 me, 119 sen ...).

## How the keys were found

agp1p7 saw that the two telegrams are the same report and that each leaves in clear words the other enciphers:
2.41.1-41 has *Voluntarios Veracruz* in clear where 2.41.19-41 has 150-18-141-42-41-3-14-120-48-27-128-74-109;
2.41.19-41 has *Puente Nacional* in clear where 2.41.1-41 has 122-3-75-124-103-110-27-103-73. Aligning the pair word by
word gives each table from the other's plain text. `pr2592/scripts/verify_rosetta.py` reproduces his coverage: 79 of 82
and 152 of 155 groups given a value (open 8, 95, 106 and 33, 58, 79). That coverage is near-tautological, since the
values come from this pair and there is no held-out text; the evidence is that they are consistent: in the presidential
table 141 = n in 7 words (8 in the PR, before 151 was read in tuviero[n]), 48 = r in 12, 27 = a in more than 10; in Clave nº 99 51 = a in 7 words, 79 = r in 4; and Clave
nº 99 falls into the alphabetical layout above.

`docs/_validate.py`: 231 tokens in 85 types (2.7 per type), es-modern: **underdetermined** (reading -2.078 per letter,
random keys -4.654, z 6.8; a key annealed onto shuffled groups -2.095), as expected for a syllabic table with this few
tokens per type. The decision rests on the parallel text, not on the statistic.

## Reading

`replay.py` counts the words in ⟦ ⟧; a word with [ ] is a hole (README Conventions, 19 Nov 2026: a corrected or
supplied letter is a hole).

- Clave nº 99: 19 cipher words, 3 holes: [..]pla[..]; d[o]s (91-82 gives *das*: 91 is *da* in *rechazada*); the
  group 8 before *Maass*. 16 of 19 (0.842).
- Presidential table: 32 cipher words, 6 holes: tuviero[n] (151, *ga*, where 141 *n* is wanted); ca[ba]llería (154,
  *da*, where 153 *ba* is wanted); m[u]ertos (102-48-75-140, u left out); [..]pla[..]; colu[m]na (129-18-141-27, m left
  out); the group 79 before *Maass*. 26 of 32 (0.8125).

Both texts are under 40 cipher words; the floor allows 2 holes, and they have 3 and 6, so both were read in part until 1 January 2027, when the bar became 75%. The PR
and its review counted 2 holes each: the review did not count d[o]s and colu[m]na as holes, and the two p.1 figures
were transcribed as the sense wants (141, 153), not as written. *Fuerzas enemigo* (2.41.19-41 p.2) is the key's output,
the writer's agreement, and is read as written.

`docs/_replay.py veracruz1914`: reproduces, every difference marked.

## Transcription doubts

All six scans checked at full size by the intake (17 Dec 2026), no overlay; the PR review had checked 2.41.1-41 p.1
and 2.41.19-41 p.2. No independent person's transcription exists; the PR's (`pr2592/texts/`) is the other reading.

- 151 (2.41.19-41 p.1, 90-110-15-51-59-151, *tuvieron*) - read: 151; checked: image, decode, transcription (PR: 141); the middle figure has the flat top of this writer's 5, as in 51 beside it; a slip for 141, hole tuviero[n].
- 154 (2.41.19-41 p.1, 84-154-10-51-41-27, *caballería*) - read: 154; checked: image, decode, transcription (PR: 153); the last figure is this writer's open 4; 154 is *da* in *rechazada*; a slip for 153, hole ca[ba]llería.
- struck group (2.41.19-41 p.1, after 102-48) - read: {struck}; checked: image, decode, transcription (PR omits it); several figures struck through, first 51, perhaps a start on *enemigo* (51-141-...); outside the cipher count.
- 128 struck (2.41.19-41 p.2, 48-51-~~128~~-113, *rechazada*) - read: {struck}; checked: image, decode, transcription (PR omits it); the writer began re-c and corrected to re-ch (113).
- blot (2.41.19-41 p.3, before 98-3-140, *dos*) - read: {blot}; checked: image, decode, transcription (PR omits it); an inked-out group.
- 98 (2.41.19-41 p.3, *dos*) - read: 98; checked: image, decode, transcription (PR: 98); next to the blot; the second figure could be 6 (96 = a), but 98 = d gives *dos*, the only *d* of the table, and the parallel has *dos mil*.
- 141 (2.41.19-41 p.2, Fuerzas 51-141-51-117-56) - read: 141; checked: image, decode, transcription (PR: 141); the first 1 may run into the dash (it could be read 41, *ri*); the decode settles 141. A second AI reader (1 Jan 2027) had the same doubt. If the doubt is counted, *enemigo* is a hole and the folder has 41 of 51 words (80.4%) instead of 42 (82.4%); the state does not change.
- 58 (2.41.19-41 p.2, 33-111-31-27-58) - read: 58; checked: image, decode (no value either way), transcription (PR: 58); the last figure could be 6 (56 = *go*); no value either way, the word is a hole.
- 127 (2.41.19-41 p.1, *hoy*) - read: 127; checked: image, decode, transcription (PR: 127); the 7 is written over another figure (4?).
- 96 (2.41.19-41 p.1, 27-141-60-71-96, *Antigua*) - read: 96; checked: image, decode, transcription (PR: 96); could be 26; both are *a*.
- 11-50 (2.41.1-41 p.2, first *Antigua*) - read: 50; checked: image, decode, transcription (PR: 50); could be 51; both are *a*.
- 122 (2.41.1-41 p.2, *Puente*) - read: 122; checked: image, decode, transcription (PR: 122); written over another figure, the final 2 clear.
- 82 (2.41.1-41 p.2, 91-82, *dos*) - read: 82; checked: image, decode, transcription (PR: 82); a small raised mark after it, perhaps an o; not read as a group.
- 131 (2.41.1-41 p.2, *repara*) - read: 131; checked: image, decode, transcription (PR: 131); could be 139; both are *re*.

## Remaining gaps

- [..]pla[..] after *un caballo* (Clave 99 95-77-72-51-106; presidential 33-111-31-27-58) - blocker: too-short; each open group occurs once, in this word, in both telegrams, and no other text in either table is known.
- the group before *Maass* (Clave 99 8; presidential 79) - blocker: too-short; one occurrence each; *de* or a title is wanted, not settled.
- d[o]s, tuviero[n], ca[ba]llería, m[u]ertos, colu[m]na - blocker: no-key-material; the figures are clear on the scans (writer's slips and letters left out); the tables are rebuilt here, not surviving key sheets, so the one-digit-slip rule does not apply; a key sheet of either table would settle them.
Not cipher: the sender is not signed on these forms; Maass, Vergara, Buenavista, Tamarindo are not identified here.

## Escalation

- [x] siblings: DLXXIII.2.41.17-41 (Rubio to Huerta, 25 Mar 1914; blanquet1914/read_one/pres17.txt), listed with 2.41.19-41 as "presidential code" in rubio1913: the presidential table gives 23 of 101 groups a value and no Spanish, Clave nº 99 28 of 101, so it is another table; 1.31.29-30 (also listed there) is not transcribed and not tested.
- [x] clear-pages: the parallel telegram is the clear text; neither form carries a decipherment.
- [x] known-keys: Clave núm. 109 (rubio1913/key.tsv) applied to both telegrams gives no Spanish.
- [x] print: no edition of the report found; Narváez (2019) not consulted (as for rubio1913).
- [x] key-rebuild: both tables built from the pair; every group with a value recurs or is fixed by the parallel; the six open groups occur once each.
- [x] retry: the open groups considered against the layout of Clave nº 99 (8 among the vowels, 95 and 106 among the syllables, which are in no order seen); no value follows from it.

## Reproduction and credit

```sh
python targets/veracruz1914/replay.py          # counts; checks the decryptions and validation.tsv
python docs/_replay.py veracruz1914
python docs/_check_profile.py veracruz1914
python docs/_validate.py veracruz1914
cd targets/veracruz1914/pr2592 && python scripts/verify_rosetta.py   # the contributor's own check
```

agp1p7 (Feng-Yi (Hamilton) Wang), with an AI model: the pairing, both tables, both transcriptions and decryptions
(PR #2592). Maintainers' review and intake (AI agents, Anthropic Claude Opus 5.5): checks of the scans, the counts, the
sibling test and this write-up. No person has checked the scans.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review the scripts gave the figures below; the scans were not opened.)

Performed an independent blind verification directly from all six native CEHM-Carso scans (`1503×2056` each):
- `DLXXIII.2.41.1-41` (`clave99`): p. 1 (`1cce76121bb20fcd3799625ec4de5080cb50bdc7d532d7266efe10118003f53e`), p. 2 (`d8cee43be0d41e936a2415fdb3d1f95654e47648588670ea2bc52b2eb1c8f46b`), p. 3 (`7024a4cc467df8ab427d711c71e806e13d165bbec9881df365aea3485b63eaf2`)
- `DLXXIII.2.41.19-41` (`huerta`): p. 1 (`05183c4c7492b11d328720f91a22007b070d7fffbb4e21c02ec9bca4bf455d47`), p. 2 (`3597e1178dd9bff50eb4325c7300bdb0e87a7ea85f4d1801a4a7c102b6a53800`), p. 3 (`0da49a58856f44e536d34fd1561000c5cda8ae3e7ecc74b63c504c2952d683ee`)

Generated contrast-enhanced pencil crops of all six pages, froze `blind_transcription.txt` before opening any repository transcription, key, or reading file, and left all existing contributor files untouched.

- **Cipher transcription (`235/237` primary exact; `236/237` within blind alternatives):**
  - **`clave99` (`2.41.1-41`, 3 pages):** **`82/82` exact match (`100.0%`)**, `0` discrepancies.
  - **`huerta` (`2.41.19-41`, 3 pages):** **`153/155` primary exact (`98.7%`)**, `154/155` within blind alternatives (`99.4%`). Only two differences:
    - `p1 L2.3` (`Veracruz`): repo **`74`** vs. blind `14[74]` — 3× zoom confirms **`74`** (short horizontal top bar + downstroke).
    - `p2 L7.2` (`Fuerzas 51-141-51-117-56`): repo **`141`** vs. blind **`41`** — **flagged palaeographic finding:** at 3× contrast-enhanced zoom, the sheet visibly shows `-51-41-51-117-56` with **no distinct leading `1` stroke** after the horizontal dash (the second `51` is also overwritten). While context and the parallel text clearly intend `141` (`n` in `enemigo`), the written figure reads `41` (apparent dropped `1` slip by the writer, analogous to `151` and `154` on p. 1).
- **Intake corrections independently confirmed:** My blind reading independently read **`151`** (`huerta` p. 1, `tuviero[n]`) and **`154`** (`huerta` p. 1, `ca[ba]llería`), and 3× zooms confirmed both clearly, validating the intake's correction of PR #2592 (`141`/`153`). All three struck/blotted groups (`{struck}` on p. 1 after `102-48`, struck `128` on p. 2 before `113`, `{blot}` on p. 3 before `98`) are visually confirmed.
- **Replay & Rosetta script re-runs (`python -B`):**
  - `targets/veracruz1914/replay.py`: exit `0` — `clave99 82 groups, 16 of 19 cipher words, holes = 3 ['[..]pla[..]', 'd[o]s', '[..]']`; `huerta 155 groups, 26 of 32 cipher words, holes = 6 ['tuviero[n]', 'ca[ba]llería', 'm[u]ertos', '[..]pla[..]', 'colu[m]na', '[..]']`; `42/51 sure`.
  - `docs/_replay.py veracruz1914`: exit `0` — `49` words: `44` exact (`89.8%`), `5` marked, `0` unmarked, `6` open codes; `231` units: `228` exact (`98.7%`), `3` marked, `0` unmarked, `6` open codes; `result: reproduces (every difference marked)` (`replay.json` / `replay.tsv` restored after running).
  - `targets/veracruz1914/pr2592/scripts/verify_rosetta.py`: exit `0` — `Clave nº 99 key entries: 39 | 79/82 (96.3%) | open=[8, 95, 106]`; `Huerta 1914 key entries: 46 | 152/155 (98.1%) | open=[33, 58, 79]`.
- **Verdict:** **Independently verified.** Both parallel telegrams, `clave99` (`82/82`), `huerta` (`153/155` primary exact, `154/155` incl. blind alts; flagging p. 2 `41` vs `141` as a likely dropped-`1` slip), intake corrections `151`/`154`, all struck/blotted groups, `replay.py`, `docs/_replay.py`, and `verify_rosetta.py` check out cleanly.

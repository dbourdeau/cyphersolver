# Riánsares circle, 1856-1859: cipher words in the letters of "Baracaldo", the marqués de Remisa and Nazario Carriquiri to the Duke of Riánsares (AHN Diversos-Títulos_Familias 3549-3553; lead 7042)

Status: decoded, not read. The key is **partial**. It comes from the recipient's own glosses (Baracaldo) and from a key
sheet of the time (Remisa, Carriquiri). Its one pre-registered held-out test gave **PARTIAL**: 0.411 against a bar of
0.85, with the best of 200 controls at 0.072. Counted strictly, **103 of the 235 unglossed cipher words are sure
(0.438)**: Baracaldo 49/130, Remisa 40/75, Carriquiri 14/30. With the probable words the share is 0.779. That is far
under the 80% tier, and workable gaps remain. Brice Dudout, with Claude agents.

## Sources

Archivo Histórico Nacional, Madrid, sección Diversos, Títulos y Familias: the papers of Queen María Cristina and the
Duke of Riánsares.

| unit | PARES | what | images |
|---|---|---|---|
| 3549, Leg. 13, Exp. 1 | 1353704 | "Correspondencia de Marcos Baracaldo sobre asuntos políticos. Contiene numerosas cifras y nombres en clave", 1856 | 35 |
| 3550, Leg. 14, Exp. 59 | 1353807 | Baracaldo, 1857, "cartas cifradas y lista de nombres en clave" | 63 |
| 3553, Leg. 17, Exp. 2 | 1353948 | Baracaldo, 1858, "cartas cifradas y con nombres en clave" | 36 |
| 3551, Leg. 15 | 1353834 | Jesús Muñoz, marqués de Remisa, 1857, "cartas cifradas, hojas adjuntas con los códigos y claves" | 245 (1-150 transcribed) |
| (Carriquiri) | 1354008 | Nazario Carriquiri, 1859, with letters "del Duque, de Luis José Sartorius y de Atanasio Oñate" | 100 |

The PARES images are "© Archivos Estatales". We use them for private research only, and **no image, crop or derivative
is committed here**. Folios are cited instead (`image` column of the transcriptions: `d<PARES unit>_<image>`).

## Who is who

The 1857 list of code names (1353807 image 029) gives "Fernando = Felipe", "Cristina = Carolina", "Isabel = Inés (la
novia)" and "Francisco de Asís = Facundo". The envelopes read "Pour Mr le Duc". So "Felipe" is Agustín Fernando Muñoz,
Duke of Riánsares, the morganatic husband of the queen mother María Cristina; both were in exile in France after 1854.
"Mi Sra Dª Carolina" is María Cristina. Remisa is the Duke's brother. Carriquiri was María Cristina's banker. "Marcos
Baracaldo" writes from Madrid, Santa Águeda and "El Lugarejo". His identity is not established, and the name may be a
pseudonym.

## Two systems

1. **Baracaldo**: a homophonic letter substitution. Numbers run from about 1 to 110, with dots between letters and
   dashes between words. Isolated numbers are name codes (9/4 la Reina, 22 el Rey, 102/104/108 Narváez, 41/44/45 "el
   Pollo"). Three pages of 1857 list code names in clear (1353807 images 026, 029, 031: `baracaldo/LISTES-NOMS.tsv`).
   The recipient glossed many passages between the lines. Those glosses are period decipherments (existing).
2. **Remisa and Carriquiri**: one value per letter, from the key sheet glued into 1353834 (image 047): a 29, b 28,
   c 27, d 26, e 25 … z 76. It has four extra signs: Y Reina, a Rey, P Narváez, Z O'Donnell
   (`gel/TRANSCRIPTION-CLE-REMISA-v1.txt`). Carriquiri uses the same table.

## What was done (3 Dec 2026)

1. **Blind transcription.** Three Claude sub-agents, told not to decipher anything, transcribed every passage: the
   numbers, the gloss if any, the clear words before and after, and their doubts (`a|b` = two readings). The files
   are `baracaldo/TRANSCRIPTION-1856.tsv` (179 passages), `baracaldo/TRANSCRIPTION-1857-1858.tsv` (361),
   `remisa/TRANSCRIPTION.tsv` (23) and `carriquiri/TRANSCRIPTION.tsv` (77). Their column headers and remarks are in
   French: `statut` G = glossed, P = partly glossed, N = not glossed; `chiffre` = numbers; `glose` = gloss;
   `contexte_avant/apres` = clear before/after. The key sheet was transcribed apart. Everything was frozen before any
   key was built: `gel/MANIFEST-TRANSCRIPTIONS-v1.sha256` (freetsa 3 Dec 2026 07:22:41 GMT) and
   `gel/TRANSCRIPTION-CLE-REMISA-v1.txt` (06:41:01 GMT).
2. **Pre-registration** (`verification/PREREG.md`, a French note kept as frozen; `PREREG-v1.sha256`, freetsa 07:24:02
   GMT). Before writing it, the main agent had read three images at full size, 1353704 images 013, 017 and 022, and had
   decoded a few words of 017 and 022 in its head. Those images are left out of the held-out set.
3. **Key v1**, built mechanically by `verification/tools/build_v1.py`. Baracaldo values are a majority vote over the
   glossed passages whose gloss has as many letters as numbers. Remisa/Carriquiri values are the key sheet as
   transcribed. No Remisa or Carriquiri gloss entered the key. Output: `verification/key_v1.tsv` (B = Baracaldo,
   R = sheet).
4. **One measurement.** The held-out set H was every unglossed passage of two numbers or more: 1,113 groups. The tool
   was the project's `measure.py` (`verification/tools/measure_v.py`), with one declared change: `max_groups` is read
   from the protocol (20, not 8), because one group is one letter here. The metric was `lex`, lexical coverage.
   Frozen files: `verification/MANIFEST_v1.sha256`, RFC 3161 freetsa **3 Dec 2026 07:24:24 GMT**. Result
   (`verification/RESULT_v1.json`): **0.411**, best of 200 shuffled keys 0.072 (z = 26.7), coverage 0.905. The margin
   was met and the level was not: **PARTIAL**, a fail on the bar. Some of the ceiling comes from the metric (proper
   names, words of one or two numbers). Some comes from errors of the glossed vote, found afterwards (11 = j, not t;
   90 = l, not i). That is an explanation after the fact, not a new test. H is spent.
5. **Decode and reading** of the unglossed passages: `decryption_baracaldo.txt`, `decryption_remisa.txt` and
   `decryption_carriquiri.txt` (unedited output of `verification/tools/dec.py`), and `reading.md`. The reading is by
   sense, with every word marked; the English is in the same table.
6. **Strict recount** (19 Dec 2026), done for this pull request. A word is sure only when key v1 gives it as it
   stands. Words that need a doubtful digit, a value corrected after the test, or one change are probable. Supplied
   letters, unresolved groups and unread name codes are holes. This count replaces the estimate in our working notes
   (about 87 / 83 / 70 %, sure + probable, name codes left out).

Reproduce (from `targets/moderados1856`):

    shasum -a 256 -c gel/MANIFEST-TRANSCRIPTIONS-v1.sha256
    cd verification && grep -v '^#' MANIFEST_v1.sha256 | shasum -a 256 -c && cd ..
    python3 -I verification/tools/dec.py . B          # or remisa, carriquiri

## The decode (not read)

- **Baracaldo**:
  - the fall of O'Donnell and the return of Narváez (Oct 1856: "vendida", "perfidias", "senador", "organizar los
    trabajos");
  - the crisis of 1857-1858 (Armero, Mon, San Luis);
  - the queen's religious circle: Father Claret, "la monja" (Sor Patrocinio), Father Cirilo (Alameda);
  - "la trinca";
  - money: "el negocio de la Albufera", duros, dinero, regalar;
  - "grado de tisis".
- **Remisa**: ministerial combinations of autumn 1857 ("sostener un ministerio … con Concha, Mon y Armero", "a Mon y a
  Calderón en Hacienda y Gobernación", Lersundi, Istúriz, "para resolver una crisis") and the queen mother.
- **Carriquiri**: San Luis, the palace, La Granja, the Infante Don Sebastián, English gold.

The full table, with the count, is in `reading.md`.

## Transcription doubts

- `a|b` readings throughout the transcriptions (for example B56-043 `18|13`, B56-047 `45|75`, R002 `74|94`) - read: not settled; checked: decode only, not on the image. The words that depend on them are counted probable.
- 1353834 image 113 (R017-R023) - read: as transcribed, with overwritten and struck groups marked; checked: image at the PARES resolution, illegible in part.
- 1858 image 032, first number of B58-185 - read: `?` (overwritten); checked: image; `[g]rado` supplied.
- Carriquiri pages seen only on contact sheets (list in `carriquiri/NOTES.md`) - read: as transcribed; checked: not at full resolution. Open.

## Remaining gaps

- The key corrections suggested by the reading (11 = j, 90 = l, 101 = ñ, 53 = z, 4 and 7 = c, 13 = d, 63 = z, 24 = n, 28 = r, 81 = u) were made after the test and are not tested - blocker: workable; a second measurement needs a portion not yet seen (images 152-244 of 1353834, other Riánsares units of 1856-1860).
- Isolated name codes and pairs of name codes in the unglossed passages (15) - blocker: open-codes; the 1857 code-name lists give some of them, not yet matched number by number.
- Doubtful digits (`a|b`) not checked on the images - blocker: workable.
- Remisa image 113 (R017-R023): overwritten, struck and low-resolution groups, and numbers 80-97 not on the key sheet - blocker: illegible.
- Carriquiri pages seen only on contact sheets - blocker: workable.
- No person has read the decode or checked the transcription - blocker: workable.
- The identity of "Marcos Baracaldo"; printed or archival editions not searched beyond a web search - blocker: not-attempted.

## Escalation

- [x] siblings: the three Baracaldo units, Remisa and Carriquiri were taken together; Carriquiri shares Remisa's sheet.
- [x] clear-pages: the recipient's glosses (period decipherments) were used for the key; no clear copy of the unglossed passages was found.
- [x] known-keys: the key sheet of 1353834 image 047 was applied as transcribed.
- [ ] print: a web search (3 Dec 2026) found no edition of these letters; studies of the María Cristina archive at the AHN cite the Riánsares correspondence without these cipher letters. Not exhaustive.
- [x] key-rebuild: key v1 from the glosses; corrections listed above, untested.
- [ ] retry: waiting for new images (an unseen portion) for a second measurement.

## Prior art

- Lead 7042 (research/leads.json, issue #1519; follow-up #1656) is our own report.
- research/pares_ags/screen_ranked.tsv and research/sweep_2026-11_spain_nobility_aca list 1353704 as a screening row
  only, with no decipherment. The other four units are in no catalogue entry, lead or target.
- Checked 19 Dec 2026 on dbourdeau/cyphersolver main (10b6e5b): no target, and no pull request or issue by another
  contributor, for "moderados", "Baracaldo", "Remisa", "Carriquiri" or "7042".
- DECODE: the live database was not searched. The project's local DECODE dump (research/catalogue_harvest/decode, record
  views of 18 Sept 2026, 2,444 records; git-ignored) was searched on 20 Dec 2026 (review of PR #2821) for Riánsares,
  Baracaldo, Remisa, Carriquiri, Diversos-Títulos and the PARES ids 1353704, 1353807, 1353834, 1353948 and 1354008:
  0 hits, and no AHN record of the 1850s. A search of the live DECODE is still owed.

## Credits

PARES sweep, blind transcription, key, pre-registered test, decode and reading: Claude agents (Anthropic, Opus 5.5)
run by Brice Dudout (`dudout`). The key rests on the recipient's interlinear glosses and on the key sheet kept in the
Remisa papers (AHN Diversos-Títulos_Familias 3551). Lead 7042: Brice Dudout, recorded in Daniel Bourdeau's leads.

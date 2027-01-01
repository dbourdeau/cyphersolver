# eleonora1517: Leonora (Eleonora) Gonzaga, duchess of Urbino, to Francesco Maria della Rovere, Mantua, 13 August 1517 (Vat. lat. 8213 f. 112r-v)

Status: read in part; key recovered from the cipher alone. 29 of 33 cipher words by the key (0.879); 32 of 33 with three places settled by context (frate, ha, Catolic[o]); one word, "tano", has a letter missing on the page. New find (not in the catalogue).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The letter
Biblioteca Apostolica Vaticana, Vat. lat. 8213, f. 112r (clear) and f. 112v (clear with five cipher runs), old number 37; DigiVatLib `MSS_Vat.lat.8213`, canvases 239-240 (2095 x 2899 px). Dated in clear "Mantue xiij Aug 1517", subscribed "Obediente Consorte Lio. D.ssa d'Urbino", addressed "Al mio Magior Amico". The volume holds letters to Baldassarre Castiglione and his family; Castiglione served Francesco Maria della Rovere.
- Writer and addressee are inferred from the subscription and the address: Leonora Gonzaga (1493-1570), at Mantua during the War of Urbino, to her husband Francesco Maria I della Rovere. The hand is a secretary's (not compared with her autograph).
- The clear text of f. 112r is about the accord then being negotiated with Leo X (investiture, censures, arbitration before the two Kings, the Duke of Ferrara); the war ended with the treaty of September 1517.

## Found how
The upstream notes of `../mantua1524` list Vat. lat. 8203-8209, 8212 and 8213 (Castiglione's papers) as not paged. On 25-26 Dec 2026 all 986 images of 8212 and 8213 were scored with a page finder; the four known cipher leaves of Vat. lat. 8214 (mantua1524), mixed in as a control, ranked 2nd, 3rd, 7th and 26th; f. 112v ranked 9th and is the only cipher page in the two volumes.

## Transcription
Two blind readers (AI agents), separately, from the full-size image, without the clear text explained: `verification/transcription/blind_A.md` (197 signs) and `blind_B.md` (204), frozen by hash before comparison (`FREEZE_blind.sha256`). They agree on every sign except L01 word 1 (A read it as clear "Ill.mo"), the last sign of L07 in the gutter, one minim join and some word spaces. The settled copy (`transcription.txt`, from `consensus_units_v4.txt`) adds, from the readers' notes and the image:
- o with a joining stroke (`o`) and o without one (`L`: plain, dotted, curled or barred inside, seven places, the same seven in both readers) are different signs;
- the large heavy X (L03, L08 twice) and the small k-like x (L09, L10) are different signs;
- joined minim groups are units (`W`, `M`); L01 words 1 and 7 have one free minim and a joined pair, written M by convention;
- L01 word 1 is cipher (independent check, `verification/check/CHECK.md`).
The hashed working files are all in `verification/transcription/`: the consensus copies (v1 to v4) and the working keys `key_v3.tsv` and `key_v4.tsv`. `key.tsv` has the values of `key_v4.tsv`; only example words in its last column were respelled (*dicto* for *ditto*). `key_v4.tsv` was hashed twice; the state of the first hash was overwritten and is not kept (`tools/hash_exceptions.json`). The two context files are named in the manifest by their path from it; no hash was changed.
L04 and L10 clear, corrected on the image on 26 Dec 2026. Brice Dudout's review asked about L04; L10 was found in the same pass and looked at once more on the full-size image, where a tall l stands before the h, though both blind readers had written "che habbia": "comprendere dui | cose" (we had "che") and "che lhabbia" (we had "che habbia"). Clear text only; no cipher sign and no count changes.
L06 clear: both readers wrote "sia vecchio di quella"; "verso" is my reading and fits the sense; it is clear text and does not enter the count.

## The key
`key.tsv`: simple substitution, one value per sign, word spaces kept; two signs for o (lambda and small x). 19 signs.

## How the key was found
- `verification/solver/solve.py`: simulated annealing with Italian letter 4-grams and a word list. The model is in `verification/solver/model/`: `counts.tsv` (4-gram and 3-gram counts), `lexicon.txt`, and `build_model.py`, which writes the `model.pkl` that `solve.py` reads.
- The counts come from two Italian texts: Bruto Amante, *Giulia Gonzaga contessa di Fondi* (Bologna 1896; machine-read text, sha256 115f03da...a558c), and Biagio Nuciforo's doctoral thesis on the barons' conspiracy of 1485-87, with the documents it prints (Università della Basilicata, 2017-2020; sha256 2e35bdf6...33622). The word list is that of `targets/bianco1466/verification/freeze/lex_italian.txt` plus every word of up to 14 letters met five times or more in the two texts. The texts themselves are not committed: the thesis is not ours to copy.
- Controls before the run: planted messages of 140-150 letters, 3 in the training text and 4 of period Italian from this letter's own clear passages (`plant_text_112r.txt`), recovered at 99-100% (`plants_v3.log`); five shuffles of the 152 cipher signs, word lengths kept: -2.23 to -2.37 per sign, decodes degenerate (`shuffles_v3.log`).
- All solver runs used `consensus_units_v3.txt`: 152 signs, without the first cipher word (B G 4 M d, *frate*), which the independent check added afterwards (v4, 157 signs). The solver was not run again on v4.
- To repeat the main run, in `verification/solver/`: `python3 model/build_model.py`, then `python3 solve.py run consensus_units_v3.txt 20` (about half a minute). Done again on 26 Dec 2026: the same best key and score (-1.624) as `run_v3.log`. `shuffles` and `plantfile` (the four planted messages of `plant_text_112r.txt`) run from the same tables; only `solve.py plants`, which cuts its messages out of the texts, cannot be repeated from here.
- Real text (`consensus_units_v3.txt`): -1.62 per sign; the solver alone gives 16 of the 18 values then in use (`run_v3.log`). It set q = n, a compromise between the readings it could see; the independent check showed that q is c throughout, the t-like readings being ct spellings.

## Count
33 cipher words.
- Image + key: 29 read.
- Settled by context only (`verification/CONTEXT_TEST.md`, image column frozen first in `CONTEXT_IMAGE.tsv`): frate (once-only sign), ha (once-only sign), Catolic[o] (last sign in the gutter).
- Not read: tano (a letter missing on the page).

## Earlier readings
None found. No decipherment on the leaf, between the lines or on ff. 111v-113r. Searched: the catalogue, targets, open pull requests and issues (shelfmark and names); the web (shelfmark; the duchess, 1517, cifra; Zenodo by web search). A. Mercati, "Lettere di Elisabetta e di Leonora Gonzaga a Francesco Maria della Rovere (dicembre 1521-aprile 1522)", *Atti e Memorie della R. Accademia Virgiliana* n.s. XXVI (1943), edits other letters of the same household (Archivio Apostolico Vaticano, Arm. LX t. 12, ff. 129-168), several in a cipher deciphered between the lines; his plate (letter XI) shows a different sign set (6, 7, pi, g). A. Luzio and R. Renier, *Mantova e Urbino* (1893): in the review of PR #4150 the machine-read text on archive.org was searched for 1517, Ceura, Chièvres, putto and Senigallia, and its pages on the war of 1517 were read; this letter was not found (a machine-read text can miss words). Not checked: the Archivio Gonzaga at Mantua.

## Statistical validation
`docs/_validate.py` (maintainers' agent, 26 Dec 2026), on `validation.tsv` (155 signs, the key's own output), model it-cinquecento: **underdetermined**. Key -2.147 per letter; 200 random keys -4.650 (z = 4.8); shuffled refit best -2.839; the annealer from a random start on the real text reaches the same -2.147. The text is short (9 signs per type); the reading rests on the way each passage joins the clear text.

## Transcription doubts
Line and word numbers as in `transcription.txt`. "Image" = what the enlarged full-size image allows (two blind readers and the independent check); "decode" = what the key gives. Settled places were decided on the image before decoding; none was changed to fit the sense (`verification/CONTEXT_IMAGE.tsv`, frozen first).
- L01 w1 - read: cipher B G 4 M d (reader A took it for clear "Ill.mo"; reader B and the independent check: cipher); checked: image, independent check, decode (.rate); B occurs only here, so "frate" is by context only and not counted.
- L01 w7 (z o q M l) - read: one free minim + a joined pair, written M (both readers saw the join); checked: image, decode; a convention, "dicto".
- L01 w6 (f 4) - read: phi; checked: image (both readers), decode (.a); occurs only here, "ha" by context only, not counted.
- L02 w4 (M d W) - read: d (reader A: d or o, ascender light); checked: image, decode; "ten" (with o: "tin").
- L03 w1 (M 4 G d) - read: 4 and G (readers queried T for each); checked: image, decode; "tare".
- L07 w1 - read: d (reader B: faint ascender); checked: image, decode; "remectendose".
- L07 last sign - read: open, i (reader A) or lambda (reader B), the rest in the binding; checked: image, decode (lic.); "Catolic[o]" by context only, not counted.
- L08 w2 first sign - read: L (o without a joining stroke, curl at top left); checked: image, independent check, decode; "lui".
- L08 w4 and w7, sign c - read: c (closed 9); checked: image, decode; "pucto", "quanto".
- L08 w6 (M 4 W l) - read: as written, no sign missing (both readers); checked: image, decode; "tano" for tanto, a writer's slip, not counted.
- L09 between w1 and w2 - read: two signs struck through (epsilon and S, 4 or T); checked: image (both readers), decode (monsignor follows without them); left out as the writer's correction.
- L10 last sign - read: small x (reader A: or a mirrored lambda); checked: image, decode; both values give o, decode "inimico".
- o with and without a joining stroke, large and small x - read: different signs (seven unjoined o's in the same places in both readers; two x shapes); checked: image, independent check, decode (l and p against o).

## Remaining gaps
- "tano" (L08) - blocker: illegible; the writer's slip, no sign is missing on the page and no source can add the missing letter unless a clear copy survives (Archivio Gonzaga, Mantua, not online).
- "Catolic[o]" (L07) - blocker: needs-physical-access; the end of the word is in the binding.

## Escalation
- [x] siblings: all 986 images of Vat. lat. 8212 and 8213 screened with a page finder; f. 112v is the only cipher page found. The four cipher leaves of Vat. lat. 8214 (mantua1524) were used as a control.
- [x] clear-pages: ff. 111v-113r seen; no decipherment. The clear text of f. 112r has "Catholico Re" and "per il dicto".
- [x] known-keys: the 1521-22 letters of the same household (Mercati 1943) show other signs.
- [x] print: see Earlier readings; nothing found.
- [x] key-rebuild: key recovered from the cipher alone; two signs (B, phi) stand once and have no value from elsewhere.
- [x] retry: every doubtful place tried in context (`verification/CONTEXT_TEST.md`), given as a second figure.

## Credits
Found, transcribed and read by Andrew Beling with AI agents (two blind readers, a solver and an independent checker). No person has compared the signs with the image.

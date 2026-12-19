# bianco1466: Giovanni Bianco to the Duke of Milan, Lyon, 6 June 1466 (BnF italien 1591, f. 348r-v; catalogue 1321), decoded with the key "cum Johanne Blanco" in Cremona, ms. Albertoni 97

Status: in progress. **Decoded, not read** (class "not read"; method: read with known key). Ilardi, *Dispatches* III, which covers this date, has not been seen; a printed text of the letter is therefore not excluded.

**Result first.**
- **Registered test.** The frozen test passed, narrowly: Italian word coverage **0.214**, against a maximum of 0.117 for 1,000
  shuffled keys (z = 9.0). The pass mark, written and time-stamped by DigiCert at 01:39:01 GMT on 12 Dec 2026 before any
  decoding, was 0.20 and above every shuffled key.
- **Strict share.** **117 of 240 cipher words (48.8%) read** with the key as transcribed. With ten recurring key corrections
  made after the test from the letter's own context (listed below), 169 of 240 (70.4%); those words count as holes here.
- **Status.** Under the README's 80% bar with workable gaps, so the letter is *decoded, not read*. It builds sentences in places
  (Galeazzo's detention by the Savoyards, Antonio da Romagnano, Madama of Savoy, Madonna Bona, the "three marriages"), but too
  many holes remain. The main obstacle is the key image: DECODE holds only small images of the Cremona manuscript (about 880 px a
  page), at which the small marks that separate homophones are at the limit.

## The documents
- **Letter:** Bibliothèque nationale de France, italien 1591, f. 348r-v (Gallica btv1b100373919, views 358-359; full resolution
  through openapi.bnf.fr). Signed "Johannes Blanchus", dated "Ex Lugduno die vi junii 1466"; address leaf to Galeazzo Maria Sforza,
  Duke of Milan. Clear Italian with two cipher passages: about 12 lines on f. 348r (from "et ad questa parte") and 6 lines on f. 348v
  (from "et doy altri parentadi"), no decipherment between the lines or on the leaf.
- **Key:** Biblioteca Statale di Cremona, ms. Albertoni 97 (spine title "Cifrario diplomatico"), a register of the Milanese ducal
  chancery's cipher keys, 1444-1466, with a contemporary index of correspondents. f. 150v (new foliation): "Mediolani ultimo augusti
  1465. Zifra cum Johanne Blanco ducali cancellario". Images: DECODE record 2853 (the whole volume, PDF page 159, left half) and record
  10067 (the page alone); DECODE lists the volume as keys, "Latin, Italian", 1440-1480, no names.
  - Homophonic alphabet: a-f by an i-stroke with marks, g-o by n with marks, p-z by m with marks; nulls ("Nihil importantes");
    double letters by e-t forms; short words by p-forms; 75 syllables ab-ux written as a, e, c, x and t with marks; a nomenclator of
    about 70 names (Duke of Bourbon, Duke of Nemours, Duke of Brittany, the Bastard of Burgundy, the Bailli of Lyon, the Duchess of
    Savoy, Genoa, Savona, Florentines and so on).
- **Who read them before.** The letter: Mazzatinti's inventory (1887) calls it "in cifre"; catalogue 1321 (vetted 4 Nov 2026) found no
  decipherment. Not checked: Mandrot, *Dépêches des ambassadeurs milanais en France sous Louis XI et François Sforza* IV
  (1465-1466; 1923), and Vincent Ilardi (ed.), *Dispatches with Related Documents of Milanese Ambassadors in France* III
  (11 March - 29 June 1466; tr. Frank J. Fata, DeKalb 1981). Ilardi III covers the date of this letter, so a printed text or
  decipherment of it (from a Milanese copy) is likely enough to need checking; neither volume is online (HathiTrust and the
  Internet Archive hold neither). Lydia Cerioni, *La diplomazia sforzesca ... e i suoi cifrari segreti* II (tavole, 1970),
  which prints Sforza chancery keys of these years, was not compared with f. 150v. The key: DECODE published the images; no transcription of this page and no
  earlier pairing with a letter was found (repository, pull requests, issues, DECODE).

## How it was done, in order (12 Dec 2026, UTC; local log times, the RFC 3161 stamp the only external proof)
1. **Pairing.** The Cremona volume's own index (pp. 8-13 of the PDF) lists "Cu Johe Blanco ducali cancell[ari]o fo 150 a t[ergo]";
   the heading on f. 150v names him and dates the key 31 Aug 1465. Catalogue 1321 is the only open cipher letter of his found.
2. **Letter read blind twice.** The cipher lines were cut into 57 strips at full resolution. Two blind AI helpers (Claude Opus
   5.5), one after the other, each saw only the strips and `NOTATION.md` (`verification/blind_letter/`). After notation equivalences
   882 of 970 aligned tokens agreed (90.9%); 69 difference blocks were settled by shape on enlarged crops by the building agent,
   before any decoding (`verification/settlement/`). Settled: 958 tokens (`transcription_f348.txt`).
3. **Key read twice.** Reader A, the building agent (`verification/key_readings/key_A.tsv`); reader B, a blind AI helper that proved
   it loaded the page by copying the heading ("ultimo augusti 1465 / Zifra cum Johanne Blanco ducali canc.") (`key_B.tsv`). 61 of
   126 alphabet and syllable cells agreed exactly; most differences were small tail marks the image cannot settle. Settled on the
   image into `key_albertoni97_f150v.tsv` (our transcription of the DECODE key).
4. **01:39:01 GMT: plan frozen and stamped** (`verification/freeze/`: `PROTOCOL.md`, `MANIFEST.txt`, DigiCert `.tsr`). Exposure before
   the freeze is stated there: the builder read the key and settled both transcriptions; only shuffled-key calibration and a count of
   unparsed signs were run.
5. **Run once:** 0.214 against shuffled maximum 0.117 (`verification/freeze/RESULT.txt`). Pass.
6. **After the test** (not part of the test): decoded text read by the builder; ten values that recur and are wrong in context were
   corrected (`verification/v3/key_v3.tsv`, coverage 0.277): es = `e 4` and eg = `e t` (as reader B read them); or also `x~ 4`;
   os = `x=` and of = `x {div}` (swapped); us = `t=`; v also `m {dot-dash}`; `p 4` = que (the key's header word was read "perche");
   `p__` = per (not in the key readings); and, read but not yet entered, `r 4` = in, `a'` = al, `x',` = ot.
7. **Reading** (`reading_f348.txt`, one reader, the builder): 240 cipher words; 117 read with the frozen key, 52 more with the
   corrections, 71 holes or one-off emendations. English in `f348_en.md`.

## What the readable parts say (read vs inferred)
- Read: "che la signoria vostra fo liberata dela detentione"; "ser antonio da romagnano" (twice); "madama de [Savoia]"; "[havessero]
  [ordinata] la vostra detentione"; "dicta deliberation"; "piu e da dubitare che ad [questo] [parlamento] non [gli] trovino
  [qualche] [altra] rogna"; "dela iniuria"; "cioe dare la [figlia] de la excellentia sua ad re ferdinando"; "dicta madona bona ad la
  signoria vostra"; "faria ... tutti [questi] tre parentadi"; "[queste] tre [potentie] insieme"; "del [suo] [matrimonio]".
- Inferred: the "detention" is Galeazzo Maria's hold-up by Savoyard partisans in March 1466 on his way home from France (the place
  decodes "danovaresa", probably Novalesa); Antonio da Romagnano is the Savoyard chancellor; "la excellentia sua" in the marriage
  passage is probably the Duke of Savoy. The three marriages tie to the clear text before the cipher on f. 348v ("doy altri
  parentadi"), which supports the decode.

## Rules of the key, as used
- Greedy longest match of key signs (up to three tokens) over the settled token stream; a look-alike tail token (`{dot-dash}`,
  `{div}`, `:`; `4`, `t`) may stand for another, flagged doubtful; leftover dots, colons and dashes are separators; plain `p`
  decodes as qua although que and non may share it (first entry wins). Details: `verification/freeze/PROTOCOL.md`.

## Remaining gaps
- 26 signs the settled key does not contain (`c~` 5, `c',` 5, `r 4`/`r` 3, `p__` 3, `e_` 2, `e,` 2, and single others) - blocker: workable (a better image of the key page)
- about 45 hole words whose signs decode to letters that do not make the word (homophone cells misread at the key's resolution) - blocker: workable
- ten recurring key values corrected from context after the test (step 6); not counted - blocker: workable (check on a better image of f. 150v)
- the key's word row (qua, que, qui, non, per ...) and part of the nomenclator are faint at this resolution - blocker: workable
- printed decipherment not excluded: Ilardi, *Dispatches* III (11 March - 29 June 1466) and Mandrot IV not seen - blocker: needs-physical-access

## Escalation
- [x] siblings: Bianco's other keys in the same register (f. 91 "Zifra ... Jo. Blanchi cum Rege Ferdinando", earlier) not tried; no other cipher letter of his found
- [x] clear-pages: the clear text of f. 348r-v read and used only as context
- [x] known-keys: the 1465 key for Bianco in Albertoni 97 applied (this target)
- [ ] print: Ilardi, *Dispatches* III (covers 6 June 1466) and Mandrot IV not checked; Cerioni 1970 II (keys) not compared
- [ ] key-rebuild: a better image of f. 150v (Biblioteca Statale di Cremona) or a corrected key from the letter's context
- [ ] retry

## Credits
- The Milanese ducal chancery, which wrote the key register (Albertoni 97) and kept the letter.
- DECODE (de-crypt.org; Beáta Megyesi and the DECODE team), which photographed Albertoni 97 and published it as records 2853 and 9678-10169.
- Mazzatinti (1887) and the repository's catalogue 1321 (vetting of 4 Nov 2026), which located and described the letter.
- Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5): pairing, transcriptions, frozen test, decode and partial reading.
